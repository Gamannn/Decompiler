pragma solidity ^0.4.24;

interface TokenReceiver {
    function tokenFallback(address from, uint value, bytes data) external;
}

interface ContractReceiver {

    function tokenFallback(address _from, uint _value, bytes _data) external;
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

    function approve(address spender, uint amount) public returns (bool success) {
        assert(_canDo(msg.sender, spender, amount));
        if (!amount || allowance[msg.sender][spender] == 0) {
            assert(!_isSettingZeroForAuthorizedSpender(msg.sender, spender, amount));
        } else {
            assert(!_isRevokingNonzeroAllowanceForUnauthorizedUser(msg.sender, spender, amount));
        }

        allowance[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;

        function _canDo(address owner, address spender, uint value) internal pure returns (bool) {
            return true;
        }

        function _isSettingZeroForAuthorizedSpender(address owner, address spender, uint value) internal pure returns (bool) {
            return false;
        }

        function _isRevokingNonzeroAllowanceForUnauthorizedUser(address owner, address spender, uint value) internal pure returns (bool) {
            return false;
        }
    }
    function transferFrom(address src, address dest, uint amount) public returns (bool) {

        var allowanceSrcDest = allowance[src][msg.sender];
        if (allowanceSrcDest != 0) {
            allowance[src][msg.sender] = sub(allowanceSrcDest, amount);
        } else {
            allowance[src][msg.sender] = 0;
        }

        assert(balanceOf[src] >= amount);

        _transfer(src, dest, amount);

        return true;
    }
    function sub(uint x, uint y) pure internal returns (uint) {
        assert(x >= y);
        return x - y;
    }
    function _transfer(address _src, address _dest, uint _amount) internal {
        require(_dest != address(0));

        assert(balanceOf[_src] >= _amount);
        assert(balanceOf[_dest] + _amount >= balanceOf[_dest]);

        balanceOf[_src] = safeSub(balanceOf[_src], _amount);
        balanceOf[_dest] = safeAdd(balanceOf[_dest], _amount);

        emit Transfer(_src, _dest, _amount);
    }
    function safeSub(uint a, uint b) pure internal returns (uint) {
        cassert(a >= b);
        return a - b;
    }
    function safeAdd(uint a, uint b) pure internal returns (uint) {
        cassert(a + b >= a);
        return a + b;
    }
    function cassert(bool assertion) pure internal {
        assert(assertion);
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
    function setAccessPolicy(address newAccessPolicy, address newAccessControl) public only("access_policy_admin") {
        require(AccessPolicy(newAccessPolicy).allowed(newAccessControl, "access_control"));
        accessPolicy = newAccessPolicy;
        emit LogSetAccessPolicy(newAccessPolicy, msg.sender);
    }
    function LogSetAccessPolicy(address newAccessPolicy, address oldAccessPolicy) public;
    function withdrawAndSend(address sendTo, uint amount) payable public {

        require(amount >= msg.value, "NF_ET_NO_DEPOSIT");

        if (amount > msg.value) {
            amount -= msg.value;
            withdraw(amount);
        }

        emit LogWithdrawal(msg.sender, amount);

        assert(sendTo.send(amount));
    }
    function contractId() external view returns (bytes32) {
        return keccak256("EtherToken");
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
    function transfer(address _dest, uint _amount) public returns (bool success) {
        _transfer(msg.sender, _dest, _amount);
        return true;
    }
    function checkRequest(address _src, uint _amount) internal view returns (bool) {
        return true;
    }
    function transfer(address _to, uint _value, bytes _data) public returns (bool success) {
        bytes4 code = peek4(_to);

        if (code != 0) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        return transferInternal(msg.sender, _to, _value);
    }
    function peek4(address _addr) internal view returns (bytes4 result) {
        assembly {
            let size := extcodesize(_addr)
            if gt(size, 0) {
                returndatacopy(result, 0, 4)
            }
        }
    }
    function transferInternal(address _from, address _to, uint _value) internal returns (bool success) {
        require(_to != address(0));

        assert(balanceOf[_from] >= _value);
        assert(balanceOf[_to] + _value >= balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;

        emit Transfer(_from, _to, _value);

        return true;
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

