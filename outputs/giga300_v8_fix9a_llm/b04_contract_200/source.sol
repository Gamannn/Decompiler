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

contract EMPROFANAToken {
    using SafeMath for uint256;
    address public Owner;
    string public constant name = "empowr orange";
    string public constant symbol = "EMPRO";
    uint256 public constant decimals = 18;
    bool public IsTradeable = false;
    uint256 public totalSupply = 0;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => bool) private lockedAccounts;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event LogFoundationTransfer(address indexed _to, uint256 _value, uint256 _fee);
    modifier onlyOwner()
    {
        require(msg.sender == Owner);
        _;
    }
    modifier isNotLocked()
    {
        require(!lockedAccounts[msg.sender]);
        _;
    }

    function () payable public
    {
        emit LogFoundationTransfer(msg.sender, msg.value, 0);
    }
    function MintToken(uint256 _value) public onlyOwner
    {
        require(balanceOf[this] + _value >= balanceOf[this]);
        totalSupply += _value;
        balanceOf[this] += _value;
        emit Transfer(address(0), this, _value);
    }
    function FoundationTransfer(address _to, uint256 _fees, uint256 _tokens) public onlyOwner
    {
        require(this.balance >= _fees && balanceOf[this] >= _tokens);

        if (_fees > 0)
        {
            _to.transfer(_fees);
            emit LogFoundationTransfer(_to, _fees, 0);
        }

        if (_tokens > 0)
        {
            require(balanceOf[_to] + _tokens > balanceOf[_to]);

            balanceOf[this] -= _tokens;
            balanceOf[_to] += _tokens;
            emit Transfer(this, _to, _tokens);
        }
    }
    function approve(address spender, uint256 value) public returns (bool success)
    {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public isNotLocked returns (bool)
    {
        require( !lockedAccounts[_from] && !lockedAccounts[_to] );
        require(IsTradeable);
        if (balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && balanceOf[_to] + _value > balanceOf[_to])
        {
            emit Transfer(_from, _to, _value);
            balanceOf[_from] -= _value;
            allowance[_from][msg.sender] -= _value;
            balanceOf[_to] += _value;
            return true;
        }
        else
        {
            return false;
        }
    }
    function LockAccount(address toLock) public onlyOwner
    {
        lockedAccounts[toLock] = true;
    }
    function BuyToken(address _to, uint256 _value, string note) public onlyOwner
    {
        require(balanceOf[this] >= _value && balanceOf[_to] + _value > balanceOf[_to]);

        emit LogFoundationTransfer(_to, _value, 96);

        balanceOf[this] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(this, _to, _value);
    }
    function DestroyToken(uint256 _value) public onlyOwner
    {
        require(balanceOf[this] >= _value);
        totalSupply -= _value;
        balanceOf[this] -= _value;
        emit Transfer(this, address(0), _value);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function TransferOwner(address newOwner) public
    onlyOwner
    {
        Owner = newOwner;
    }
    function SetTradeable(bool tradeable) public
    onlyOwner
    {
        IsTradeable = tradeable;
    }
    function Terminate() public
    onlyOwner
    {
        selfdestruct(Owner);
    }
    function transfer(address _to, uint256 _value) public isNotLocked returns (bool)
    {
    	require(IsTradeable);
    	if (balanceOf[msg.sender] >= _value && balanceOf[_to] + _value > balanceOf[_to])
    	{
    		emit Transfer(msg.sender, _to, _value);
    		balanceOf[msg.sender] -= _value;
    		balanceOf[_to] += _value;
    		return true;
    	}
    	else
    	{
    		return false;
    	}
    }
    function UnlockAccount(address _account) public onlyOwner
    {
    	delete lockedAccounts[_account];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success)
    {
    	allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
    	emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
    	return true;
    }
    function IsOwner(address addr) view public returns (bool)
    {
        return Owner == addr;
    }
}

