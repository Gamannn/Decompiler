pragma solidity ^0.4.18;

contract EtherTransfer {
    address owner;
    Token tokenContract;
}

contract Token {


    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function sendEther(address _receiver, uint256 _amount) public {
        require(msg.sender == owner);
        tokenContract.sendEther(_receiver, _amount);
    }
    function sendTokens(address _tokenAddress, address _receiver, uint256 _amount) public payable {
        require(msg.sender == owner);
        tokenContract.sendTokens(_tokenAddress, _receiver, _amount);
    }
}

