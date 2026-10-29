pragma solidity ^0.4.13;

contract EtherDistribution {
    address public owner;
    uint public getCurrentBalance;
    event Transfer(address indexed _to, uint _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable {}
    function distribution() payable external onlyOwner{
        owner.transfer(this.balance);
    }
}

