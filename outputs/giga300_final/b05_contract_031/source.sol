pragma solidity ^0.4.23;

contract EtherDistributor {
    address public owner;
    uint256 public getCurrentBalance;
    event EtherDistributed(address indexed _toAddress, uint256 _amount);

    function () payable {}
    function distribution()
    public payable
    {
    	require(msg.sender == owner);
    	owner.transfer(address(this).balance);
    }
}

