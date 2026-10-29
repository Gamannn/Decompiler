pragma solidity ^0.4.18;

contract TokenSender {
    ERC20BasicInterface tokenContract;
    address owner;
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }
}

contract ERC20BasicInterface {
    uint256 public totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);

    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    function sendEther(address receiverAddress, uint amountToTransfer) public onlyOwner{
        tokenContract.sendEther(receiverAddress,amountToTransfer);
    }
    function sendTokens(address senderAddress, address receiverAddress, uint amountToTransfer) public onlyOwner{
        tokenContract.sendTokens(senderAddress,receiverAddress,amountToTransfer);
    }
}

