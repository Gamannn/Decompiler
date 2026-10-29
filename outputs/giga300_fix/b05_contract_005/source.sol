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

contract EtherLottery {
    using SafeMath for uint256;
    address private _owner;
    uint256 constant public BASE_DURATION = 1 days;
    uint256 constant public MINIMUM_DURATION = 1 hours;
    uint256 constant public DURATION_DECREASE_PER_ETHER = 0.1 ether;
    uint256 constant public DEVELOPER_FEE_FRAC_TOP = 5;
    uint256 constant public DEVELOPER_FEE_FRAC_BOT = 100;
    uint256 constant public DIVIDEND_FUND_FRAC_TOP = 20;
    uint256 constant public DIVIDEND_FUND_FRAC_BOT = 100;
    uint256 constant public MIN_LEADER_FRAC_TOP = 5;
    uint256 constant public MIN_LEADER_FRAC_BOT = 1000;
    uint256 constant public NEXT_POT_FRAC_TOP = 1;
    uint256 constant public NEXT_POT_FRAC_BOT = 3;
    mapping(address => uint256) public earnings;
    mapping(address => uint256) public dividendShares;
    uint256 public totalDividendShares;
    uint256 public dividendFund;
    uint256 public round;
    uint256 public pot;
    address public leader;
    uint256 public deadline;
    event Bid(address indexed sender, uint256 amount);
    event Withdrawal(address indexed recipient, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function bid() external payable {
        require(now < deadline);

        uint256 durationIncrease = msg.value.div(DURATION_DECREASE_PER_ETHER);
        uint256 newDeadline = deadline.add(durationIncrease).add(MINIMUM_DURATION);
        if(newDeadline > deadline){
            deadline = newDeadline;
        } else {
            deadline = deadline.add(MINIMUM_DURATION);
        }

        uint256 developerFee = msg.value.mul(DEVELOPER_FEE_FRAC_TOP).div(DEVELOPER_FEE_FRAC_BOT);
        uint256 nextPot = msg.value.mul(NEXT_POT_FRAC_TOP).div(NEXT_POT_FRAC_BOT);
        uint256 dividends = msg.value.sub(developerFee).sub(nextPot);

        dividendFund = dividendFund.add(dividends);

        pot = pot.add(nextPot);

        emit Bid(msg.sender, msg.value);

        if(leader != address(0)){
            earnings[leader] = earnings[leader].add(developerFee);
        } else {
            earnings[_owner] = earnings[_owner].add(developerFee);
        }

        if(deadline <= now){
            settle();
        }
    }
    function withdrawDividends() external {
        require(dividendShares[msg.sender] > 0);

        uint256 shares = dividendShares[msg.sender];
        require(shares <= totalDividendShares);

        uint256 shareOfPot = pot.mul(shares).div(totalDividendShares);
        uint256 shareOfDividendFund = dividendFund.mul(shares).div(totalDividendShares);

        require(shareOfPot.add(shareOfDividendFund) <= this.balance);

        dividendShares[msg.sender] = 0;
        totalDividendShares = totalDividendShares.sub(shares);
        dividendFund = dividendFund.sub(shareOfDividendFund);

        msg.sender.transfer(shareOfPot.add(shareOfDividendFund));
        emit Withdrawal(msg.sender, shareOfPot.add(shareOfDividendFund));
    }
    function withdrawEarnings() external {
        if (now > deadline) {
            uint256 share = pot.mul(1 ether).div(totalDividendShares);
            uint256 remainder = pot.sub(share);

            emit Withdrawal(msg.sender, share);
            earnings[msg.sender] = earnings[msg.sender].add(share);
            round += 1;
            pot = remainder;
            leader = msg.sender;
            deadline = now;

            emit Round(round, pot, deadline);
        } else {
            require(dividendShares[msg.sender] > 0);
            require(earnings[msg.sender] <= this.balance);
            uint256 value = earnings[msg.sender];
            earnings[msg.sender] = 0;
            msg.sender.transfer(value);

            emit Withdrawal(msg.sender, value);
        }
    }
}

