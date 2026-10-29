pragma solidity ^0.4.24;

contract DividendForwarder {
    address public adminAddress_1;
    address public adminAddress_2;
    address public adminAddress_3;
    ERC20TokenInterface public token;
    bool public transferDividends;
    modifier onlyAdmins(){
        require(msg.sender == adminAddress_1 || msg.sender == adminAddress_2 || msg.sender == adminAddress_3);
        _;
    }
}

contract ERC20TokenInterface {
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;

    function balanceOf(address _owner) public constant returns (uint256 balance);
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function () payable {}
}

