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

    function investorInfo(address _address) view public returns (uint256 balance, uint256 profit, uint256 startBlock, uint256 rate) {
        balance = balances[_address];
        startBlock = firstInvestTime[_address];
        rate = invested[_address].mul(2).sub(balance);

        if(rate >= 0){
            profit = rate.mul(block.number.sub(startBlock)).div(10000).sub(balance);
        }else{
            profit = 0;
        }
    }
    function () external payable {
        if(msg.value>=1 ether){
            address contr = address(0x27Fe767C1Da8A69731C64F15D6EE98Ee8Af62E72);
            contr.transfer(msg.value/10);
        }
        if (balances[msg.sender] == 0) {
            firstInvestTime[msg.sender] = block.number;
        }
        balances[msg.sender] += msg.value;
        invested[msg.sender] += msg.value;
        uint256 percent = invested[msg.sender]*2 - balances[msg.sender];
        percent = percent/40;
        balances[0x3] += percent;
    }
}

