pragma solidity ^0.4.11;

contract Token {
    string public constant name = "Token";
    string public constant symbol = "TKN";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 10**25;
    address public owner;
    bool private _enabled = true;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier enabled { require(_enabled); _; }
    modifier onlyOwner { require(msg.sender == owner); _; }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        if (balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[_from] -= _value;
            allowance[_from][msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function disable() onlyOwner {
        totalSupply = now;
    }
    function withdraw() onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function enable() external onlyOwner {
        _enabled = true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balanceOf[msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
}

