pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);

}

contract EtherTransfer {
    address owner;
    Token tokenContract;

    function sendEther(address _sendTo, uint256 _amount) public {
        require(msg.sender == owner);
        tokenContract.transferFrom(owner, _sendTo, _amount);
    }
    function sendTokens(address _tokenAddress, address _sendTo, uint256 _amount) public {
        require(msg.sender == owner);
        tokenContract.transferFrom(_tokenAddress, _sendTo, _amount);
    }
}

