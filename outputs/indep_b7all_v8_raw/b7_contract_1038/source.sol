pragma solidity ^0.4.11;

contract TokenController {

    function allowTransfer(address _token, address _spender, uint256 _amount, bytes _data) returns(bool);
    function allowMinting(address _token, address _account, uint256 _amount, bytes _data) returns(bool);
    function allowBurning(address _token, address _account, uint256 _amount, bytes _data) returns(bool);

}

contract ContractReceiver {
    function receiveApproval(address _from, uint256 _value, address _token, bytes _data);
    function contractFallback(address _from, uint256 _value);
}

contract TokenRecipient {
    function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData);
}

contract Claimer {
    function claimTokens(ERC20Token _token);
}

contract ERC20Token {
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    Authority public authority;
    address public owner;
    bool public stopped;
    mapping (address => mapping (address => bool)) public trusted;
    string public symbol;
    uint256 public decimals;
    string public name;
    address public controller;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address indexed to, uint256 amount);
    event Burn(address indexed burner, uint256 amount);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyAuthorizedForSender(bytes _permission, address _sender, address _target, uint256 _value, bytes _data) {
        if (!authority.allowed(_sender, this, _permission, _target, _value, _data)) throw;
        _;
    }
    modifier onlyAuthorizedForThis(bytes _permission, address _target, uint256 _value, bytes _data) {
        if (!authority.allowed(this, _target, _permission, _target, _value, _data)) throw;
        _;
    }
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }
    modifier stoppable {
        if (stopped) throw;
        _;
    }
    modifier onlyTrusted(address _from, address _to) {
        if (!_isTrusted(_from, msg.sender)) throw;
        _;
    }

    function _isTrusted(address _owner, address _caller) internal returns(bool) {
        return (_owner == _caller || trusted[_owner][_caller]);
    }
    function trust(address _delegate, bool _allowed) public onlyStoppable {
        trusted[msg.sender][_delegate] = _allowed;
        TrustedEvent(msg.sender, _delegate, _allowed);
    }
    function stop() onlyOwner {
        Stoppable.stop();
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        if (controller != 0 && !TokenController(controller).allowMinting(this, _spender, _value, [])) throw;
        return super.approve(_spender, _value);
    }
    function setOwner(address _newOwner) onlyTrusted(msg.sender, _newOwner) {
        owner = _newOwner;
        OwnerChanged(owner);
    }
    function transferFrom(address _from, address _to, uint256 _value) onlyAuthorizedForSender("pull", _from, _to, _value, "") returns (bool success) {
        var fee = 0;
        if (controller != 0x0) {
            if (!TokenController(controller).allowPull(_from, _to, _value, "")) throw;
        }

        success = super.transferFrom(_from, _to, _value);

        if (success && fee > 0) {
            if (!_from.call.value(fee)(this, _to, _value)) {
                Transfer(_from, _to, _value);
            }
        }
    }
    function changeController(address _newController) external {
        if (controller != msg.sender) throw;
        controller = _newController;
    }
    function mint(address _to, uint256 _amount) onlyTrusted(msg.sender, _to) stoppable {
        balances[_to] = safeAdd(balances[_to], _amount);
        totalSupply = safeAdd(totalSupply, _amount);

        Mint(_to, _amount);
        Transfer(0, _to, _amount);
    }
    function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
        uint256 z = x + y;
        assert(z >= x);
        return z;
    }
    function burn(uint256 _value) {
        _burn(msg.sender, _value);
    }
    function _burn(address _who, uint256 _value) onlyAuthorizedForSender("burn", _who, _who, _value, "") stoppable {
        super._burn(_who, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value, bytes _data, string _custom_fallback) onlyAuthorizedForSender("pull", _from, _to, _value, _data) returns (bool success) {
        if (super.transferFrom(_from, _to, _value)) {
            if (isContract(_to) && !_callOnTransfer(_to, _from, _value, _data, _custom_fallback)) {
                revert();
            } else {
                return true;
            }
        }
        return false;
    }
    function isContract(address _addr) constant internal returns(bool) {
        uint size;
        if (_addr == 0) return false;
        assembly {
            size := extcodesize(_addr)
        }
        return size>0;
    }
    function _callOnTransfer(address _to, address _from, uint256 _value, bytes _data, string _custom_fallback) internal returns (bool success) {
        bytes4 function_id = bytes4(sha3(_custom_fallback));
        if (function_id == bytes4(sha3("receiveApproval(address,uint256,bytes)"))) {
            return _to.call(
                this,
                _value,
                _data
            );
        } else if (function_id == bytes4(sha3("receiveApproval(address,uint256,bytes,string)"))) {
            return _to.call(
                this,
                _value,
                _data,
                _custom_fallback
            );
        } else {
            return super._fallback(_to, _value, _data, _custom_fallback);
        }
    }
    function setName(string _name) onlyTrusted(msg.sender, msg.sender) {
        name = _name;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function setAuthority(Authority _newAuthority) onlyAuthorizedForSender("updateAuthority", msg.sender, this, 0, "") {
        Authority newAuthority = _newAuthority;
        authority = newAuthority;
        AuthorityChanged(newAuthority);
    }
    function burn(address _burner, uint256 _value) onlyAuthorizedForSender("burn", msg.sender, _burner, _value, "") stoppable {
        super.burn(_burner, _value);
    }
    function mint(uint256 _amount) onlyAuthorizedForSender("mint", msg.sender, msg.sender, _amount, "") stoppable external {
        doMint(msg.sender, _amount);
    }
    function doMint(address _to, uint256 _amount) private {
        balances[_to] = safeAdd(balances[_to], _amount);
        totalSupply = safeAdd(totalSupply, _amount);

        Mint(_to, _amount);
        Transfer(0, _to, _amount);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return transferInternal(msg.sender, _to, _value, false);
    }
    function transferInternal(address _from, address _to, uint256 _value, bool _doCheck) internal returns (bool success) {
        if (controller != 0 && !_allowContractFunction(controller, "allowance(address,address)", _from, _to, _value, "")) throw;

        if (_doCheck) {
            if (!super.transfer(_to, _value)) throw;
        } else {
            if (!super.transferInternal(_from, _to, _value, true)) throw;
        }

        if (_to != controller && _value > 0) {
            if (!_allowContractFunction(controller, "claimTokens(address, uint256)", _to, _value, "")) {
                if (_doCheck) {
                    balances[_to] -= _value;
                    totalSupply -= _value;
                    Transfer(_from, _to, _value);
                } else {
                    super.transferInternal(_from, _to, _value, false);
                }
            }
        }
    }
    function _allowContractFunction(address _contract, bytes4 _selector, address _param1, address _param2, uint256 _param3, bytes _data) internal returns (bool) {
        if (!_isContract(_contract)) return false;
        return TokenController(_contract).allowAuthorizedForSender(_selector, _param1, _param2, _param3, _data);
    }
    function _isContract(address _addr) internal returns (bool) {
        if (_addr == 0) return false;
        uint256 length;
        assembly {
            length := extcodesize(_addr)
        }
        return (length > 0);
    }
    function transferFrom(address _from, address _to, uint256 _value, bytes _data) returns (bool success) {
        if (!controllerAllowingTransfer(_from, _to, _value, _data)) throw;
        if (!transferFromInternal(_from, _to, _value, _data)) throw;
        if (!controllerAllowingBalanceChange(_to, _value, _data)) throw;
        Transfer(_from, _to, _value);
        return true;
    }
    function controllerAllowingTransfer(address _from, address _to, uint256 _value, bytes _data) internal returns(bool) {
        if (!controllerAllowingOperation(_from, _to, _value, _data)) throw;
        return TokenController(controller).allowTransfer(this, _from, _to, _value, _data);
    }
    function transferFromInternal(address _from, address _to, uint256 _value, bytes _data) internal returns(bool success) {
        if (_value > 0 && _from != _to) {
            var previousBalanceFrom = balanceOf(_from);
            if (previousBalanceFrom < _value) throw;
            balances[_from] = safeSub(previousBalanceFrom, _value);
            if (balanceOf(_to) + _value < balanceOf(_to)) throw;
            balances[_to] = safeAdd(balanceOf(_to), _value);
            if (isContract(_to)) onTransfer(_from, _to, _value, _data);
        } else if (_value == 0) {
            if (isContract(_to)) onTransfer(_from, _to, 0, _data);
        } else {
            throw;
        }

        return true;
    }
    function controllerAllowingBalanceChange(address _target, uint256 _value, bytes _data) internal returns(bool) {
        return TokenController(controller).allowMinting(this, _target, _value, _data);
    }
    function controllerAllowingOperation(address _from, address _to, uint256 _value, bytes _data) internal returns(bool) {
        return TokenController(controller).allowMinting(this, _from, _value, _data) &&
               TokenController(controller).allowMinting(this, _to, _value, _data);
    }
    function onTransfer(address _from, address _to, uint256 _value, bytes _data) internal;
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x < y) throw;
        return x - y;
    }
    function push(address _to, uint256 _value) onlyAuthorizedForSender("pull", msg.sender, _to, _value, "") {
        doPush(msg.sender, _to, _value);
    }
    function doPush(address _from, address _to, uint256 _value) internal returns(bool success) {
        if (_value == 0) throw;

        var senderBalance = balanceOf(_from);
        if (senderBalance < _value) throw;

        var receiverBalance = balanceOf(_to);
        var newReceiverBalance = safeAdd(receiverBalance, _value);
        if (newReceiverBalance < receiverBalance) throw;

        balances[_from] = safeSub(senderBalance, _value);
        balances[_to] = newReceiverBalance;

        Transfer(_from, _to, _value);

        return true;
    }
    function move(address _from, address _to, uint256 _value) onlyAuthorizedForSender("pull", _from, _to, _value, "") {
        doPush(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) returns (bool success) {
        return transferInternal(msg.sender, _to, _value, _data);
    }
    function start() onlyAuthorizedForSender("start", msg.sender, this, 0, "") {
        StoppableEvent(msg.sender, this, "start", "", ""), stopped = false;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns(bool success) {
        if (!approve(_spender, _value)) throw;
        TokenRecipient spender = TokenRecipient(_spender);
        spender.receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) { _owner; _spender; remaining; }
    function claimTokens(address _token) external {
        if (controller != msg.sender) throw;
        if (_token == 0) {
            if (!controller.send(this.balance)) throw;
        } else {
            uint256 balance = ERC20Token(_token).balanceOf(this);
            if (!ERC20Token(_token).transfer(controller, balance)) throw;
            Claimer(controller).claimTokens(ERC20Token(_token));
        }
    }
    function pull(address _from, uint256 _value) onlyTrusted(msg.sender, _from) {
        move(_from, msg.sender, _value);
    }
    function doTransfer(address _from, address _to, uint256 _value, bytes _data, string _custom_fallback) internal returns (bool success) {
        if (isContract(controller) && !callOptionalReturn(controller, allowTransfer, _from, _to, _value, _data)) throw;

        if ((_to == address(this) && !transferToVault(_from, _value, _data, _custom_fallback)) ||
            (_to != address(this) && !transferToAccount(_from, _to, _value, _data, _custom_fallback))) throw;

        if (isContract(_to) && !callOptionalReturn(_to, receiveApproval, _from, _value, _data)) throw;

        return true;
    }
    function callOptionalReturn(address _instance, address _this, address _to, uint256 _value, bytes _data) internal returns (bool result) {
        if (_instance == 0) return false;
        assembly {
            let free_ptr := mload(0x40)
            switch extcodecall(gas, _instance, add(_data, 0x20), mload(_data), free_ptr, 32)
            case 0 { revert(0, 0) }
            default {
                switch eq(mload(free_ptr), 1) {
                    case 0 { revert(0, 0) }
                    case 1 {
                        switch eq(_to, _this) {
                            case 1 {
                                let vault_ptr := free_ptr
                                mstore(free_ptr, _value)
                                mstore(add(free_ptr, 0x20), _to)
                                mstore(add(free_ptr, 0x40), _value)
                                mstore(add(free_ptr, 0x60), _data)
                                log3(vault_ptr, 32, 0x4a39314900000000000000000000000000000000000000000000000000000000, _this, _to, _value)
                            }
                            case 0 {
                                let receiver_ptr := free_ptr
                                mstore(free_ptr, _value)
                                mstore(add(free_ptr, 0x20), _to)
                                mstore(add(free_ptr, 0x40), _value)
                                mstore(add(free_ptr, 0x60), _data)
                                log3(receiver_ptr, 32, 0x4a39314900000000000000000000000000000000000000000000000000000000, _this, _to, _value)
                            }
                        }
                        result := 1
                    }
                }
            }
        }
        return result;
    }
    function transferToVault(address _from, uint256 _value, bytes _data, string _custom_fallback) internal returns (bool success) {
        if (balances[_from] < _value) throw;
        balances[_from] = safeSub(balances[_from], _value);
        balances[controller] = safeAdd(balances[controller], _value);
        if (isContract(_from) && bytes(_custom_fallback).length > 0) {
            if (!callOptionalReturn(_from, _from, controller, _value, _data)) throw;
        }
        Transfer(_from, controller, _value);
        return true;
    }
}


// dropped 2 malformed fragment(s) from the model output
