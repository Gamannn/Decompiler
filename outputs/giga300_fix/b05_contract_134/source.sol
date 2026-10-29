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

contract Dividends {
    using SafeMath for uint256;
    mapping(address => uint256) private investorDividend;
    mapping(address => uint256) private lastTimeUpdate;
    address owner;
    uint constant FEE = 4;
    uint constant ADMIN_FEE = 4;
    event Invest(address investor, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender==owner);
        _;
    }

    function getInvestorDividend(address _investor) public view returns(uint256){
        return investorDividend[_investor].mul(now.sub(lastTimeUpdate[_investor])).div(1 days).div(100);
    }
    function () payable public{
        uint256 dividend = getInvestorDividend(msg.sender);
        if(dividend>=this.balance){
            dividend=this.balance;
        }
        msg.sender.transfer(dividend);

        lastTimeUpdate[msg.sender] = now;
        investorDividend[msg.sender]+=msg.value;
        if(msg.value>0){
            owner.transfer(msg.value*FEE/100);
        }
    }
    function ADMIN_FEE() public pure returns(uint){
        return ADMIN_FEE;
    }
    function FEE() public pure returns(uint){
        return FEE;
    }
}

