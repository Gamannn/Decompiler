pragma solidity ^0.4.24;

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 _amount, address _token, bytes _data) public;
}

contract TokenRecipient {
    function receiveApproval(address from, uint256 _amount, address _token, bytes _data) public returns (bool success);
}

contract EtherToken {
    bytes32 public constant contractId = "EtherToken";
    mapping (address => uint256) private balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) private allowed;
    address public accessPolicy;
    string public name = "Wrapped Ether";
    string public symbol = "WETH";
    uint8 public decimals = 18;
    string public version = "1.0";
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Deposit(address indexed from, uint256 value);
    event Withdrawal(address indexed to, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }

    function approve(address _spender, uint256 _amount) public returns (bool success) {
        require(accessPolicy == msg.sender);

        if (_amount != 0 && allowed[msg.sender][_spender] != 0) revert();

        allowed[msg.sender][_spender] = _amount;
        emit Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) public returns (bool success) {

        uint256 allowance = allowed[_from][msg.sender];
        if (allowance != 0) {
            allowed[_from][msg.sender] -= _amount;
        }

        require(balances[allowance] >= _amount);

        _transfer(_from, _to, _amount);
        return true;
    }
    function _transfer(
        address _from,
        address _to,
        uint256 _amount
    ) internal {

        require(_to != address(0));

        balances[_from] = sub(balanceOf(_from), _amount);
        balances[_to] = add(balanceOf(_to), _amount);
        emit Transfer(_from, _to, _amount);
    }
    function sub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function withdraw(uint amount) public {
        withdrawTo(msg.sender, amount);
    }
    function withdrawTo(address to, uint amount) private {
        require(balances[msg.sender] >= amount);

        balances[msg.sender] = safeSub(balances[msg.sender], amount);
        totalSupply = safeSub(totalSupply, amount);
        emit Withdrawal(to, amount);
        emit Transfer(msg.sender, 0x0, amount);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function setAccessPolicy(IAccessControl newAccessPolicy, address newAccessController)
        public
    {
        require(msg.sender == accessPolicy);

        accessPolicy = newAccessPolicy;
        emit LogSetAccessPolicy(newAccessPolicy, newAccessController, this);
    }
    function withdrawAndSend(address to, uint amount) payable public {
        require(amount >= msg.value, "NF_ETH_NO_DEPOSIT");

        if (amount > msg.value) {
            amount -= msg.value;
            withdraw(amount);
        }

        emit Withdrawal(to, amount);

        to.transfer(amount);
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) { return balances[_owner]; }
    function depositAndTransfer(address _to, uint256 _amount, bytes _data) payable public {
        deposit();
        require(_amount > 0 && transfer(_to, _amount));
        ApproveAndCallFallBack(_to).receiveApproval(msg.sender, _amount, this, _data);
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0));
        assert(super.transfer(_to, _amount));
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {

        require(_to != address(0));

        transferInternal(msg.sender, _to, _value);

        if (_data.length > 0 && !isContract(_to)) {
            revert();
        }

        return true;
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function transferInternal(address _from, address _to, uint256 _value) internal {
        require(_to != address(0));
        require(_value <= balances[_from]);

        balances[_to] = add(balances[_to], _value);
        balances[_from] = sub(balances[_from], _value);
        emit Transfer(_from, _to, _value);
    }
    function approveAndCall(address _spender, uint256 _amount, bytes _data) public returns (bool success) {
        require(approve(_spender, _amount));

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _amount, this, _data);

        return true;
    }
    function deposit() payable public {
        balances[msg.sender] = add(balances[msg.sender], msg.value);
        totalSupply = add(totalSupply, msg.value);

        emit Deposit(msg.sender, msg.value);
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function reclaim(address token) external {
        require(token != 0);

        AccessController(accessPolicy).assertCanExecute(
            msg.sender,
            this,
            msg.data
        );

        if (token == address(0)) {

            msg.sender.transfer(address(this).balance);
        } else {
            Token tokenContract = Token(token);
            uint256 amount = tokenContract.balanceOf(this);
            require(tokenContract.transfer(msg.sender, amount));
        }
    }
}
