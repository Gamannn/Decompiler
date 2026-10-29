pragma solidity ^0.4.11;

contract SafeMath {
  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract EtherToken {
    string public constant name = "Ether Token";
    string public constant symbol = "ETH";
    uint8 public constant decimals = 18;
    string public constant version = "H0.1";
    bytes32 public constant contractId = 0x75b86bc24f77738576716a36431588ae768d80d077231d1661c2bea674c6373a;
    address public accessPolicy;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public totalSupply;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier only(bytes32 role) {
        require(AccessController(accessPolicy).test(msg.sender, role));
        _;
    }
}

contract ContractReceiver {

    struct TKN {
        address sender;
        uint value;
        bytes data;
        bytes4 sig;
    }

    function tokenFallback(address _from, uint _value, bytes _data) public;
}

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 value, address token, bytes data) public;
}

contract StandardToken is ERC20, SafeMath {
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public totalSupply;

    function transfer(address _to, uint256 _value) public returns (bool success) {

        require(_value > 0 && balances[msg.sender] >= _value);

        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);

        balances[_to] = safeAdd(balances[_to], _value);
        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferAllowed(address who) internal view returns (bool) {
        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != address(0));

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        emit Transfer(_from, _to, _value);
    }
    function withdraw(uint256 amount) public {
        withdrawTo(msg.sender, amount);
    }
    function withdrawTo(address to, uint256 amount) only('Withdraw') public {
        require(amount <= balanceOf[msg.sender]);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
        totalSupply = safeSub(totalSupply, amount);
        emit Withdrawal(to, amount);
        emit Transfer(msg.sender, 0, amount);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function Withdrawal(address indexed _to, uint256 _amount) public;
    function setAccessPolicy(address newAccessPolicy, address newAccessController) public only(contractId) {
        require(newAccessPolicy != address(0));
        require(newAccessController != address(0));

        accessPolicy = newAccessPolicy;
        AccessController(newAccessController).addRole(msg.sender, contractId);
    }
    function withdrawAndSend(address _to, uint256 _amount) payable public {
        require(msg.value >= _amount, "NF_ET_NO_DEPOSIT");
        if (_amount < msg.value) {
            depositInternal(msg.value - _amount);
        }
        emit Withdrawal(msg.sender, _amount);
        _to.transfer(_amount);
    }
    function depositInternal(uint256 _amount) internal {
        require(balanceOf[msg.sender] >= _amount);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _amount);
        totalSupply = safeSub(totalSupply, _amount);
        emit Deposit(msg.sender, _amount);
        emit Transfer(msg.sender, 0x0, _amount);
    }
    function depositAndTransfer(address _to, uint _value, bytes _data) payable public {
        deposit();
        transferTo(_to, _value);
        if (_to.call.value(this.balance)(_data)) {}
    }
    function transferTo(address _to, uint _value) internal returns (bool success) {
        require(_to != address(0));

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        emit Transfer(msg.sender, _to, _value);

        if (isContract(_to)) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, new bytes(0));
        }
        return true;
    }
    function isContract(address _addr) constant internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function doTransfer(address _from, address _to, uint256 _value) private {
        require(_to != address(0));

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        emit Transfer(_from, _to, _value);
    }
    function transfer(address _to, uint _value, bytes _data) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        if(isContract(_to)) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }
        return true;
    }
    function validAddress(address addr) private pure returns (bool) {
        require(addr != 0x0);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        require(approve(_spender, _value));

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function deposit() payable public {
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        totalSupply = safeAdd(totalSupply, msg.value);
        emit Transfer(0x0, msg.sender, msg.value);
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function reclaim(address _token) external {
        require(_token != address(0));
        claimTokens(_token, msg.sender);
    }
    function claimTokens(ERC20 _token, address _claimant) only(contractId) public {
        if (_claimant == address(0)) {
            _claimant = msg.sender;
            _token.transfer(_claimant, this.balance);
        } else {
            _token.transfer(_claimant, _token.balanceOf(this));
        }
    }
}

contract ERC20 is StandardToken {

    function () public;

    function transfer(address to, uint256 value) public returns (bool success);

    function transferFrom(address from, address to, uint256 value) public returns (bool success);

    function approve(address spender, uint256 value) public returns (bool success);

    function allowance(address owner, address spender) public constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

}

