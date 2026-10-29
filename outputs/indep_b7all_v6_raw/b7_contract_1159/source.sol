pragma solidity ^0.4.24;

interface ContractReceiver {

    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

interface ApproveAndCallFallBack {
    function receiveApproval(address _from, uint256 _amount, address _token, bytes _data) external;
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
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {

        if (allowed[_from][msg.sender] < _amount) return false;
        else {
            bool res = transfer(_from, _to, _amount);
            if (res) {
                allowed[_from][msg.sender] -= _amount;
            }
            return true;
        }
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _amount) returns (bool success) {
        return super.transfer(_to, _amount);
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        return _transfer(msg.sender, _to, _value, _data);
    }
    function _transfer(address _from, address _to, uint _value, bytes _data) internal returns (bool success) {

        if (_value > 0 && balances[_from] >= _value) {
            balances[_from] -= _value;
            balances[_to] += _value;

            emit Transfer(_from, _to, _value);

            if(isContract(_to)) {
                ContractReceiver receiver = ContractReceiver(_to);
                receiver.tokenFallback(_from, _value, _data);
            }

            return true;
        } else {
            return false;
        }
    }
    function isContract(address _addr) private view returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function approveAndCall(address _spender, uint256 _amount, bytes _extraData) public returns (bool success) {
        if (approve(_spender, _amount)) {
            ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _amount, this, _extraData);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value, bytes _data, string _custom_fallback) public returns (bool success) {
        return transfer(_to, _value, _data, _custom_fallback);
    }
}

