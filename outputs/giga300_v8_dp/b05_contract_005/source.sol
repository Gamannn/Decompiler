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

contract EtherHellFaucet {
    event Round(uint256 round, uint256 pot, uint256 deadline);
    using SafeMath for uint256;
    address private _owner;
    uint256 constant public BASE_DURATION = 57600;
    uint256 constant public MINIMUM_DURATION = 1800;
    uint256 constant public DURATION_DECREASE_PER_ETHER = 120;
    uint256 constant public DEVELOPER_FEE_FRAC_TOP = 5;
    uint256 constant public DEVELOPER_FEE_FRAC_BOT = 100;
    uint256 constant public DIVIDEND_FUND_FRAC_TOP = 20;
    uint256 constant public DIVIDEND_FUND_FRAC_BOT = 100;
    uint256 constant public MIN_LEADER_FRAC_TOP = 5;
    uint256 constant public MIN_LEADER_FRAC_BOT = 1000;
    uint256 constant public NEXT_POT_FRAC_TOP = 1;
    uint256 constant public NEXT_POT_FRAC_BOT = 2;
    mapping(address => uint256) public earnings;
    mapping(address => uint256) public dividendShares;
    uint256 public totalDividendShares;
    uint256 public dividendFund;
    uint256 public round;
    uint256 public pot;
    address public leader;
    uint256 public deadline;
    event Bid(
        uint256 timestamp,
        address indexed bidder,
        uint256 amount
    );
    event WithdrawEarnings(
        uint256 timestamp,
        address indexed receiver,
        uint256 amount
    );
    event WithdrawDividends(
        uint256 timestamp,
        address indexed receiver,
        uint256 amount
    );
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function bid()
        external
        payable
    {
        uint256 newDeadline = now.add(BASE_DURATION).sub(DURATION_DECREASE_PER_ETHER.mul(msg.value));

        require(newDeadline > deadline);

        uint256 oldPot = pot;
        pot = pot.add(msg.value);

        uint256 developerFee = msg.value.div(DEVELOPER_FEE_FRAC_BOT);
        uint256 nextRoundPot = pot.mul(NEXT_POT_FRAC_TOP).div(NEXT_POT_FRAC_BOT.sub(developerFee));
        uint256 dividendFundIncrease = pot.sub(nextRoundPot);

        dividendFund = dividendFund.add(dividendFundIncrease);

        uint256 minLeaderReward = pot.mul(MIN_LEADER_FRAC_TOP).div(MIN_LEADER_FRAC_BOT);

        if (msg.value < minLeaderReward) {
            require(leader.send(pot.sub(minLeaderReward)));
            pot = minLeaderReward;
        } else {
            require(leader.send(developerFee));
        }

        uint256 reward = pot.sub(oldPot);

        earnings[msg.sender] = earnings[msg.sender].add(reward);

        deadline = newDeadline;
        round = round.add(1);
        leader = msg.sender;

        emit Bid(now, msg.sender, msg.value);
    }
    function withdrawDividends()
        external
    {

        require(dividendShares[msg.sender] > 0);

        uint256 shares = dividendShares[msg.sender];
        assert(shares <= totalDividendShares);

        uint256 payout = dividendFund.mul(shares).div(totalDividendShares);
        assert(payout <= address(this).balance);

        dividendShares[msg.sender] = 0;
        dividendFund = dividendFund.sub(payout);
        totalDividendShares = totalDividendShares.sub(shares);

        msg.sender.transfer(payout);

        emit WithdrawDividends(now, msg.sender, payout);
    }
    function withdrawEarnings() external {
        if (now > deadline) {
            uint256 newPot = pot.mul(NEXT_POT_FRAC_TOP).div(NEXT_POT_FRAC_BOT);
            uint256 remainder = pot.sub(newPot);

            emit Bid(now, leader, newPot);
            earnings[leader] = earnings[leader].add(remainder);
            round += 1;
            pot = newPot;
            leader = _owner;
            deadline = now.add(_getDuration());
            emit Round(round, pot, deadline);
        } else {
            require(earnings[msg.sender] > 0);
            assert(earnings[msg.sender] <= address(this).balance);
            uint256 amount = earnings[msg.sender];
            earnings[msg.sender] = 0;
            msg.sender.transfer(amount);
            emit WithdrawEarnings(now, msg.sender, amount);
        }
    }
    function _getDuration() internal view returns (uint256 duration) {
        duration = BASE_DURATION.sub(DIVIDEND_FUND_FRAC_TOP.mul(pot).div(DIVIDEND_FUND_FRAC_BOT));
        if (duration > MINIMUM_DURATION) {
            duration = MINIMUM_DURATION;
        }
        duration = duration.sub((DURATION_DECREASE_PER_ETHER.mul(msg.value).div(1 ether)));
    }
}

