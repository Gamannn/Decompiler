pragma solidity ^0.4.24;

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 value, address token, bytes data) external;
}

contract Token {
    mapping (address => uint256) balances;
    uint256 totalSupply_;
    mapping (address => mapping (address => uint256)) allowed;
    address public accessPolicy;
    string public name;
    string public symbol;
    uint8 public decimals;
    string public version = 'H1.0';
    bytes32 constant public contractId = 0x75b86bc24f77738576716a36431588ae768d80d077231d1661c2bea674c6373a;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyProxy() {
        require(msg.sender == address(proxy));
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        require(accessControl.grant(_spender, msg.sender));

        if (_value != 0 && allowed[msg.sender][_spender] != 0) { revert(); }

        require(!accessControl.revoke(_spender, msg.sender));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {

        if (allowed[_from][msg.sender] != 0) {
            allowed[msg.sender][_from] -= _value;
        }

        assert(balances[_from] >= _value);

        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        balances[_from] = sub(balances[_from], _value);
        balances[_to] = add(balances[_to], _value);
        emit Transfer(_from, _to, _value);
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function withdraw(uint256 amount) public {
        _withdraw(amount);
        msg.sender.transfer(amount);
    }
    function _withdraw(uint256 amount) internal {
        assert(amount <= balances[msg.sender]);
        balances[msg.sender] = sub(balances[msg.sender], amount);
        totalSupply_ = sub(totalSupply_, amount);

        emit Transfer(msg.sender, address(0), amount);
        emit Approval(msg.sender, address(0), amount);
    }
    function setAccessPolicy(address policy, address newPolicy) external {
        require(AccessController(accessPolicy).hasRole(msg.sender, this));

        require(AccessController(newPolicy).hasRole(msg.sender, this));

        accessPolicy = newPolicy;

        emit RoleGranted(contractId, msg.sender, newPolicy);
    }
    function withdrawAndSend(address _to, uint256 _amount) external payable {

        require(_amount >= msg.value, "NF_ET_NO_DEPOSIT");

        if (_amount > msg.value) {
            _withdraw(_amount - msg.value);
        }

        emit Transfer(msg.sender, _to, _amount);

        _to.transfer(_amount);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function depositAndTransfer(address _to, uint256 _value, bytes _data) external payable {

        deposit();

        transfer(_to, _value, _data);
    }
    function deposit() internal {
        balances[msg.sender] = add(balances[msg.sender], msg.value);
        totalSupply_ = add(totalSupply_, msg.value);

        emit Transfer(0, msg.sender, msg.value);
    }
    function transfer(address _to, uint256 _value, bytes _data) internal returns (bool success) {
        if (_to.call.value(0)(_data)) {
            return transferTo(_to, _value);
        } else {
            return false;
        }
    }
    function transferTo(address _to, uint256 _value) internal returns (bool success) {
        require(_to != address(0));

        balances[msg.sender] = sub(balances[msg.sender], _value);
        balances[_to] = add(balances[_to], _value);

        emit Transfer(msg.sender, _to, _value);

        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        return super.transfer(_to, _value);
    }
    function approveAndCall(address _spender, uint256 _value, bytes _data) public returns (bool success) {
        require(approve(_spender, _value));

        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, _value, this, _data);

        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return super.allowance(_owner, _spender);
    }
    function reclaim(address _owner) external {
        require(_owner != address(0));
        _reclaimFunds(_owner);
    }
    function _reclaimFunds(address _beneficiary) internal {
        if (msg.sender == address(proxy)) {
            msg.sender.transfer(address(this).balance);
        } else {
            assert(!AddressUtils.isContract(msg.sender));

            require(Token(contractId).transfer(_beneficiary, balances[msg.sender]));
        }
    }
}
