pragma solidity ^0.4.18;

contract Ownable {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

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

contract AccessController is Owned {
    IAccessPolicy public policy;
    event PolicyUpdated(IAccessPolicy oldPolicy, IAccessPolicy newPolicy);
    modifier onlyIfPolicyAllows(bytes32 role) {
        require(policy.allowed(msg.sender, role), "Access denied");
        _;
    }
    function updatePolicy(IAccessPolicy newPolicy) external onlyOwner {
        IAccessPolicy oldPolicy = policy;
        policy = newPolicy;
        emit PolicyUpdated(oldPolicy, newPolicy);
    }
}

contract IAccessPolicy is Owned {
    function allowed(address src, bytes32 role) public view returns (bool);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Reclaimable is Ownable {
    function reclaimEther() external onlyOwner {
        msg.sender.transfer(this.balance);
    }

    function reclaimToken(ERC20 token) external onlyOwner {
        uint256 balance = token.balanceOf(this);
        token.transfer(owner, balance);
    }
}

contract Token is StandardToken, Reclaimable {
    string constant NAME = "Satoshi";
    string constant SYMBOL = "SATS";
    uint8 constant DECIMALS = 0;
    uint256 constant INITIAL_SUPPLY = 1000000 * (10 ** uint256(DECIMALS));

    function Token() public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        emit Transfer(0x0, msg.sender, INITIAL_SUPPLY);
    }

    function name() public pure returns(string _name) { _name = NAME; }
    function symbol() public pure returns(string _symbol) { _symbol = SYMBOL; }
    function decimals() public pure returns(uint8 _decimals) { _decimals = DECIMALS; }
    function version() public pure returns(string _version) { _version = "1"; }
}

contract BasicToken is Reclaimable, Ownable, ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= _allowance);

        balances[_from] -= _value;
        balances[_to] += _value;
        allowed[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval (address _spender, uint _addedValue)
    public
    returns (bool success) {
        allowed[msg.sender][_spender] += _addedValue;
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
    public
    returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue - _subtractedValue;
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function name() public view returns (string) {
        return NAME;
    }
    function totalSupply() public view returns (uint256) {
        return super.totalSupply();
    }
    function withdraw(uint256 amount) external onlyIfPolicyAllows(WITHDRAW_ROLE) {
        super.withdraw(amount);
        msg.sender.transfer(amount);
    }
    function decimals() public pure returns(uint8) { return DECIMALS; }
    function version() public pure returns(string _version) {
        return VERSION;
    }
    function setAccessPolicy(address _policy, address _owner) public onlyOwner {
        super.setAccessPolicy(_policy, _owner);
    }
    function withdrawAndSend(address _recipient, uint256 _amount) external payable {
        require(msg.value >= _amount, "NF_ET_NO_DEPOSIT");

        if (msg.value > _amount) {
            _subtractBalance(msg.sender, msg.value - _amount);
        }

        emit Withdrawal(msg.sender, _recipient, _amount);
        _recipient.transfer(_amount);
    }
    function _subtractBalance(address _who, uint256 _amount) internal {
        uint256 currentBalance = balances[_who];
        require(currentBalance >= _amount, "NF_ET_NO_BALANCE");

        balances[_who] = currentBalance.sub(_amount);
        totalSupply_ = totalSupply_.sub(_amount);

        emit Transfer(_who, 0x0, _amount);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function contractId() public pure returns (string) {
        return CONTRACT_ID;
    }
    function depositAndTransfer(address _to, uint256 _amount, bytes _data) external payable {
        deposit();
        super.depositAndTransfer(_to, _amount, _data);
    }
    function deposit() internal {
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply_ = totalSupply_.add(msg.value);
        emit Deposit(msg.sender, msg.value);
    }
    function symbol() public view returns (string) {
        return SYMBOL;
    }
    function transfer(address _to, uint256 _value) public onlyIfPolicyAllows(TRANSFER_ROLE) returns (bool) {
        return super.transfer(_to, _value);
    }
    function accessPolicy() public view returns (IAccessPolicy) {
        return policy;
    }
}

// dropped 3 malformed fragment(s) from the model output
