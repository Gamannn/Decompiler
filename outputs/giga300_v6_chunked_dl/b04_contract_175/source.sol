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

contract CMC {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) internal allowed;
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;
    address public owner;
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event Transfer(address indexed from, address indexed to, uint256 value);
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function approve(
        address _spender,
        uint256 _value
    )
    public
    returns (bool)
    {
        _approve(msg.sender, _spender, _value);
        return true;
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        allowed[owner][spender] = value;
        emit Approval(owner, spender, value);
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

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function INITIAL_SUPPLY() public view returns (uint256) {
        return 2*10**20;
    }
    function MAX_SUPPLY() public view returns (uint256) {
        return 200*10**20;
    }
    function increaseAllowance(
        address _spender,
        uint256 _addedValue
    )
    public
    returns (bool success)
    {
        allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function withdrawETH(address _to, uint256 _amount) external onlyOwner {
        require(address(this).balance >= _amount, "CIPX: Amount not enough");
        require(_to != address(0), 'CIPX: Address is zero');
        _to.transfer(_amount);
    }
    function mintNew(uint256 amount) external onlyOwner {
        uint256 maxAmount = MAX_SUPPLY().sub(totalSupply());
        require(maxAmount >= amount, "CIX: Can't have more token");
        _mint(msg.sender, amount);
    }
    function _mint(address _to, uint256 _amount) internal {
        require(_to != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Transfer(address(0), _to, _amount);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawToken(address tokenAddress, uint amount) external onlyOwner {
        require(balanceOf(this) >= amount, "CIPX: Amount not enough");
        require(tokenAddress != address(0), "CIPX: Token address is zero");

        _transfer(tokenAddress, this, amount);
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0), 'CIPX: Transfer to the zero address');

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function decreaseAllowance(
        address _spender,
        uint256 _subtractedValue
    )
    public
    returns (bool success)
    {
        uint256 oldValue = allowed[msg.sender][_spender];
        allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(
        address _owner,
        address _spender
    )
    public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        if (_newOwner != address(0)) {
            owner = _newOwner;
        }
    }
}

