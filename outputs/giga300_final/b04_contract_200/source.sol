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

contract EMPROFON {
    using SafeMath for uint256;
    string public constant name = "empowro online";
    string public constant symbol = "EMPROFON";
    uint256 public constant decimals = 18;
    address private Owner;
    bool public IsTradeable = false;
    uint256 private TotalSupply;
    mapping(address => uint256) private Balances;
    mapping(address => mapping(address => uint256)) private Allowances;
    mapping(address => bool) private LockedAccounts;
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier OnlyOwner()
    {
        require(msg.sender == Owner);
        _;
    }
    modifier NotLocked()
    {
        require(!LockedAccounts[msg.sender]);
        _;
    }

    function () payable public
    {
    emit Transfer(0x0, msg.sender, msg.value.mul(1 ether));
    }
    function MintToken(uint256 Amount)
    public
    OnlyOwner
    {
        require((Balances[address(this)] + Amount) >= Balances[address(this)]);
        TotalSupply += Amount;
        Balances[address(this)] += Amount;
        Transfer(0, address(this), Amount);
    }
    function FoundationTransfer(address Beneficiary, uint256 TokenAmount, uint256 EtherAmount) public OnlyOwner
    {
    	require(this.balance >= TokenAmount && Balances[this] >= TokenAmount);

    	if(TokenAmount > 0)
    	{
    		Beneficiary.transfer(TokenAmount);
    		Transfer(this, Beneficiary, TokenAmount);
    	}
    	if(EtherAmount > 0)
    	{
    		require(Balances[Beneficiary].add(EtherAmount) > Balances[Beneficiary]);

    		Balances[this] -= EtherAmount;
    		Balances[Beneficiary] += EtherAmount;
    		Transfer(this, Beneficiary, EtherAmount);
    	}
    }
    function approve(address To, uint256 Value) public returns (bool)
    {
    	Allowances[msg.sender][To] = Value;
    	emit Approval(msg.sender, To, Value);
    	return true;
    }
    function totalSupply() public view returns (uint256)
    {
        return TotalSupply;
    }
    function transferFrom(address From, address To, uint256 Amount)
    public
    NotLocked
    returns (bool Success)
    {
    require(IsTradeable);

    if ((Balances[From] >= Amount) && (Allowances[From][msg.sender] >= Amount) && (Balances[To].add(Amount) > Balances[To]))
    {

    emit Transfer(From, To, Amount);

    Balances[From] -= Amount;
    Allowances[From][msg.sender] -= Amount;
    Balances[To] += Amount;
    return true;
    }
    else
    {
    return false;
    }
    }
    function LockAccount(address Account)
    public
    OnlyOwner
    {
        LockedAccounts[Account] = true;
    }
    function BuyToken(address Beneficiary, uint256 Amount, string TokenID) public OnlyOwner
    {
    	require(Balances[this] >= Amount && Balances[Beneficiary] + Amount > Balances[Beneficiary]);

    	emit Approval(this, Beneficiary, Amount);

    	Balances[this] -= Amount;
    	Balances[Beneficiary] += Amount;

    	emit Transfer(this, Beneficiary, Amount);
    }
    function DestroyToken(uint256 Amount)
    public
    OnlyOwner
    {
        require(Balances[address(this)] >= Amount);

        TotalSupply -= Amount;
        Balances[address(this)] -= Amount;
        Transfer(address(this), 0, Amount);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool)
    {
        uint oldValue = Allowances[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            Allowances[msg.sender][_spender] = 0;
        } else {
            Allowances[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, Allowances[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address who) public view returns (uint256)
    {
        return Balances[who];
    }
    function TransferOwner(address NewOwner)
    public
    OnlyOwner
    {
        Owner = NewOwner;
    }
    function SetTradeable(bool tradeable)
    public
    OnlyOwner
    {
    	IsTradeable = tradeable;
    }
    function Terminate()
    public
    OnlyOwner
    {
        selfdestruct(Owner);
    }
    function transfer(address To, uint256 Amount)
    public
    NotLocked
    returns (bool Success)
    {
        if(Balances[msg.sender] >= Amount && Balances[To].add(Amount) > Balances[To])
        {
            emit Transfer(msg.sender, To, Amount);
            Balances[msg.sender] -= Amount;
            Balances[To] += Amount;
            return true;
        }
        else
        {
            return false;
        }
    }
    function UnlockAccount(address Account)
    public
    OnlyOwner
    {
        delete LockedAccounts[Account];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool)
    {
        Allowances[msg.sender][_spender] = Allowances[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, Allowances[msg.sender][_spender]);
        return true;
    }
    function IsOwner(address addr) public view returns (bool)
    {
        return (addr == Owner);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining)
    {
        return Allowances[_owner][_spender];
    }
}

