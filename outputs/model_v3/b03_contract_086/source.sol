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
    address public marketing_wallet;
    uint256 public marketing_percent;
    uint256 public max_contribution;
    uint256 public max_percentage;
    uint256 public hourly_percentage;
    uint256 public referral_percent;
    uint256 public payment_delay;
    mapping(address => uint256) public holding;
    mapping(address => uint256) public percentage;
    mapping(address => uint256) public time_stamp;
    uint256 public count_investors;
    event Invest(address investor, uint256 amount);
    modifier isIsset(address _investor){
        require(holding[_investor] != 0, "Investment not found");
        _;
    }
    modifier isTimePassed(){
        require(now.sub(time_stamp[msg.sender]) > payment_delay, "Too fast payout request");
        _;
    }

    function holding(address _investor) public view returns (uint256){
        return holding[_investor];
    }
    function getBonus(uint256 _amount) public view returns(uint256){

        if(_amount >= 1 ether && _amount < 5 ether){
            return (_amount.mul(5)).div(100);
        }else if(_amount >= 5 ether && _amount < 10 ether){
            return (_amount.mul(75)).div(100);
        }else if(_amount == 10 ether){
            return (_amount.mul(100)).div(100);
        }
    }
    function elapsedTime() public view returns(uint256){
        return now.sub(time_stamp[msg.sender]).div(payment_delay);
    }
    function time_stamp(address _investor) public view returns (uint256){
        return time_stamp[_investor];
    }
    function percentage(address _investor) public view returns (uint256){
        return percentage[_investor];
    }
}

// dropped 1 malformed fragment(s) from the model output
