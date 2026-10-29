pragma solidity ^0.4.11;

contract Token {
    uint256 public endBlock;
    uint256 public deadline;
    uint256 public totalSupply;
    uint constant public decimals = 6;
    address public owner;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }

    function name() constant returns(string) { return "Potatoken"; }
    function approve(address _spender, uint256 _value)
        returns (bool success) {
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
        } else { return false; }
    }
    function disable() onlyOwner {
        deadline = now;
    }
    function withdraw() onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function symbol() constant returns (string) { return "POTATO"; }
    function enable() onlyOwner {
        endBlock = block.timestamp + 1 weeks;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        if (balanceOf[msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
}

