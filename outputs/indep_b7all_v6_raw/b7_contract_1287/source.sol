pragma solidity ^0.4.18;

contract Token {

    function totalSupply() constant returns (uint256 supply) {}

    function balanceOf(address _owner) constant returns (uint256 balance) {}

    function transfer(address _to, uint256 _value) returns (bool success) {}

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

    function approve(address _spender, uint256 _value) returns (bool success) {}

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    uint public decimals;
    string public name;
}

contract FlushableTokenHolder {
    address public parentAddress;
    modifier onlyParent {
        require(msg.sender == parentAddress);
        _;
    }

    function flushTokens(address tokenContract) external onlyParent {
        Token token = Token(tokenContract);
        if (token.balanceOf(this) == 0) return;
        token.transfer(parentAddress, token.balanceOf(this));
        Transfer(tokenContract, token.balanceOf(this));
    }
    function flush() external onlyParent {
        parentAddress.transfer(this.balance);
    }
}

