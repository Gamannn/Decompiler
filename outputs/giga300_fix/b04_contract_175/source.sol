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

contract CryptoCats {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    uint256 constant public INITIAL_SUPPLY = 10**27;
    uint256 constant public MAX_SUPPLY = 10**30;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function approve(address _spender, uint256 _value) public returns (bool) {
        require(_spender != address(0));
        require(_value > 0);

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_to != address(0));

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function increaseAllowance(
        address _spender,
        uint256 _addedValue)
        public
        returns (bool)
    {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function withdrawETH(address _to, uint256 _amount) external onlyOwner {
        require(address(this).balance >= _amount, "CryptoX: Amount not enough");
        if (_to != address(0)) {
            _to.transfer(_amount);
        } else {
            revert();
        }
    }
    function mintNew(uint256 amount) public onlyOwner {
        uint256 nextTotalSupply = totalSupply.add(amount);

        require(nextTotalSupply <= MAX_SUPPLY, "CryptoX: Can't have more tokens");

        _mint(msg.sender, amount);
    }
    function _mint(address _to, uint256 _value) internal {
        require(_to != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(address(0), _to, _value);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawToken(address _tokenContract, uint256 _amount) external onlyOwner {
        require(balanceOf(address(this)) >= _amount);

        if (_tokenContract == address(0x0)) {
            owner.transfer(_amount);
        } else {
            ERC20Basic token = ERC20Basic(_tokenContract);
            token.transfer(owner, _amount);
        }
    }
    function decreaseAllowance(address _spender, uint256 _subtractedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].sub(_subtractedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_from != address(0));
        require(_to != address(0));

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

