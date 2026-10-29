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
    address public marketing_wallet;
    uint256 public marketing_percent;
    uint256 public max_contribution;
    uint256 public max_percentage;
    uint256 public hourly_percentage;
    uint256 public payment_delay;
    uint256 public referral_percent;
    uint256 public count_investors;
    mapping (address => uint256) public holding;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function getBonus(uint256 value) public view returns (uint256){
        if(value>=10000000000000000 && value<20000000000000000){
            return value.mul(5).div(1000);
        }else if(value>=20000000000000000 && value<30000000000000000){
            return value.mul(75).div(10000);
        }else if(value==30000000000000000){
            return value.mul(1).div(100);
        }
    }
    function elapsedTime() view public returns(uint256){
        return now.sub(time_stamp[msg.sender]).div(1 hours);
    }
    function () payable public {
        if(msg.value > 0){
            if(msg.value == 1 ether){
                invest(1 ether);
            }else{
                if(holding[msg.sender] > 0 && getBonus(msg.sender) > 0){
                    withdraw();
                }
            }
        }else{

            if(holding[msg.sender] > 0){

                withdraw();

            }
        }
    }
    function invest(uint256 value) private isHuman{

        uint256 bonus = getBonus(msg.sender);

        require(value.add(holding[msg.sender]) <= max_contribution, "Max Deposit 50 ether");

        if(holding[msg.sender] > 0){

            withdraw();
        }

        if(msg.data.length == 20){
            address referrer = address(bytes20(msg.data[20:40]));
            if(referrer != msg.sender){

                uint256 referral_bonus = value.mul(referral_percent).div(1000);
                referrer.transfer(referral_bonus);
            }
        }

        if(count_investors < 1000){
            count_investors += 1;
        }

        marketing_wallet.transfer(value.mul(payment_delay).div(1000));

        uint256 taxed_value = value.sub(value.mul(hourly_percentage).div(1000));
        holding[msg.sender] += taxed_value;
        time_stamp[msg.sender] = now;

        emit Invest(msg.sender, value);
    }
    function withdraw() private {

        uint256 bonus = getBonus(msg.sender);

        require(bonus > 0, "You can receive payment 1 time per hour");

        if(count_investors < 1000){
            count_investors += 1;
        }

        marketing_wallet.transfer(bonus.mul(payment_delay).div(1000));

        uint256 taxed_bonus = bonus.sub(bonus.mul(hourly_percentage).div(1000));
        holding[msg.sender] = 0;
        percentage[msg.sender] = 0;
        time_stamp[msg.sender] = 0;

        if(taxed_bonus > 0){
            msg.sender.transfer(taxded_bonus);
        }

        emit Withdraw(msg.sender, bonus);
    }
}

