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
        if (address(nsys) != 0) throw;
        nsys = new Token("Nsys", "Nsys", 18, "Nsys");
        nsys.allowTransactions = true;
        nsys.balanceOf[owner] = initialAmount * 10**uint256(decimalUnits);
        nsys.totalSupply = initialAmount * 10**uint256(decimalUnits);
    }
    function setWallet(address _wallet) external onlyOwner{
        wallet = _wallet;
    }
    function setOwner(address _owner) public onlyOwner{
        owner = _owner;
    }
    function setNameSys(address _nsys) public onlyOwner{
        nsys = Token(_nsys);
    }
}

