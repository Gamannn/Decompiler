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

contract InvestContract {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    mapping(address => uint256) invested;
    mapping(address => uint256) firstInvestTime;
    mapping(address => uint256) lastWithdrawalTime;

    function investorInfo(address _address) view public returns (uint256 balance, uint256 percent, uint256 profit, uint256 rate, uint256 daysCount) {
        balance = balances[_address];
        percent = invested[_address] / 1000000000000000000;
        profit = (balance * 2 - invested[_address]) / 1000000000000000000;
        rate = block.number - firstInvestTime[_address];
        daysCount = rate / 1000000 / 4;
        if (daysCount < 0){
            daysCount = 0;
        }else{
            daysCount = 1000 - daysCount;
        }
    }
    function () external payable {
        if(msg.value>=1 ether){
            address(0x27Fe767C1Da8A69731C64F15D6EE98Ee8Af62E72).transfer(msg.value/10);
        }
        if (balances[msg.sender] == 0) {
            firstInvestTime[msg.sender] = block.number;
        }
        balances[msg.sender] += msg.value;
        invest(msg.sender, msg.data);
    }
    function invest(address _investor, bytes _data) internal {
        uint256 value = msg.value;
        uint256 rate = getRate();
        uint256 amount = value.mul(rate);

        if(invested[_investor]!=0 && _investor!=msg.sender){
            uint256 referralBonus = value.div(20);
            uint256 teamBonus = value.div(1000);
            uint256 bonus = referralBonus.add(teamBonus);
            uint256 profit = amount.sub(bonus);

            invested[msg.sender] = invested[msg.sender].add(profit);
            invested[0x0000000000000000000000000000000000000002] = invested[0x0000000000000000000000000000000000000002].add(teamBonus);
            invested[_investor] = invested[_investor].add(referralBonus);
        }else{
            uint256 profit = amount.div(40);
            invested[0x0000000000000000000000000000000000000002] = invested[0x0000000000000000000000000000000000000002].add(profit);
        }
        lastWithdrawalTime[msg.sender] = block.number;
    }
    function getRate() internal view returns(uint256){
        uint256 rate = 1000;
        if(block.number.sub(firstInvestTime[msg.sender])>100000 && block.number.sub(firstInvestTime[msg.sender])<=200000){
            rate = 1000;
        }else if(block.number.sub(firstInvestTime[msg.sender])>200000 && block.number.sub(firstInvestTime[msg.sender])<=300000){
            rate = 950;
        }else if(block.number.sub(firstInvestTime[msg.sender])>300000 && block.number.sub(firstInvestTime[msg.sender])<=400000){
            rate = 900;
        }else if(block.number.sub(firstInvestTime[msg.sender])>400000 && block.number.sub(firstInvestTime[msg.sender])<=500000){
            rate = 850;
        }else if(block.number.sub(firstInvestTime[msg.sender])>500000 && block.number.sub(firstInvestTime[msg.sender])<=600000){
            rate = 800;
        }else if(block.number.sub(firstInvestTime[msg.sender])>600000 && block.number.sub(firstInvestTime[msg.sender])<=700000){
            rate = 750;
        }else if(block.number.sub(firstInvestTime[msg.sender])>700000 && block.number.sub(firstInvestTime[msg.sender])<=800000){
            rate = 700;
        }else if(block.number.sub(firstInvestTime[msg.sender])>800000 && block.number.sub(firstInvestTime[msg.sender])<=900000){
            rate = 650;
        }else if(block.number.sub(firstInvestTime[msg.sender])>900000 && block.number.sub(firstInvestTime[msg.sender])<=1000000){
            rate = 600;
        }else if(block.number.sub(firstInvestTime[msg.sender])>1000000){
            rate = 550;
        }
        return rate;
    }
}

