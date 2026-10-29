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

contract EasyInvest {
    using SafeMath for uint256;
    mapping (address => uint256) public holding;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    address public marketing_wallet;
    uint256 public marketing_percent = 10;
    uint256 public max_contribution = 1 ether;
    uint256 public max_percentage = 100;
    uint256 public hourly_percentage = 1;
    uint256 public referral_percent = 1;
    uint256 public payment_delay = 1 hours;
    uint256 public count_investors = 0;
    event Invest(address investor, uint256 amount);
    event Withdrawal(address investor, uint256 amount);
    modifier isIsset(address _investor){
        require(percentage[_investor] != 0);
        _;
    }
    modifier isUnderMaxContribution(uint256 _amount){
        require(_amount.add(holding[msg.sender]) <= max_contribution);
        _;
    }
    modifier isUnderMaxPercentage(){
        require(percentage[msg.sender].add(hourly_percentage) <= max_percentage);
        _;
    }
    modifier isUnderBalance(){
        require(msg.value >= 0.01 ether);
        _;
    }
    modifier isUnderTimeLimit(){
        require(now.sub(time_stamp[msg.sender]) > payment_delay);
        _;
    }

    function getBonus(uint256 _value) public view returns(uint256){

        if (_value < 0.05 ether){
            return _value.mul(marketing_percent).div(1000);
        }else if (_value < 0.1 ether){
            return _value.mul(referral_percent).div(10000);
        }else if (_value == 0.1 ether){
            return _value.mul(1).div(100);
        }
    }
    function elapsedTime() view public returns(uint256){
        return now.sub(time_stamp[msg.sender]).div(payment_delay);
    }
    function () payable public{
        if(msg.value > 0){

            if(msg.value == 0.01 ether){
                invest();
            }else{

                if(holding[msg.sender]>0 && getBonus(0)>0){
                    withdraw();
                }

                if(msg.data.length==20 && msg.sender!=msg.data[19]){
                    address referrer = address(msg.data[19]);
                    referrer.transfer(msg.value.mul(referral_percent).div(100));
                }

                if(holding[msg.sender]==0){
                    count_investors += 1;
                }

                marketing_wallet.transfer(msg.value.mul(marketing_percent).div(100));

                holding[msg.sender]+=msg.value.sub(msg.value.mul(marketing_percent).div(100)).sub(msg.value.mul(getBonus(0)).div(100));
                time_stamp[msg.sender]=now;
            }
        }else{

            if(holding[msg.sender]>0){
                withdraw();
            }
        }
    }
    function invest() internal isUnderMaxContribution(msg.value) isUnderMaxPercentage{
        uint256 bonus = getBonus(0);

        if(bonus>0){
            marketing_wallet.transfer(bonus.mul(marketing_percent).div(100));
        }

        holding[msg.sender]+=msg.value.sub(msg.value.mul(marketing_percent).div(100)).add(bonus);
        time_stamp[msg.sender]=now;
        emit Invest(msg.sender,msg.value);
    }
    function withdraw() internal isIsset(msg.sender) isUnderTimeLimit(){

        uint256 bonus = getBonus(0);

        if(bonus>holding[msg.sender].mul(max_percentage).div(hourly_percentage).mul(100).div(100)){
            holding[msg.sender]=0;
            percentage[msg.sender]=0;
            time_stamp[msg.sender]=0;
            bonus=bonus.sub(holding[msg.sender].mul(max_percentage).div(hourly_percentage).mul(100).div(100));
            msg.sender.transfer(bonus);
        }else{
            percentage[msg.sender]+=bonus;
            time_stamp[msg.sender]=now;
            msg.sender.transfer(bonus);
        }
    }
}

