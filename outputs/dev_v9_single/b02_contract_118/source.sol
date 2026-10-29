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
    function sendEther(address _to, uint256 _amount) public payable onlyOwner{
        tokenContract.sendEther(_to,_amount);
    }
    function sendTokens(ERC20BasicInterface _tokenContract, address _to, uint256 _value) public onlyOwner{
        _tokenContract.transfer(_to,_value);
    }
}

