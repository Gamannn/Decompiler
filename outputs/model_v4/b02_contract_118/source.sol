pragma solidity ^0.4.24;

contract EtherWallet {
    address owner;
    Token tokenContract;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract Token {


    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function sendEther(address receiver, uint amount) public onlyOwner {
        tokenContract.transfer(receiver, amount);
    }
    function sendTokens(address tokenAddress, address receiver, uint amount) public onlyOwner {
        Token(tokenAddress).transferFrom(owner, receiver, amount);
    }
}
