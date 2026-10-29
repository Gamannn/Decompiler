pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

interface TokenReceiver {
    function tokenFallback(address from, uint256 value, bytes data, string tokenName) external returns(bool success);
}

contract ERC20Token {
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) returns (bool success) {

        if (allowed[_from][msg.sender] < _amount) {
            return false;
        }

        bool result = transfer(_to, _amount);

        if (result) {
            allowed[_from][msg.sender] -= _amount;
        }

        return result;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return super.transfer(_to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) external returns (bool success) {
        return super.transfer(_to, _value, _data);
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value, bytes _data, string _custom_fallback) public returns (bool success) {
        return transfer(_to, _value, _data, _custom_fallback);
    }
}

