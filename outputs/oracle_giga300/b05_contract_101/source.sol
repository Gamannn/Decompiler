pragma solidity ^0.4.15;

contract PotaToken {
    string public constant symbol = "POTATO";
    string public constant name = "PotaToken";
    uint8 public constant decimals = 6;
    uint256 _totalSupply = 1;
    uint256 deadline;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        if (msg.sender != owner) {
            revert();
        }
        _;
    }

    function approve(address _spender, uint256 _amount) returns (bool success) {
         allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
         return true;
    }
    function totalSupply() constant returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) returns (bool success) {
        if (balances[_from] >= _amount
            && allowed[_from][msg.sender] >= _amount
            && _amount > 0
            && balances[_to] + _amount > balances[_to]) {
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(_from, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function disable() {
    	require (msg.sender == owner );
    	deadline = now;
    }
    function withdraw() {
    	require ( msg.sender == owner );
    	msg.sender.transfer(this.balance);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function enable() {
    	require (msg.sender == owner);
    	deadline = now + 7 * 1 days;
    }
    function transfer(address _to, uint256 _amount) returns (bool success) {
        if (balances[msg.sender] >= _amount
            && _amount > 0
            && balances[_to] + _amount > balances[_to]) {
           balances[msg.sender] -= _amount;
           balances[_to] += _amount;
           Transfer(msg.sender, _to, _amount);
           return true;
       } else {
           return false;
       }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

