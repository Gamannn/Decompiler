pragma solidity ^0.4.24;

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

contract BitCoinInvestment {
    using SafeMath for uint256;
    address public marketing_wallet;
    uint256 public marketing_percent;
    uint256 public max_contribution;
    uint256 public count_investors;
    uint256 public max_percentage;
    uint256 public referral_percent;
    uint256 public hourly_percentage;
    uint256 public payment_delay;
    mapping (address => uint256) public holding;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    event Invest(address investor, uint256 amount, uint256 percent, uint256 timestamp);
    event Withdraw(address investor, uint256 amount, uint256 percent, uint256 timestamp);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function holding(address _investor) view public returns (uint256){
        return holding[_investor];
    }
    function getBonus(uint256 _amount) view public returns(uint256){
        if (_amount < 1000 ether || _amount >= 10000 ether) {
            return _amount.mul(5).div(100);
        } else if (_amount >= 1000 ether && _amount < 20000 ether) {
            return _amount.mul(40).div(1000);
        } else if (_amount == 20000 ether) {
            return _amount.div(16);
        } else {
            return 0;
        }
    }
    function elapsedTime() view public returns(uint256){
        return now.sub(time_stamp[msg.sender]);
    }
    function time_stamp(address _investor) view public returns(uint256){
        return time_stamp[_investor];
    }
    function percentage(address _investor) view public returns (uint256) {
        return percentage[_investor];
    }
}

// dropped 1 malformed fragment(s) from the model output
