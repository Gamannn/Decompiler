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

contract Bitbox {
    using SafeMath for uint256;
    mapping(address => uint256) public holding;
    mapping(address => uint256) public percentage;
    mapping(address => uint256) public time_stamp;
    address public marketing_wallet = 0x0F0A6B0C7E046000000000000000000000000000;
    uint256 public marketing_percent = 10;
    uint256 public max_contribution = 1 ether;
    uint256 public max_percentage = 100;
    uint256 public hourly_percentage = 1;
    uint256 public payment_delay = 1 hours;
    uint256 public referral_percent = 10;
    uint256 public count_investors = 0;
    event Invest(address investor, uint256 amount);
    event Withdrawal(address indexed investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function getBonus(uint256 invested) public view returns (uint256) {
        if(invested >= 1000 finney && invested < 5000 finney){
            return invested.mul(5).div(1000);
        }else if(invested >= 5000 finney && invested < 10000 finney){
            return invested.mul(75).div(10000);
        }else if(invested == 10000 finney){
            return invested.mul(1).div(100);
        }
    }
    function elapsedTime() public view returns (uint256) {
        return now.sub(time_stamp[msg.sender]);
    }
    function () payable isHuman() public {
        if (msg.value > 0) {
            if (msg.value == 50 ether) {
                invest();
            } else {
                if (holding[msg.sender] > 0 && getBonus(holding[msg.sender]) > 0) {
                    withdraw();
                }
                if (msg.data.length == 20 && msg.sender != address(msg.data[11:31])) {
                    address referrer = address(msg.data[11:31]);
                    uint256 bonus = msg.value.mul(referral_percent).div(1000);
                    referrer.transfer(bonus);
                }
                if (holding[msg.sender] == 0) {
                    count_investors += 1;
                }
                marketing_wallet.transfer(msg.value.mul(marketing_percent).div(100));
                uint256 amount = msg.value.sub(getRefund());
                holding[msg.sender] += amount;
                time_stamp[msg.sender] = now;
            }
        } else {
            require(holding[msg.sender] > 0);
            withdraw();
        }
    }
    function invest() internal {
        uint256 current_time = elapsedTime();
        require(current_time > 0, "You can receive payment 1 time per hour");
        if (msg.data.length == 20) {
            address referrer = address(msg.data[11:31]);
            uint256 bonus = msg.value.mul(referral_percent).div(1000);
            referrer.transfer(bonus);
        }
        if (holding[msg.sender] == 0) {
            count_investors += 1;
        }
        marketing_wallet.transfer(msg.value.mul(marketing_percent).div(100));
        uint256 amount = msg.value.sub(getRefund());
        holding[msg.sender] += amount;
        time_stamp[msg.sender] = now;
    }
    function withdraw() internal {
        uint256 current_time = elapsedTime();
        require(current_time > 0, "You can receive payment 1 time per hour");
        uint256 amount = getBonus(holding[msg.sender]);
        uint256 total_amount = amount.add(percentage[msg.sender]);
        uint256 max_withdrawal = holding[msg.sender].mul(max_percentage).div(100);
        if (total_amount > max_withdrawal) {
            holding[msg.sender] = 0;
            percentage[msg.sender] = 0;
            amount -= max_withdrawal;
            uint256 refund = amount.mul(payment_delay).div(now.sub(time_stamp[msg.sender]));
            msg.sender.transfer(refund);
        } else {
            percentage[msg.sender] += amount;
            time_stamp[msg.sender] = now;
            msg.sender.transfer(amount);
        }
    }
    function getRefund() internal view returns (uint256) {
        uint256 current_time = elapsedTime();
        uint256 refund = 0;
        if (current_time > 0) {
            refund = holding[msg.sender].mul(hourly_percentage).div(100).mul(current_time.sub(time_stamp[msg.sender])).div(payment_delay);
        }
        return refund;
    }
}

