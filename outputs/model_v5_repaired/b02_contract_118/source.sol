pragma solidity ^0.4.24;

contract ERC20Token
{
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
}

contract SendContract {
    ERC20Token token;
    address owner;
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function sendEther(address receiver, uint amount) payable public onlyOwner
    {
        SendContract(receiver).send.value(amount)();
    }
    function sendTokens(address receiver, address tokenAddress, uint tokens) public onlyOwner
    {
        ERC20Token(tokenAddress).transferFrom(owner, receiver, tokens);
    }
}
