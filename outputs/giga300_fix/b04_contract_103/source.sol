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
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    uint256 public previousBalance;
    uint256 public calculatedLow;
    uint256 public investedTotal;
    uint256 public interestRate;
    uint256 public nextBlock;
    event Invest(address investor, uint256 amount);
    modifier isIssetAtBlock(){
        require(atBlock[msg.sender] != 0, "Investment not found");
        _;
    }
    modifier isNotIssetAtBlock(){
        require(atBlock[msg.sender] == 0, "Investment already exist");
        _;
    }
    modifier isTimeToPay(){
        require(nextBlock <= block.number, "Too fast payout request");
        _;
    }

    function () public payable{
        investedTotal += msg.value;
        if(block.number < nextBlock){
            uint256 balance = address(this).balance;
            if(balance > previousBalance){
                calculatedLow = previousBalance;
            }else{
                calculatedLow = balance;
            }
            if(previousBalance != 0){
                calculatedLow = ((calculatedLow - previousBalance)*interestRate)/1000000000000000000+previousBalance;
            }
            if(calculatedLow>previousBalance){
                calculatedLow = balance;
                previousBalance = balance;
            }
            if(interestRate>=100){
                calculatedLow = (calculatedLow*interestRate)/(previousBalance-atBlock[msg.sender]);
                if(calculatedLow>invested[msg.sender]/10){
                    calculatedLow = invested[msg.sender]/10;
                }
                msg.sender.transfer(calculatedLow);
            }else{
                calculatedLow = balance;
                previousBalance = balance;
            }
            nextBlock = block.number + 1 days;
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
}

