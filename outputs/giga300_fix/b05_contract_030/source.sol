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

contract Lottery {
    using SafeMath for uint256;
    uint256 private _totalSupply;
    uint256 private _supplyIncrement;
    uint256 public lottoIndex;
    uint256 public ticketPrice;
    bool public AddTicket;
    uint256 public getLastTicketTime;
    uint256 public getBalance;
    address owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner(){
    	require(msg.sender==owner);
    	_;
    }

    function withdraw() external onlyOwner{
    	lottoIndex += 1;
    	getLastTicketTime = 0;
    	getBalance = 0;
    	owner.transfer(address(this).balance);
    }
}

