pragma solidity ^0.4.24;

interface TokenReceiver {
    function tokenFallback(address from, uint value, bytes data) external;
}

contract EtherToken {
    mapping (address => uint) public balanceOf;
    uint public totalSupply;
    mapping (address => mapping (address => uint)) public allowance;
    address public accessPolicy;
    string public name = "Wrapped Ether";
    string public symbol = "WETH";
    uint8 public decimals = 18;
    string public version = "0.1";
    bytes constant private RECLAIM_SIGNATURE = hex"4e2315ab17cf09dec6a03642cc9bbcda386666233ec8528ba98f97c27838d0aa";
    bytes4 constant private DEPOSIT_WITH_DATA_SELECTOR = hex"a9059cbb";
    bytes4 constant private WITHDRAW_WITH_DATA_SELECTOR = hex"2e1a7d4d";
    bytes4 constant private TRANSFER_WITH_DATA_SELECTOR = hex"be45fd62";
    bytes4 constant private APPROVE_AND_CALL_SELECTOR = hex"c8fa2712";
    bytes4 constant private DEPOSIT_AND_TRANSFER_SELECTOR = hex"926c196a";
    bytes4 constant private WITHDRAW_AND_SEND_SELECTOR = hex"x64663ea6";
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    event LogDeposit(address indexed dest, uint amount);
    event LogWithdrawal(address indexed src, uint amount);
    modifier only(bytes32 role) {
        require(AccessPolicy(accessPolicy).allowed(msg.sender, role));
        _;
    }

    function approve(address spender, uint value) public returns (bool success) {
        assert(super.approve(spender, value));

        if ((value != 0) && (allowance[msg.sender][spender] != 0)) revert();
        return true;
    }
    function transferFrom(address from, address to, uint value) public returns (bool ok) {
        var allowanceValue = allowance[from][msg.sender];
        if (!super.transferFrom(from, to, value)) revert();

        if (allowanceValue < value) revert();
        allowance[from][msg.sender] -= value;
        return true;
    }
    function withdraw(uint amount) public {
        withdrawInternal(amount);

        msg.sender.transfer(amount);
    }
    function withdrawInternal(uint amount) internal {
        require(balanceOf[msg.sender] >= amount);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
        totalSupply = safeSub(totalSupply, amount);

        emit LogWithdrawal(msg.sender, amount);
        emit Transfer(msg.sender, 0x0, amount);
    }
    function safeSub(uint x, uint y) pure internal returns (uint) {
        assert(x >= y);
        return x - y;
    }
    function setAccessPolicy(address newAccessPolicy, address newAccessControl) public only("access_policy_admin") {
        require(AccessPolicy(newAccessPolicy).allowed(newAccessControl, "access_control"));
        accessPolicy = newAccessPolicy;
        emit LogSetAccessPolicy(newAccessPolicy, msg.sender);
    }
    function LogSetAccessPolicy(address newAccessPolicy, address oldAccessPolicy) public;
    function withdrawAndSend(address _to, uint _amount) payable public {
        require(_amount >= msg.value, "NF_ET_NO_DEPOSIT");

        if (_amount > msg.value) {
            _subBalance(msg.sender, _amount - msg.value);
        }

        emit LogWithdrawal(msg.sender, _amount);

        assert(_to.send(_amount));
    }
    function _subBalance(address who, uint value) internal {
        require(value <= balanceOf[who]);

        balanceOf[who] = sub(balanceOf[who], value);
        totalSupply = sub(totalSupply, value);

        emit Transfer(who, address(0), value);
    }
    function sub(uint x, uint y) internal pure returns (uint z) {
        assert((z = x - y) <= x);
    }
    function contractId() external view returns (bytes32) {
        return bytes32(keccak256("1"));
    }
    function depositAndTransfer(
        address target,
        uint amount,
        bytes data
    ) payable public {
        deposit();
        bool success = doTransferOut(target, amount, data);
        require(success);
    }
    function doTransferOut(
        address dst,
        uint amount,
        bytes data
    ) internal returns (bool) {

        if (isContract(dst)) {
            return doERC223TransferOutWithEmit(dst, amount, data);
        } else {
            return super.transfer(dst, amount);
        }
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function doERC223TransferOutWithEmit(
        address dst,
        uint amount,
        bytes data
    ) internal returns (bool)
    {

        ERC223ReceivingProxyForEther receiver = new ERC223ReceivingProxyForEther();

        emit Transfer(msg.sender, receiver, amount);

        require(receiver.call.value(amount)(DEPOSIT_WITH_DATA_SELECTOR, msg.sender, amount));

        TokenReceiver(dst).tokenFallback(msg.sender, amount, data);

        receiver.close();

        return true;
    }
    function transfer(address _to, uint _amount) public returns (bool success) {
        return transfer(_to, _amount, "");
    }
    function transfer(
        address _to,
        uint _amount,
        bytes _data
    )
        public
        returns (bool success)
    {
        if (_to == address(0)) revert();
        if (!transferInternal(msg.sender, _to, _amount)) revert();

        if (_isContract(_to)) {

            TokenReceiver receiver = TokenReceiver(_to);

            receiver.tokenFallback.value(0)(msg.sender, _amount, _data);
        }

        return true;
    }
    function transferInternal(address _from, address _to, uint _value) internal returns (bool success) {
        assert(_value <= balanceOf[_from]);
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function _isContract(address addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function approveAndCall(address spender, uint value, bytes data) public returns (bool) {
        require(approve(spender, value));

        bool result = false;
        if (isContract(spender)) {
            result = callOptionalReturnBool(
                spender,
                abi.encodeWithSelector(APPROVE_AND_CALL_SELECTOR, msg.sender, value, data)
            );
        }

        require(result);

        return true;
    }
    function callOptionalReturnBool(address callee, bytes memory data) internal returns (bool) {
        (bool success, bytes memory returnValue) = callee.call(data);
        return checkSuccess(success, returnValue);
    }
    function checkSuccess(bool success, bytes memory returnValue) internal pure returns (bool) {

        if (success == false) {
            return false;
        } else if (returnValue.length == 0) {
            return true;
        } else if (returnValue.length == 32) {
            return (abi.decode(returnValue, (bool)));
        }
        return false;
    }
    function deposit() payable public {
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);

        emit LogDeposit(msg.sender, msg.value);
    }
    function reclaim(address token) external {
        require(token != address(0));

        Reclaimable.reclaim(token);
    }
}

