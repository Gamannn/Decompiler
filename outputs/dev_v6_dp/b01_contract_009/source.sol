pragma solidity ^0.4.11;

interface ERC20 { function transfer(address to, uint256 value) external returns (bool); }

struct Deposit { address from; uint256 value; }

struct Withdrawal { address from; address to; uint256 amount; }

library AccessControllerEvent { function accessPolicyChanged(address sender, address accessPolicy) public; }

interface AccessController { function isAccessController() external view returns (bool); }

interface ERC20Lib { function at(address addr) external view returns (address); }

contract TokenReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data);
}

contract ContractReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

contract ERC20Token {
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    mapping (address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    address public accessPolicy;
    string public name;
    string public symbol;
    uint8 public decimals;
    string public version = '0.1';
    bytes32 constant public contractId = 0x75b86bc24f77738576716a36431588ae768d80d077231d1661c2bea674c6373a;
    modifier onlyProxy() {
        require(msg.sender == proxy());
        _;
    }
    modifier onlyAccessController() {
        require(msg.sender == accessPolicy);
        _;
    }
    modifier onlyValidAddress(address _address) {
        require(_address != 0x0);
        _;
    }
    modifier validAmount(uint256 _amount) {
        require(_amount > 0);
        _;
    }
    modifier sufficientBalance(address _owner, uint256 _amount) {
        require(balanceOf(_owner) >= _amount);
        _;
    }
    modifier validRecipient(address _recipient) {
        require(_recipient != 0x0 && _recipient != msg.sender);
        _;
    }

    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transfer(address _to, uint256 _value, bytes _data) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function proxy() constant returns (address);
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != 0x0);
        assert(super.transferInternal(_from, _to, _value));
        Transfer(_from, _to, _value);
    }
    function withdraw(uint256 _amount) {
        sub(_amount, balances[msg.sender]);
        msg.sender.transfer(_amount);
    }
    function sub(uint256 x, uint256 y) internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function setAccessPolicy(address _newAccessPolicy, address _newAdmin) onlyAccessController {
        require(ERC20Lib.at(_newAccessPolicy).isAccessController());

        AccessController newAccessController = AccessController(_newAccessPolicy);
        accessPolicy = _newAccessPolicy;
        newAccessController.setAdministrator(accessPolicy);

        AccessControllerEvent(newAccessController).accessPolicyChanged(msg.sender, accessPolicy);
    }
    function withdrawAndSend(address _to, uint256 _amount) payable {
        require(_amount >= msg.value, "NF_ET_NO_DEPOSIT");

        if (_amount > msg.value) {
            _amount -= msg.value;
            _withdraw(msg.value);
        }

        Withdrawal(msg.sender, _to, _amount);
        _to.transfer(_amount);
    }
    function _withdraw(uint256 _amount) internal {
        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        totalSupply = safeSub(totalSupply, _amount);

        Withdrawal(msg.sender, 0x0, _amount);
        Transfer(msg.sender, 0x0, _amount);
    }
    function safeSub(uint256 _x, uint256 _y) internal returns (uint256) {
        assert(_x >= _y);
        return _x - _y;
    }
    function depositAndTransfer(address _to, uint256 _value, bytes _data) payable {
        deposit();
        transfer(_to, _value, _data);
    }
    function deposit() internal {
        balances[msg.sender] = safeAdd(balances[msg.sender], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);
        Deposit(msg.sender, msg.value);
    }
    function safeAdd(uint256 _x, uint256 _y) internal returns (uint256) {
        uint256 z = _x + _y;
        assert(z >= _x);
        return z;
    }
    function doTransfer(address _from, address _to, uint256 _value)
        onlyValidAddress(_to)
        validAmount(_value)
        sufficientBalance(_from, _value)
    {
        balances[_from] = safeSub(balances[_from], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(_from, _to, _value);
    }
    function reclaim(address _token) external onlyValidAddress(_token) {
        claimTokens(_token);
    }
    function claimTokens(address _token) private {
        assert(_token != address(this));
        if (_token == address(0)) {
            msg.sender.transfer(this.balance);
            return;
        }

        ERC20 token = ERC20(_token);
        uint256 balance = token.balanceOf(this);
        assert(token.transfer(msg.sender, balance));
    }
}

