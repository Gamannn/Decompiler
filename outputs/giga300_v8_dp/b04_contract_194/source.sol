pragma solidity ^0.4.24;

contract SuperToken {
    string constant public name = "SuperToken";
    string constant public symbol = "STK";
    uint8 constant public decimals = 18;
    mapping(address => uint256) public balanceOf;
    uint256 public totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }

    function burn(uint256 value) public returns (bool success) {
        require(balanceOf[msg.sender] >= value);

        balanceOf[msg.sender] -= value;
        totalSupply -= value;
        return true;
    }
    function mint(uint256 amount) payable public {

        if (msg.value < totalSupply * amount) revert();

        totalSupply += amount;
        balanceOf[msg.sender] += amount;
    }
    function transfer(address to, uint256 value) public onlyPayloadSize(2) returns (bool success) {
        require(balanceOf[msg.sender] >= value);
        balanceOf[msg.sender] -= value;
        balanceOf[to] += value;
        emit Transfer(msg.sender, to, value);
        return true;
    }
}

