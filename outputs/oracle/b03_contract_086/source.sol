pragma solidity ^0.4.25;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Plus50 {
    using SafeMath for uint;
    mapping (address=>uint) public holding;
    mapping (address=>uint) public percentage;
    mapping (address=>uint) public time_stamp;
    address public marketing_wallet = 0x82770c9dE54e316a9eba378516A3314Bc17FAcbe;
    uint public marketing_percent = 8;
    uint public max_contribution = 0.5 ether;
    uint public max_percentage = 150;
    uint public referral_percent = 2;
    uint public hourly_percentage = 3125;
    uint public payment_delay = 1 hours;
    uint public count_investors = 0;

    function getBonus(uint _value)public pure  returns(uint) {
        uint bonus = 0;
        if(_value >= 10 ether && _value < 25 ether){
            bonus = _value.mul(5).div(1000);
        }else if(_value >= 25 ether && _value < 50 ether){
            bonus = _value.mul(75).div(10000);
        }else if(_value == 50 ether){
            bonus = _value.mul(1).div(100);
        }

        return bonus;
    }
    function elapsedTime()public view returns(uint) {
        return now.sub(time_stamp[msg.sender]).div(payment_delay);
    }
    function() external payable {
        if(msg.value > 0){
            if(msg.value == 0.0000000001 ether){
                reinvest();
            }else{
                deposit();
            }
        }else if(msg.value == 0){
            require(holding[msg.sender] > 0);
            pickUpCharges();
        }
    }
}
