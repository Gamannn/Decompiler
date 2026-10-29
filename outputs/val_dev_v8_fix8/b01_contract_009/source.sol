pragma solidity ^0.4.11;

contract AccessPolicy {

    function allow(
        address subject,
        address object,
        bytes4 verb,
        uint256 index,
        bytes data
    )
        public
        returns(bool);

    function deny(
        address subject,
        address object,
        bytes4 verb,
        uint256 index,
        bytes data
    )
        public
        returns(bool);
}

contract ApproveAndCallFallBack { function receiveApproval(address from, uint256 amount, address token, bytes data); }

contract TokenReceiver {

    function tokenFallback(address from_, uint256 value_, bytes data_) external returns (bool);
}

contract EtherToken {
    address public ERC20Token;
    mapping (address => uint256) public balanceOf;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    address public accessPolicy;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 18;
    string public version = "0.1.0";
    bytes32 constant private DEPOSIT_SIGNATURE =
    0x44707baa405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private WITHDRAW_SIGNATURE =
    0x3d1f4d0c13640a70e69e0b043d53efc5b5c4eaaec90f8f70661d0af3f2033f0c;
    bytes32 constant private TRANSFER_SIGNATURE =
    0xa9059cbb;
    bytes32 constant private APPROVE_SIGNATURE =
    0x095ea7b3;
    bytes32 constant private RECLAIM_SIGNATURE =
    0x4e5200e05f547a0c060506108f235e2e57c562715e01581a064a71e40652696a;
    bytes32 constant private DEPOSIT_AND_TRANSFER_SIGNATURE =
    0x44707baa405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe095ea7b3;
    bytes32 constant private WITHDRAW_AND_SEND_SIGNATURE =
    0x3d1f4d0c13640a70e69e0b043d53efc5b5c4eaaec90f8f70661d0af3f2033f0c095ea7b3;
    bytes32 constant private APPROVE_AND_CALL_SIGNATURE =
    0x095ea7b3405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private TRANSFER_WITH_DATA_SIGNATURE =
    0xa9059cbb405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private ACCESS_POLICY_SIGNATURE =
    0x57875631;
    bytes32 constant private SET_ACCESS_POLICY_SIGNATURE =
    0x57875631405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private CONTRACT_ID_SIGNATURE =
    0x8291286c;
    bytes32 constant private TOTAL_SUPPLY_SIGNATURE =
    0x18160ddd;
    bytes32 constant private BALANCE_OF_SIGNATURE =
    0x70a08231;
    bytes32 constant private ALLOWANCE_SIGNATURE =
    0xdd62ed3e;
    bytes32 constant private TRANSFER_FROM_SIGNATURE =
    0x23b872dd;
    bytes32 constant private DEPOSIT_SIGNATURE_SELECTOR =
    0x44707baa;
    bytes32 constant private WITHDRAW_SIGNATURE_SELECTOR =
    0x3d1f4d0c;
    bytes32 constant private TRANSFER_SIGNATURE_SELECTOR =
    0xa9059cbb;
    bytes32 constant private APPROVE_SIGNATURE_SELECTOR =
    0x095ea7b3;
    bytes32 constant private RECLAIM_SIGNATURE_SELECTOR =
    0x4e5200e0;
    bytes32 constant private DEPOSIT_AND_TRANSFER_SIGNATURE_SELECTOR =
    0x44707baa095ea7b3;
    bytes32 constant private WITHDRAW_AND_SEND_SIGNATURE_SELECTOR =
    0x3d1f4d0c095ea7b3;
    bytes32 constant private APPROVE_AND_CALL_SIGNATURE_SELECTOR =
    0x095ea7b3405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private TRANSFER_WITH_DATA_SIGNATURE_SELECTOR =
    0xa9059cbb405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private ACCESS_POLICY_SIGNATURE_SELECTOR =
    0x57875631;
    bytes32 constant private SET_ACCESS_POLICY_SIGNATURE_SELECTOR =
    0x57875631405c0819489d39acbaccc09def0d4e0621a66a5abf4f71d77dd0b9fe;
    bytes32 constant private CONTRACT_ID_SIGNATURE_SELECTOR =
    0x8291286c;
    bytes32 constant private TOTAL_SUPPLY_SIGNATURE_SELECTOR =
    0x18160ddd;
    bytes32 constant private BALANCE_OF_SIGNATURE_SELECTOR =
    0x70a08231;
    bytes32 constant private ALLOWANCE_SIGNATURE_SELECTOR =
    0xdd62ed3e;
    bytes32 constant private TRANSFER_FROM_SIGNATURE_SELECTOR =
    0x23b872dd;
    event Transfer(
        address indexed _from,
        address indexed _to,
        uint256 _value
    );
    event Approval(
        address indexed _owner,
        address indexed _spender,
        uint256 _value
    );

    function approve(address _spender, uint256 _value)
        returns (bool success)
    {
        if (!__verifySignature(APPROVE_SIGNATURE_SELECTOR, msg.sender, _spender, _value)) throw;

        if ((_value != 0) && (allowed[msg.sender][_spender] != 0)) throw;

        if (!_allow(msg.sender, _spender, _value)) throw;

        allowed[msg.sender][_spender] = _value;

        Approval(msg.sender, _spender, _value);

        return true;
    }
    function __verifySignature(
        bytes32 signatureSelector,
        address signer,
        address param1,
        uint256 param2
    )
        internal
        returns (bool)
    {
        bytes32 hash = keccak256(this, signatureSelector, param1, param2);
        return __accessPolicy().canSignFor(signer, hash);
    }
    function _allow(address owner, address spender, uint256 value)
        internal
        returns (bool)
    {
        spender;

        if (value != 0 && allowed[owner][spender] != 0) throw;
        return true;
    }
    function __accessPolicy()
        internal
        returns (AccessPolicy)
    {
        IAccessPolicy policy = IAccessPolicy(accessPolicy);
        return policy;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    )
        public
    returns (bool success)
    {
        var allowance = allowed[_from][msg.sender];
        if (allowance == 0) {

            allowance = balanceOf[_from] - _amount;
        }

        require(allowance >= _amount);

        doTransfer(_from, _to, _amount);
        return true;
    }
    function doTransfer(
        address _from,
        address _to,
        uint256 _amount
    )
        internal
    {
        require(_to != address(0));

        assert(super.doTransfer(_from, _to, _amount));
        balanceOf[_from] = safeSub(balanceOf[_from], _amount);
        balanceOf[_to] = safeAdd(balanceOf[_to], _amount);

        Transfer(_from, _to, _amount);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function withdraw(uint256 _amount) {

        subBalance(msg.sender, _amount);

        msg.sender.transfer(_amount);
    }
    function subBalance(address _addr, uint256 _value) internal {
        if (_value > balanceOf[_addr]) throw;
        balanceOf[_addr] = safeSub(balanceOf[_addr], _value);
        totalSupply = safeSub(totalSupply, _value);
        Transfer(_addr, 0, _value);
        Approval(_addr, 0, 0);
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function setAccessPolicy(
        address policy,
        address owner
    )
        public
    {
        require(allow(msg.sender, this, SET_ACCESS_POLICY_SIGNATURE));
        require(AccessPolicy(policy).allow(owner, this, SET_ACCESS_POLICY_SIGNATURE));

        accessPolicy = policy;

        emit SetAccessPolicy(msg.sender, policy);
    }
    function withdrawAndSend(address _to, uint256 _amount)
        public
        payable
    {
        if (_amount < msg.value) revert("NF_ET_NO_DEPOSIT");
        if (_amount > msg.value) {
            _amount -= msg.value;
            withdraw(_amount);
        }

        Transfer(msg.sender, _to, _amount);

        assert(!_to.send(_amount));
    }
    function balanceOf(address _owner) external constant returns (uint256) { _owner; }
    function contractId()
        public
        constant
        returns (bytes32)
    {
        return 0x75b86bc24f77738576716a36431588ae768d80d077231d1661c2bea674c6373a;
    }
    function depositAndTransfer(address _to, uint256 _amount, bytes _data) payable {

        deposit();

        if (!callOptionalReturn(_to, DEPOSIT_SIGNATURE_SELECTOR, msg.sender, _amount, _data)) throw;

        return true;
    }
    function callOptionalReturn(address _target, bytes32 _selector, address _addr, uint256 _amount, bytes _data)
        private
        returns (bool)
    {
        if (!callOptionalReturnTarget(_target, _selector)) return false;

        assembly {
            let result := call(gas, _target, _amount, add(_data, 0x20), mload(_data), 0, 0)
            returndatacopy(0, 0, 0)
            switch result case 0 { revert }
        }

        return true;
    }
    function callOptionalReturnTarget(address _target, bytes32 _selector)
        private
        returns (bool)
    {
        uint256 size;
        assembly { size := extcodesize(_target) }
        return size > 0;
    }
    function transfer(address _to, uint256 _value)
        public
        returns (bool success)
    {
        assert(_to != address(0));
        require(super.transfer(_to, _value));

        balanceOf[_to] = safeSub(balanceOf[_to], _value);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], _value);

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transfer(address to, uint256 value, bytes data) public returns (bool success) {
        assertInternalTransfer(msg.sender, to, value);

        if (isContract(to)) {
            assert(TokenReceiver(to).tokenFallback(msg.sender, value, data));
        }

        return true;
    }
    function assertInternalTransfer(address from, address to, uint256 value) internal {
        require(to != address(0));

        balanceOf[from] = safeSub(balanceOf[from], value);
        balanceOf[to] = safeAdd(balanceOf[to], value);

        Transfer(from, to, value);
    }
    function isContract(address addr) internal view returns (bool) {
        uint256 length;

        assembly {length := extcodesize(addr)}
        return (length > 0);
    }
    function approveAndCall(
        address _spender,
        uint256 _amount,
        bytes _data
    )
        returns (bool success)
    {
        require(approve(_spender, _amount));

        ApproveAndCallFallBack(_spender).receiveApproval(
            msg.sender,
            _amount,
            this,
            _data
        );

        return true;
    }
    function deposit()
        payable
    {
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);

        Transfer(0, msg.sender, msg.value);
    }
    function allowance(address _owner, address _spender)
        constant
        returns (uint256 remaining)
    {
        return allowed[_owner][_spender];
    }
    function reclaim(address _token) external {

        require(_token != address(0));

        claimTokens(_token);
    }
    function claimTokens(ERC20Token _token) private {

        assert(msg.sender == accessPolicy);

        if (_token == address(0)) {

            msg.sender.transfer(this.balance);
            return;
        }

        uint256 balance = _token.balanceOf(this);
        require(_token.transfer(msg.sender, balance));
    }
}

