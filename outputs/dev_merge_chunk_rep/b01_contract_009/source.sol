pragma solidity ^0.4.11;

contract TokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract TokenReceiver {
    function tokenFallback(address from, uint256 value, bytes data);
}

contract TokenController {

    function proxyPayment(address _owner) payable returns(bool);

    function onTransfer(address _from, address _to, uint _amount) returns(bool);

    function onApprove(address _owner, address _spender, uint _amount)
        returns(bool);
}

contract EtherToken {
    mapping (address => uint256) public balanceOf;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    address public accessPolicy;
    string public name;
    string public symbol;
    uint8 public decimals;
    string public version = '0.1';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Deposit(address indexed _from, uint256 _value);
    event Withdrawal(address indexed _to, uint256 _value);
    modifier onlyProxyOwner() {
        require(msg.sender == proxyOwner());
        _;
    }
    event SetAccessPolicy(address indexed newAccessPolicy, address oldAccessPolicy);

    function proxyOwner() constant returns (address owner);
    function approve(address _spender, uint256 _amount) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function withdraw(uint256 amount) {
        sub(balanceOf[msg.sender], amount);
        msg.sender.transfer(amount);
    }
    function sub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function setAccessPolicy(address newAccessPolicy, address newAccessController) onlyProxyOwner {
        require(AccessPolicy(accessPolicy).setAccessPolicy(newAccessPolicy, newAccessController));
        accessPolicy = newAccessPolicy;
        emit SetAccessPolicy(accessPolicy, msg.sender);
    }
    function withdrawAndSend(address _to, uint256 _amount) payable {

        if (_amount < msg.value) revert('NF_ET_NO_DEPOSIT');

        if (_amount > msg.value) {
            _amount -= msg.value;
            sub(_amount);
        }

        Withdrawal(_to, _amount);

        _to.transfer(_amount);
    }
    function contractId() constant returns (bytes32 id) { id; }
    function depositAndTransfer(address _to, uint256 _amount, bytes _data) payable {
        deposit();
        transferAndCall(_to, _amount, _data);
    }
    function transferAndCall(address _to, uint256 _value, bytes _extraData) returns (bool success) {

        if(isContract(_to)) {
            return transferToContract(_to, _value, _extraData);
        } else {
            return transferToAddress(_to, _value, _extraData);
        }
    }
    function isContract(address _addr) constant internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function transferToContract(address _to, uint256 _value, bytes _extraData) returns (bool success) {
        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] -= _value;
        if (!this.call(bytes4(bytes32(sha3("receiveApproval(address,uint256,address,bytes)"))), msg.sender, _value, this, _extraData)) { throw; }
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferToAddress(address _to, uint256 _value, bytes _extraData) returns (bool success) {
        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        TokenRecipient(_to).receiveApproval(msg.sender, _value, this, _extraData);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return transfer(_to, _value, "");
    }
    function transfer(address _to, uint256 _value, bytes _data) returns (bool success) {

        if(isContract(_to)) {
            return transferToContract(_to, _value, _data);
        }
        else {
            return transferToAddress(_to, _value, _data);
        }
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success) {
        require(approve(_spender, _value));
        if(!_spender.call(bytes4(bytes32(sha3("tokenFallback(address,uint256,bytes)"))), msg.sender, _value, _extraData)) { throw; }
        return true;
    }
    function deposit() payable {
        depositFor(msg.sender);
    }
    function depositFor(address who) payable internal {
        balanceOf[who] = safeAdd(balanceOf[who], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);

        Deposit(who, msg.value);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) { _owner; _spender; remaining; }
    function reclaim(address _token) external {
        require(_token != 0);
        if (_token == address(this)) {
            msg.sender.transfer(this.balance);
        } else {
            require(TokenController(_token).onTransfer(proxyOwner(), msg.sender, balanceOf[_token]));
        }
    }
}

