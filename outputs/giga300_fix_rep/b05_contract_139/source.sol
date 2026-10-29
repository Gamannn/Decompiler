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
    mapping (address => uint256) public invest;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    address owner;
    uint256 rate = 1000;
    uint256 totalInvest;
    uint256 totalProfit;
    uint256 profitRate = 10;
    uint256 payment_delay = 1 days;
    uint256 public elapsedTime;
    uint256 public count_investors;
    event Invest(address investor, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender==owner);
        _;
    }

    function payment_delay() public view returns(uint256){
        return payment_delay;
    }
    function () payable public{
        if(msg.value>0){
            invest();
        }else{
            withdraw();
        }
    }
    function pay() private{

        uint256 percent = rate.mul(profitRate).div(100);
        uint256 value = invest[msg.sender].mul(percent).div(100);
        elapsedTime+=payment_delay;
        invest[msg.sender]+=value;
        time_stamp[msg.sender]=now;
        msg.sender.transfer(value);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
}

