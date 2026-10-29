pragma solidity ^0.4.18;

enum State {PreSale, ICO, Finished}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract owned {
    address public owner;

    constructor() public {
        owner = msg.sender;
    }

    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract Crowdsale {
    modifier atState(State _state) { _; }
    using SafeMath for uint256;
    State public state = State.PreSale;
    uint256 public startTime;
    uint256 public totalRaised;
    uint256 public currentBalance;
    uint256 public preSaledeadline;
    uint256 public ICOdeadline;
    uint256 public completedAt;
    Token public tokenReward;
    address public creator;
    string public campaignUrl;
    uint256[4] public prices = [
        1000,
        900,
        800,
        700
    ];
    uint256 constant public version = 1;
    enum State {PreSale, ICO, Finished}
    event LogFunded(address indexed sender, uint256 value, uint256 timestamp);
    event LogStateChange(State oldState, State newState);
    modifier atState(State _state) {
        require(state == _state);
        _;
    }
}

contract safeMath {
    event LogTransferOutEvent(address indexed target, uint256 amount);
    event LogFinalizedEvent(uint256 totalRaised);

    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        uint256 c = a - b;
        return c;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function max64(uint64 a, uint64 b) internal pure returns (uint64) {
        return a >= b ? a : b;
    }
    function min64(uint64 a, uint64 b) internal pure returns (uint64) {
        return a < b ? a : b;
    }
    function max256(uint256 a, uint256 b) internal pure returns (uint256) {
        return a >= b ? a : b;
    }
    function min256(uint256 a, uint256 b) internal pure returns (uint256) {
        return a < b ? a : b;
    }
    function assert(bool assertion) internal pure {
        if (!assertion) {
            revert();
        }
    }
    function checkIfFundingCompleteOrExpired() public {
        if(now > preSaledeadline && now < ICOdeadline){
            state = State.ICO;
        } else if(now > ICOdeadline && state != State.Finished){

            state = State.Finished;
            completedAt = now;
            finishMinting();

            forwardFunds();
        }
    }
    function finishMinting() internal {
        require(state == State.Finished);
        uint256 remanentTokens = tokenReward.balanceOf(this);
        currentBalance = 0;
        tokenReward.transfer(creator, remanentTokens);
        creator.transfer(address(this).balance);
        LogTransferOut(creator, remanentTokens);
        LogFinalized(totalRaised);
    }
    function forwardFunds() internal {
        require(state == State.Finished);
        uint256 remanentValue = address(this).balance;
        creator.transfer(remanentValue);
        LogTransferOut(creator, remanentValue);
        LogFundingSuccessful(totalRaised);
    }
    function LogTransferOut(address _target, uint256 _amount) internal {
        emit LogTransferOutEvent(_target, _amount);
    }
    function LogFinalized(uint256 _totalRaised) internal {
        emit LogFinalizedEvent(_totalRaised);
    }
    function LogFundingSuccessful(uint256 _totalRaised) internal {
        emit LogFundingSuccessfulEvent(_totalRaised);
    }
    function finished() public atState(State.Finished) {
        uint256 remanentTokens = tokenReward.balanceOf(this);
        totalRaised = 0;
        tokenReward.transfer(creator, remanentTokens);
        creator.transfer(address(this).balance);
        LogStateChange(state, State.Finished);
        LogFunded(creator, remanentTokens, now);
    }
    function () external payable {
        require(msg.value <= 1 finney);
    }
    function contribute() payable atState(State.Finished) public {
        totalRaised = totalRaised.add(msg.value);
        currentBalance = totalRaised;

        uint256 tokensToSend = 0;
        if ((state == State.PreSale && now < startTime + 7 days) ||
            (state == State.ICO && now < startTime + 14 days)) {
            tokensToSend = calculateTokens(0);
        } else if ((state == State.PreSale && now < startTime + 14 days) ||
                   (state == State.ICO && now < startTime + 21 days)) {
            tokensToSend = calculateTokens(1);
        } else if (state == State.ICO) {
            tokensToSend = calculateTokens(2);
        } else {
            revert();
        }

        tokenReward.transfer(msg.sender, tokensToSend);

        LogFunded(msg.sender, msg.value, totalRaised);
        LogContribution(tokensToSend);

        checkIfFundingCompleteOrExpired();
    }
    function calculateTokens(uint256 discount) internal view returns (uint256) {
        uint256 amountOfTokens = msg.value.mul(prices[discount]).div(1 ether);
        return amountOfTokens;
    }
    function LogContribution(uint256 _amount) internal {
        emit LogContributionEvent(msg.sender, _amount);
    }
    function finish() internal {
        state = State.Finished;
        completedAt = now;
        emit LogStateChange(state, State.Finished);
        selfdestruct(creator);
    }
}

contract Token is owned, safeMath {

    mapping(address => bool) public frozenAccount;

    event FrozenFunds(address target, bool frozen);

    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(!frozenAccount[msg.sender]);
        require(_value > 0 && balanceOf[_to] + _value > balanceOf[_to]);

        balances[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(!frozenAccount[msg.sender]);
        require(_value > 0 && balanceOf[_from] + _value > balanceOf[_from]);

        balances[_from] = safeSub(balanceOf[_from], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }

    function freezeAccount(address target, bool freeze) public onlyOwner {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }

}

