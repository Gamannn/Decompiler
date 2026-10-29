pragma solidity ^0.4.18;

contract Nsys {
    address public owner;
    Token public nsys;
    address public wallet;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }
}

contract Token {
    string public standard;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    bool public allowTransactions;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;

    function transfer(address _to, uint256 _value) returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function createToken(uint256 initialAmount, string tokenName, uint8 decimalUnits, string tokenSymbol) onlyOwner public {
        Token newToken = new Token();
        newToken.standard = 'Token 0.1';
        newToken.name = tokenName;
        newToken.symbol = tokenSymbol;
        newToken.decimals = decimalUnits;
        newToken.totalSupply = initialAmount * 10 ** uint256(decimalUnits);
        newToken.allowTransactions = true;
        newToken.balanceOf[wallet] = newToken.totalSupply;
        nsys = newToken;
    }
}

