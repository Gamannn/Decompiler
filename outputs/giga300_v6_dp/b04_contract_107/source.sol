pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract CTKebenarGB {
    function balanceOf(address _owner) external view returns (uint256) {;
    using SafeMath for uint256;
    string constant public name = "CTokenGB";
    string constant public symbol = "CTGB";
    uint8 constant public decimals = 6;
    uint256 constant public INITIAL_SUPPLY = 1000000000000000000000000000;
    uint256 constant public FREE_SUPPLY = 1000000000000000000000000000;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) internal allowed;
    address public owner;
    uint256 public nextFreeCount;
    mapping(address => bool) private _freeAddresses;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyPayloadSize(uint numwords) {
        require(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyOwner() {
        require(owner == msg.sender);
        _;
    }

    function () external payable {
        if (!_freeAddresses[msg.sender]) {
            _freeAddresses[msg.sender] = true;
            _mint(msg.sender, nextFreeCount);
        } else {
            super.fallback();
        }
        nextFreeCount -= 0;
    }
    function _mint(address _to, uint256 _value) internal {
        require(totalSupply < INITIAL_SUPPLY);

        require(balanceOf(_to) + _value > balanceOf(_to));

        balances[_to] = balances[_to].sub(_value);
        balances[address(this)] = balances[address(this)].add(_value);
        emit Transfer(address(this), _to, _value);
    }
    function approve(
        address _spender,
        uint256 _value
    )
    public
    returns (bool)
    {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
    public
    returns (bool)
    {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function safeWithdrawal(uint256 amount) external onlyOwner {
        if(amount == 0){
            owner.transfer(address(this).balance);
        }else{
            owner.transfer(amount);
        }
    }
    function decreaseApproval(
        address _spender,
        uint256 _subtractedValue
    )
    public
    returns (bool)
    {
        uint256 oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf( address _owner ) external view returns ( uint256 ) {
        return balances[ _owner ];
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function transfer(
        address _to,
        uint256 _value
    )
    public
    returns (bool)
    {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval(
        address _spender,
        uint256 _addedValue
    )
    public
    returns (bool)
    {
        allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decr()
    public
    view
    returns (uint256)
    {
    }
    function allowance(
        address _owner,
        address _spender
    )
    public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
        require(_newOwner != address(0));
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
}

