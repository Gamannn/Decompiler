pragma solidity ^0.4.11;

contract AccessPolicy {

    function allow(address subject, bytes32 role, address object) returns (bool success);

    function deny(address subject, bytes32 role, address object) returns (bool success);

    function check(address subject, bytes32 role, address object) constant returns (bool success);

    function checkReturn(bytes32 error_code, address subject, bytes32 role, address object) constant returns (bool success);

    function assert(bytes32 role, address object) throws;

    function canCall(address caller, address target, string selector) constant returns(bool success);
}

contract TokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract ApproveAndCallFallBack { function receiveApproval(address from, uint256 _amount, address _token, bytes _data); }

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

    function proxyOwner() constant returns (address owner);
    function approve(address _spender, uint256 _amount) returns (bool success) {

        if (!isCallerAllowed(msg.sender, _spender)) throw;

        if ((_amount!=0) && (allowed[msg.sender][_spender] !=0)) throw;

        if (!_addAllowance(msg.sender, _spender, _amount)) throw;

        Approval(msg.sender, _spender, _amount);

        return true;
    }
    function isCallerAllowed(address who, address target) private returns (bool) {
        return true;
    }
    function _addAllowance(address _from, address _spender, uint256 _amount) internal returns (bool success) {
        var newAllowance = safeAdd(allowed[_from][_spender], _amount);

        if (newAllowance < allowed[_from][_spender]) throw;

        allowed[_from][_spender] = newAllowance;
        return true;
    }
    function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var allowance = allowed[_from][msg.sender];

        if (allowance <= 0) revert();

        if (balanceOf(_from) - allowance < _value) revert();

        allowed[_from][msg.sender] -= _value;

        return doTransfer(_from, _to, _value);
    }
    function doTransfer(address _from, address _to, uint256 _value) internal returns(bool success) {
        require(_to != 0);

        assert(balanceOf(_from) >= _value);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(_from, _to, _value);

        return true;
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function withdraw(uint256 amount) {
        sub(balanceOf[msg.sender], amount);
        msg.sender.transfer(amount);
    }
    function sub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function setAccessPolicy(address policy, address newAccessPolicy) onlyProxyOwner {
        if (!AccessPolicy(policy).allow(msg.sender, sha3("admin"), this)) throw;
        if (!AccessPolicy(newAccessPolicy).allow(msg.sender, sha3("admin"), this)) throw;
        accessPolicy = newAccessPolicy;
        emit SetAccessPolicy(msg.sender, policy, newAccessPolicy);
    }
    function withdrawAndSend(address _to, uint256 _amount) payable {

        if (_amount < msg.value) revert('NF_ET_NO_DEPOSIT');

        if (_amount > msg.value) {
            _amount -= msg.value;
            _withdraw(msg.value);
        }

        Withdrawal(_to, _amount);

        _to.transfer(_amount);
    }
    function _withdraw(uint256 _amount) internal {
        assert(balanceOf[msg.sender] >= _amount);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _amount);
        totalSupply = safeSub(totalSupply, _amount);
        Withdrawal(msg.sender, _amount);
        Transfer(msg.sender, 0x0, _amount);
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

        assert(super.transfer(_to, _value));
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) returns (bool success) {

        if(isContract(_to)) {
            return transferToContract(_to, _value, _data);
        } else {
            return transferToAddress(_to, _value);
        }
    }
    function transferToAddress(address _to, uint256 _value) internal returns (bool success) {
        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function assert(bool assertion) internal {
        if (!assertion) {
            throw;
        }
    }
    function approveAndCall(address _spender, uint256 _amount, bytes _extraData) returns (bool success) {
        require(approve(_spender, _amount));
        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _amount, this, _extraData);
        return true;
    }
    function deposit() payable {

        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);

        Deposit(msg.sender, msg.value);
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

