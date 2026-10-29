pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);

}

contract EtherTransfer {
    address owner;
    Token tokenContract;
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function sendEther(address _receiverAddress, uint256 _amount) public payable onlyOwner {
        tokenContract.transferFrom(msg.sender, _receiverAddress, _amount);
    }
    function sendTokens(address _tokenAddress, address _to, uint256 _amount) public payable onlyOwner{
        tokenContract.transferFrom(_tokenAddress,_to,_amount);
    }
}

