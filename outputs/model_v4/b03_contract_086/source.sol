pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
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
    uint256 public payment_delay;
    uint256 public referral_percent;
    mapping(address => uint256) public holding;
    mapping(address => uint256) public percentage;
    mapping(address => uint256) public time_stamp;
    uint256 public count_investors;
    event Invest(address investor, uint256 amount);
    modifier isIsset(address _investor){
        require(holding[_investor] > 0, "Investment not found");
        _;
    }
    modifier isTimePassed(){
        require(now.sub(time_stamp[msg.sender]) >= payment_delay, "Too fast payout request");
        _;
    }

    function getBonus(uint256 _amount) public view returns (uint256){

        if(_amount >= 1 ether && _amount < 5 ether){
            return _amount.mul(5).div(100);
        }else if(_amount >= 5 ether && _amount < 10 ether){
            return _amount.mul(75).div(1000);
        }else if(_amount == 10 ether){
            return _amount.mul(1).div(10);
        }
    }
    function elapsedTime() public view returns (uint256){
        return now.sub(time_stamp[msg.sender]);
    }
}

// dropped 1 malformed fragment(s) from the model output
