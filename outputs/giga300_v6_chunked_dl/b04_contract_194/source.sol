pragma solidity ^0.4.18;

contract SuperToken {
    string public constant name = "SuperToken";
    string public constant symbol = "STK";
    uint8 public constant decimals = 18;
    mapping(address => uint256) public balanceOf;
    uint256 public totalSupply = 0;
    event Transfer(address indexed from, address indexed to, uint value);

    function transfer(address _to, uint256 _value) public returns(bool ok) {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function mint(uint256 _amount) public payable returns(bool success) {
        require(msg.value >= _amount * price());

        totalSupply += _amount;
        balanceOf[msg.sender] += _amount;
        return true;
    }
    function price() view public returns(uint256 amount) {
        return 1 ether / totalSupply;
    }
}

