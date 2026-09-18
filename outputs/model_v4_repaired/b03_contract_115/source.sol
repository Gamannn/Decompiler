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

contract ITO {
    using SafeMath for uint256;
    mapping(uint256 => mapping(address => uint256)) public balance;
    mapping(uint256 => mapping(address => uint256)) public time;
    mapping(uint256 => mapping(address => uint256)) public percentWithdraw;
    mapping(uint256 => mapping(address => uint256)) public allPercentWithdraw;
    mapping(uint256 => uint256) public investorsByRound;
    uint256 public countOfInvestors = 0;
    uint256 public stepTime = 1 hours;
    uint256 public totalRaised = 0;
    uint256 public rounds_counter = 0;
    uint256 public projectPercent = 10;
    uint256 public totalWithdrawed = 0;
    uint256 public constant percentRate = 100;
    bool public started = false;
    address public ownerAddress;
    event Invest(address investor, uint256 value, uint256 round);
    modifier isOwner(){
        require(msg.sender == ownerAddress);
        _;
    }
    modifier isStarted(){
        require(started);
        _;
    }
    modifier isNotStarted(){
        require(!started);
        _;
    }
    modifier isTime(uint256 _round){
        require(now >= time[_round][msg.sender].add(stepTime));
        _;
    }
    modifier isBalance(uint256 _round){
        require(balance[_round][msg.sender] > 0);
        _;
    }

    function payoutAmount() public view returns(uint256){

        uint256 rate = getPercentRate();
        uint256 amount = balance[rounds_counter][msg.sender];
        uint256 interestRate = rate.sub(projectPercent);

        uint256 different = now.sub(time[rounds_counter][msg.sender]);
        uint256 daysCount = different.div(stepTime);

        uint256 withdrawalAmount = amount.mul(interestRate).mul(daysCount).div(percentRate);

        return withdrawalAmount;
    }
    function getPercentRate() internal view returns(uint256){
        uint256 balanceValue = address(this).balance;

        if(balanceValue < 1 ether){
            return 14;
        }else if(balanceValue < 2 ether){
            return 19;
        }else if(balanceValue < 3 ether){
            return 24;
        }else{
            return 29;
        }
    }
    function start() external isOwner{
        started = true;
    }
}

// dropped 1 malformed fragment(s) from the model output
