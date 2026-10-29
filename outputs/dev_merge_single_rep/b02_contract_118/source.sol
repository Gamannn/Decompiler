pragma solidity ^0.4.18;

contract EtherTransfer {
    address owner;
    Token tokenContract;
}

contract Token {


    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function sendEther(address receiverAddress, uint amountInWei) public payable{
        require(msg.sender == owner);
        tokenContract.sendEther(receiverAddress, amountInWei);
    }
    function sendTokens(address _tokenAddress, address _to, uint256 _amount) public payable {
        require(msg.sender == owner);
        tokenContract.transfer(_to, _amount);
    }
}

