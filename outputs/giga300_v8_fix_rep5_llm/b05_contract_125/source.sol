pragma solidity ^0.4.24;

contract Token {

    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract SweepableTokenReceiver {
    Token private _token;

    function sweep(address payable receiver, uint amount) external returns (bool) {
        return _token.delegateCall(msg.data);
    }
    function tokenFallback(address from, uint value, bytes data) external {}
    function () external payable {
        _token.delegateCall(msg.data);
    }
}

