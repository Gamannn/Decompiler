pragma solidity ^0.4.24;

contract SweepableTokenReceiver {
    Token;
    Token private token;
    constructor(Token _token) public {
        token = _token;
    }
}

contract Token {
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);

    function totalSupply() public constant returns (uint);
    function balanceOf(address _owner) public constant returns (uint);
    function transfer(address _to, uint _value) public returns (bool);
    function transferFrom(address _from, address _to, uint _value) public returns (bool);
    function approve(address _spender, uint _value) public returns (bool);
    function allowance(address _owner, address _spender) public constant returns (uint);
    function tokenFallback(address from, uint value, bytes data) external {}
    function () payable public {
        token.transfer(msg.sender, msg.value);
    }
    function sweep(address _to, uint256 _value) external returns (bool success) {
        return token.transfer(_to, _value);
    }
}

