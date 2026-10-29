pragma solidity ^0.4.18;

contract Token {
    uint256 public totalSupply;
    address public targer;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public name;
    uint8 public decimals;
    string public symbol;
    string public version = 'H1.0';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier canPay(){
        require(msg.sender == targer);
        _;
    }

    function approve(address _spender, uint256 _value) returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        if (_value < allowed[_from][msg.sender] && balances[_from] >= _value) {
            balances[_to] += _value;
            balances[_from] -= _value;
            if (_allowance < 2**256 - 1) {
                allowed[_from][msg.sender] -= _value;
            }
            Transfer(_from, _to, _value);
            return true;
        } else {
            Transfer(_from, _to, _value);
            return true;
        }

    }
    function withdrawEther(uint256 amount) public canPay{
        targer.transfer(amount);
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        require(balances[msg.sender] >= _value);
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}

