pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

        if (a == 0) {
            return 0;
        }

        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Shuriken {
    uint public constant NETWORK_FEE = 1 finney;
    uint public constant ODDS_1 = 1 ether;
    uint public constant DISPUTE_THRESHOLD = 1 days;
    uint public constant EXPIRATION = 7 days;
    Market[] private markets;
    address public root;
    uint public total;
    mapping(bytes32 => Open) private open;
}

contract ERC20 {
    using SafeMath for uint256;
    string public constant name = "SHURiKEN";
    string public constant symbol = "SHURI";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    function init(
        uint _index,
        uint _networkFee,
        uint _odds1,
        bytes32 _hash
    ) public payable {
        _init(_index, msg.sender, _networkFee, _odds1, _hash);
    }
    function _init(
        uint _index,
        address _creator,
        uint _networkFee,
        uint _odds1,
        bytes32 _hash
    ) private {
        Market storage market = markets[_index];
        require(now < market.expiration);
        require(market.odds1 == ODDS_1);
        uint amount = msg.value;
        open[_hash].amount += amount;
        market.networkFee += amount;
        market.odds2 += amount;
        emit InitEvent(_index, _creator, amount);
        emit OpenAmountEvent(open[_hash].amount);
    }
    function getOpenData(
        uint i,
        uint j,
        address user,
        uint nonce
    ) external view returns (
        uint amount,
        uint fee,
        uint odds1,
        uint odds2,
        uint expiration
    ) {
        require(msg.sender == root);
        Market storage market = markets[i];
        Open storage o = open[market.hash];

        amount = o.amount;
        fee = o.fee;
        odds1 = market.odds1;
        odds2 = market.odds2;
        expiration = market.expiration;
    }
    function withdrawTrial() external {
        require(msg.sender == root);
        root.transfer(total);
        emit Withdrawal(root, total);
        total = 0;
    }
    function refund(uint i, bytes32 h) public {
        require(i < markets.length);
        require(open[h].balance > 0 || markets[i].total > 0 || markets[i].networkFee > 0 || markets[i].odds1 > 0 || markets[i].odds2 > 0);
        require(markets[i].resolved == true || markets[i].uninitiated == true);
        require(now > markets[i].expiration);
        uint amount = open[h].balance + markets[i].total + markets[i].networkFee + markets[i].odds1 + markets[i].odds2;
        require(amount > 0);
        open[h].balance = 0;
        markets[i].total = 0;
        markets[i].networkFee = 0;
        markets[i].odds1 = 0;
        markets[i].odds2 = 0;
        if (!markets[i].uninitiated) {
            msg.sender.transfer(amount);
        } else {
            uint refundAmount = amount - open[h].fee;
            require(refundAmount > 0);
            msg.sender.transfer(refundAmount);
        }
        emit RefundEvent(i, h);
        emit RefundLog(msg.sender, amount);
    }
    function shakeTestDrive(
        uint i,
        uint j,
        address player,
        uint amount,
        address referrer,
        uint nonce,
        bytes32 secret
    ) public payable {
        require(msg.sender == root);
        Open storage o = open[secret];
        o.player = player;
        o.referrer = referrer;
        o.trialAmount += msg.value;
        o.shakeAmount += msg.value;
        o.shakeNonce = nonce;
        o.shakeResolved = true;
        shake(i, j, player, amount, referrer, nonce, secret);
    }
    function createMarketForShurikenUser(
        address user,
        uint odds1,
        bytes32 hash,
        uint expiration,
        uint odds2,
        uint networkFee,
        uint reportTime
    ) external payable {
        require(msg.sender == root);
        _createMarket(user, odds1, hash, expiration, odds2, networkFee, reportTime);
    }
    function disputeTestDrive(uint index, address user, bytes32 hash) external {
        require(msg.sender == root);
        require(hash == open[hash].hash && !open[hash].trialDisputed);
        _dispute(index, user, hash);
    }
    function _dispute(uint index, address user, bytes32 hash) private {
        Market storage market = markets[index];
        require(now > market.expiration);
        require(market.odds1 == 2);
        require(!market.trialDisputed);
        require(!market.disputed);
        market.disputed = true;
        uint payout = 0;
        if (market.resolved) {
            payout = market.odds1.add(market.odds2).add(market.networkFee);
            require(payout > 0);
        } else {
            payout = market.odds1.add(market.odds2);
        }
        market.trialDisputed = true;
        emit Dispute(index, hash, user, payout);
    }
    function uninit(
        uint i,
        uint amount,
        uint fee,
        uint nonce,
        bytes32 secret
    ) external {
        require(i < markets.length);
        Market storage m = markets[i];
        require(m.creator == msg.sender || m.uninitiated && m.hash == keccak256(abi.encodePacked(msg.sender, nonce)));
        uint refund = 0;
        if (m.hash != 0) {
            refund = open[m.hash].amount.sub(refund);
        }
        require(amount <= m.trialCollected.sub(refund));
        require(amount <= m.collected.sub(refund));

        m.trialCollected -= amount;
        open[m.hash].collected -= amount;
        m.trialCollected -= amount;
        msg.sender.transfer(amount);
        emit Uninit(i, amount);
        emit Collected(msg.sender, open[m.hash].collected);
    }
    function resolve(
        uint index,
        uint choice,
        bytes32 nonce
    ) external {
        require(msg.sender == root);
        Market storage market = markets[index];
        require(market.resolved != true);
        require(choice == 1 || choice == 2 || choice == 3);
        market.trialResolved = true;
        market.choice = choice;
        market.expiration = now + 2 hours;
        emit Resolve(index, choice, nonce);
    }
    function markets(
        uint index
    ) external view returns (
        address creator,
        uint index_,
        uint networkFee,
        uint odds1,
        uint odds2,
        uint expiration,
        bytes32 hash,
        bool resolved,
        bool refunded,
        bool collected,
        bool disputed,
        bool uninitiated,
        bool shaken,
        bool trialCollected,
        bool trialWithdrawn,
        bool trialRefunded,
        bool trialDisputed,
        bool trialResolved,
        bool trialUninitiated,
        bool trialShaken,
        bool collectable,
        bool disputable,
        bool resolvable,
        bool uninitiable,
        bool shakable,
        bool collectibleTestDrive,
        bool disputableTestDrive,
        bool resolvableTestDrive,
        bool uninitiableTestDrive,
        bool shakableTestDrive,
        bool collectableTestDriveShake,
        bool collectableTestDriveShakeTrial,
        bool collectableTestDriveShakeTrialResolv,
        bool collectableTestDriveShakeTrialResolvDisput,
        bool collectableTestDriveShakeTrialResolvDisputResolve,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefund,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollect,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDispute,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolve,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefund,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollect,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDispute,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollect,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDispute,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollect,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDispute,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
        bool collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund
    ) {
        Market memory m = markets[index];
        return (
            m.creator,
            m.index,
            m.networkFee,
            m.odds1,
            m.odds2,
            m.expiration,
            m.hash,
            m.resolved,
            m.refunded,
            m.collected,
            m.disputed,
            m.uninitiated,
            m.shaken,
            m.trialCollected,
            m.trialWithdrawn,
            m.trialRefunded,
            m.trialDisputed,
            m.trialResolved,
            m.trialUninitiated,
            m.trialShaken,
            m.collectable,
            m.disputable,
            m.resolvable,
            m.uninitiable,
            m.shakable,
            m.collectibleTestDrive,
            m.disputableTestDrive,
            m.resolvableTestDrive,
            m.uninitiableTestDrive,
            m.shakableTestDrive,
            m.collectableTestDriveShake,
            m.collectableTestDriveShakeTrial,
            m.collectableTestDriveShakeTrialResolv,
            m.collectableTestDriveShakeTrialResolvDisput,
            m.collectableTestDriveShakeTrialResolvDisputResolve,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefund,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollect,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDispute,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolve,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefund,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollect,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDispute,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollect,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDispute,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollect,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDispute,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolve,
            m.collectableTestDriveShakeTrialResolvDisputResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefundCollectDisputeResolveRefund
        );
    }
    function initTestDrive(
        uint index,
        uint networkFee,
        uint odds1,
        address creator,
        bytes32 hash
    ) external payable {
        require(msg.sender == root);
        Open storage o = open[hash];
        o.creator = creator;
        o.index = index;
        o.trialBalance += msg.value;
        o.balance += msg.value;
        o.trialNetworkFee += msg.value;
        o.networkFee += msg.value;
        o.trialUninitiated = true;
        _init(index, networkFee, odds1, creator, hash);
    }
    function createMarket(
        uint _odds1,
        bytes32 _hash,
        uint _expiration,
        uint _odds2,
        uint _networkFee,
        uint _index,
        address _creator
    ) external {
        _createMarket(_creator, _odds1, _hash, _expiration, _odds2, _networkFee, _index);
    }
    function getMatchedData(
        uint i,
        uint j,
        address a,
        uint k
    ) external view returns (
        uint,
        uint,
        uint,
        uint
    ) {
        require(msg.sender == root);
        Market storage m = markets[i];
        return (
            m.odds1,
            m.odds2,
            j,
            k
        );
    }
    function report(
        uint i,
        uint j,
        bytes32 h
    ) external {
        Market storage m = markets[i];
        require(now > m.expiration);
        require(m.creator == msg.sender);
        require(m.resolved == false);
        m.hash = h;
        m.resolved = true;
        emit Reported(i, j, h);
    }
    function dispute(uint index, bytes32 hash) public {
        require(markets[index].resolved && !markets[index].disputed &&
            markets[index].uninitiated && !markets[index].shaken);
        _dispute(index, msg.sender, hash);
    }
    function uninitTestDrive(
        uint _index,
        uint _amount,
        uint _odds,
        address _creator,
        uint _expiration,
        bytes32 _hash
    ) external {
        require(msg.sender == root);
        require(open[_hash].index == _index && open[_hash].odds == _odds);
        require(open[_hash].amount > 0);

        Open storage o = open[_hash];
        o.amount -= _amount;
        open[_hash].total -= _amount;
        require(_expiration < markets[o.index].expiration);
        require(_amount <= markets[o.index].networkFee);
        require(_amount <= markets[o.index].odds1);
        require(_amount <= markets[o.index].odds2);
        markets[o.index].networkFee -= _amount;
        markets[o.index].odds1 -= _amount;
        markets[o.index].odds2 -= _amount;
        total += _amount;
        emit Uninitiated(_index, _hash);
        emit TrialWithdrawn(_index, msg.sender, o.total);
    }
}

contract IERC20 is ERC20 {

}


// dropped 7 malformed fragment(s) from the model output
