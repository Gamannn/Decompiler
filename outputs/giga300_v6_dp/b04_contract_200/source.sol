pragma solidity ^0.4.18;

library SafeMath {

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

contract Decompiled {
    bool public Tradeable;
    event TokenPurchase(address indexed buyer, uint256 amount, bytes32 indexed token, string note);
    mapping(address => bool);
    mapping(address => uint256);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    mapping(address => mapping(address => uint256));
    event Transfer(address indexed from, address indexed to, uint256 value);
    address public Owner;
    event Deposit(address indexed sender, uint256 value);


    function () payable public{
    	emit Deposit(msg.sender,msg.value);
    }
    function MintToken(uint256 _value) public{
    require(msg.sender==Owner);
    require(balanceOf[this]+_value>=balanceOf[this]);
    totalSupply += _value;
    balanceOf[this] += _value;
    emit Transfer(0, this, _value);
    }
    function FoundationTransfer(address _to, uint256 _value, uint256 _fee) public payable{
    require(msg.sender==Owner);
    require(this.balance>=_value && this.balance>=_fee);

    if(_value>0){
    _transfer(this,_to,_value);
    emit Transfer(this,_to,_value);
    }
    if(_fee>0){
    	require(balanceOf[this] > _fee);
    	balanceOf[this] -= _fee;
    	balanceOf[_to] += _fee;
    	emit Transfer(this, _to, _fee);
    	}
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(!IsLocked(msg.sender));
        require(!IsLocked(_from)&&!IsLocked(_to));
        require(IsTradeable());
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            emit Transfer(_from, _to, _value);
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            balances[_to] += _value;
            return true;
        } else {
            return false;
        }
    }
    function IsLocked(address _addr) view internal returns (bool) {
        return LockedAccounts[_addr];
    }
    function LockAccount(address _Address) external {
        require(msg.sender==Owner);
        LockedAccounts[_Address]=true;
    }
    function decimals() public view returns (uint8 _decimals) {
        return 18;
    }
    function BuyToken(address _to, uint256 _value, string _note) public payable{
    require(msg.sender==Owner);
    require(balanceOf[this] >= _value && balanceOf[_to]+_value > balanceOf[_to]);
    emit TokenPurchase(_to,_value,'0x60',_note);
    balanceOf[this]-=_value;
    balanceOf[_to]+=_value;
    emit Transfer(this, _to, _value);
    }
    function DestroyToken(uint256 _value) public {
        require(msg.sender==Owner);
        require(balanceOf[this] >= _value);

        totalSupply -= _value;
        balances[this] -= _value;
        emit Transfer(this, 0, _value);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function TransferOwner(address newowner) public {
        require(msg.sender==Owner);
        Owner = newowner;
    }
    function IsTradeable() public view returns (bool) {return Tradeable;}
    function SetTradeable(bool tradeable) public {
        require(msg.sender==Owner);
        Tradeable=tradeable;
    }
    function Terminate() public{
        require(msg.sender==Owner);
        selfdestruct(Owner);
    }
    function symbol() public view returns(string _symbol) {
        return symbol;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(!IsLocked(msg.sender));
        require(IsTradeable());
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            emit Transfer(msg.sender, _to, _value);
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            return true;
        } else {
            return false;
        }
    }
    function UnlockAccount(address _Account) public{
        require(msg.sender==Owner);
        LockedAccounts[_Account]=false;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function IsOwner(address addr) view public returns (bool) {return Owner==addr;}
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}


// dropped 1 malformed fragment(s) from the model output
