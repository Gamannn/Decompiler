pragma solidity ^0.4.11;

contract AbstractToken is AbstractTokenImpl {

    function AbstractToken()
        AbstractTokenImpl(
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000"
        )
    {}

}

contract AbstractTokenLockableImpl is AbstractTokenImpl {

    struct Lock {
        uint256 value;
        uint256 untilBlockNumber;
    }

    mapping (address => Lock[]) locks;

    function AbstractTokenLockableImpl(address _accessPolicy, string _name, string _symbol)
    AbstractTokenImpl(_accessPolicy, _name, _symbol)
    {}

    function lock(address _owner, uint256 _value, uint256 _untilBlockNumber) external {
        require(isCallerInRole('lock', msg.sender));
        doLock(_owner, _value, _untilBlockNumber);
    }

    function doLock(address _owner, uint256 _value, uint256 _untilBlockNumber) private {
        require(0 < _value);
        require(now < _untilBlockNumber);

        balances[_owner] = safeAdd(balances[_owner], _value);
        totalSupply_ = safeAdd(totalSupply_, _value);

        locks[_owner].push(Lock({
            value: _value,
            untilBlockNumber: _untilBlockNumber
        }));

        Deposit(_owner, _value);
    }

    function safeAdd(uint256 x, uint256 y) internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }

    function isCallerInRole(string role, address who) private returns (bool) {
        return AccessPolicyInterface(accessPolicy).isCallerInRole(role, who);
    }

    event Deposit(address indexed _owner, uint256 _value);
}

contract Token is AbstractToken {

    function Token()
        AbstractToken(
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000"
        )
    {}

}

contract TokenLockable is AbstractTokenLockableImpl {

    function TokenLockable()
        AbstractTokenLockableImpl(
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000",
            "0x0000000000000000000000000000000000000000"
        )
    {}

}

contract AbstractTokenImpl {
    mapping (address => uint256) balances;
    uint256 totalSupply_;
    mapping (address => mapping (address => uint256)) allowed;
    address public accessPolicy;
    string public name;
    string public symbol;
    uint8 public decimals;
    string public version = '1.0';
    bytes32 constant CONTRACT_ID = 0x0000000000000000000000000000000000000000000000000000000000000001;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function AbstractTokenImpl(address _accessPolicy, string _name, string _symbol)
    {
        require(0x0 != _accessPolicy);
        accessPolicy = _accessPolicy;
        name = _name;
        symbol = _symbol;
    }
    function totalSupply() constant returns (uint256 supply) { supply; }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (_value > 0 && msg.sender != _to && balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            assert(balances[msg.sender] >= _value);
            assert(balances[_to] + _value > balances[_to]);
            balances[msg.sender] -= _value;
            assert(balances[msg.sender] == balances[msg.sender] - _value);
            balances[_to] += _value;
            assert(balances[_to] == balances[_to] + _value);
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (_value > 0 && _from != _to && balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            assert(balances[_from] >= _value);
            assert(allowed[_from][msg.sender] >= _value);
            assert(balances[_to] + _value > balances[_to]);
            balances[_to] += _value;
            assert(balances[_to] == balances[_to] + _value);
            balances[_from] -= _value;
            assert(balances[_from] == balances[_from] - _value);
            allowed[_from][msg.sender] -= _value;
            assert(allowed[_from][msg.sender] == allowed[_from][msg.sender] - _value);
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        if (_value <= 0) {
            allowed[msg.sender][_spender] = 0;
            Approval(msg.sender, _spender, 0);
            return true;
        } else if (balances[msg.sender] >= _value && allowed[msg.sender][_spender] + _value >= allowed[msg.sender][_spender]) {
            assert(balances[msg.sender] >= _value);
            assert(allowed[msg.sender][_spender] + _value >= allowed[msg.sender][_spender]);
            allowed[msg.sender][_spender] = _value;
            Approval(msg.sender, _spender, _value);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferAllowed(address , address _from) internal returns (bool) {
        return true;
    }
    function withdraw(uint256 _amount)
    {
        require(_amount <= balances[msg.sender]);

        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        totalSupply_ = safeSub(totalSupply_, _amount);

        Withdrawal(msg.sender, _amount);
        Transfer(msg.sender, 0, _amount);
    }
    function safeSub(uint256 x, uint256 y) internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function setAccessPolicy(address admin, address policy) {
        if (CONTRACT_ID != msg.sender) throw;
        accessPolicy = policy;
        SetAccessPolicy(admin, policy);
    }
    function withdrawAndSend(address _to, uint256 _amount) payable {
        require(msg.value >= _amount);
        if (msg.value < _amount) {
            _withdraw(_amount - msg.value);
        }
        Withdraw(msg.sender, _to, _amount);
        _to.transfer(_amount);
    }
    function _withdraw(uint256 _amount) internal {
        assert(balances[msg.sender] >= _amount);
        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        totalSupply_ = safeSub(totalSupply_, _amount);
        Withdraw(msg.sender, 0, _amount);
    }
    function Withdraw(address indexed _from, address indexed _to, uint256 _value) {}
    function contractId() constant returns(bytes32 id) {
        id = CONTRACT_ID;
    }
    function depositAndTransfer(address _to, uint256 _amount, bytes _data) payable {
        deposit();
        transfer(_to, _amount, _data);
    }
    function deposit() private {
        balances[msg.sender] = safeAdd(balances[msg.sender], msg.value);
        totalSupply_ = safeAdd(totalSupply_, msg.value);
        Deposit(msg.sender, msg.value);
    }
    function safeAdd(uint256 x, uint256 y) internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function checkForZeroAddress(address _addr) internal {
        require(0x0 != _addr);
    }
    function Deposit(address from, uint256 amount) private {}
}

// dropped 3 malformed fragment(s) from the model output
