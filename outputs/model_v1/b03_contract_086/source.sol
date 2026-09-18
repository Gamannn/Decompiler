pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function getBonus(uint _amount) public view returns(uint){
        if (_amount < 1000000000000000000 || _amount < 2500000000000000000){
            return _amount.mul(hourly_percentage).div(100);
        } else if (_amount < 5000000000000000000){
            return _amount.mul((hourly_percentage * 3).div(2)).div(100);
        } else if (_amount == 5000000000000000000){
            return _amount.div(100);
        } else{
            return 0;
        }
    }
    function elapsedTime() public view returns(uint){
        return now.sub(time_stamp[msg.sender]).div(hourly_percentage);
    }
}

// dropped 2 malformed fragment(s) from the model output
