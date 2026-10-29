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

contract EasyInvestForever {
    using SafeMath for uint256;
    address public marketing_wallet;
    uint256 public marketing_percent;
    uint256 public max_contribution;
    uint256 public max_percentage;
    uint256 public hourly_percentage;
    uint256 public referral_percent;
    uint256 public payment_delay;
    uint256 public count_investors;
    uint256 public elapsedTime;
    mapping (address => uint256) public holding;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier minLimit(uint256 _amount){
        require(_amount >= 0.1 ether);
        _;
    }
    modifier maxLimit(uint256 _amount){
        require(_amount <= max_contribution);
        _;
    }

    function getBonus(uint256 _amount) public view returns(uint256){

        if (_amount >= 0.5 ether && _amount < 1 ether){
            return _amount.mul(5).div(1000);
        } else if (_amount >= 1 ether && _amount < 2.5 ether){
            return _amount.mul(75).div(10000);
        } else if (_amount == 2.5 ether){
            return _amount.div(100);
        }
    }
    function () external payable{
        if(msg.value > 0){

            if(msg.value == 0.1 ether){
                invest(1);
            }else{

                uint256 current_holding = holding[msg.sender];
                uint256 current_time = now;
                uint256 elapsedTime = elapsedTimeFrom(current_time);

                if(current_holding > 0 && elapsedTime > 0){
                    withdraw();
                }

                invest(0);
            }
        } else {

            require(holding[msg.sender] > 0,"You can receive payment only once per hour");
        }
    }
    function elapsedTimeFrom(uint256 _current_time) internal view returns(uint256){
        return _current_time.sub(time_stamp[msg.sender]);
    }
}
