pragma solidity ^0.4.24;

interface ERC20Interface {
    function totalSupply() external view returns (uint256);
    function balanceOf(address tokenOwner) external view returns (uint256 balance);
    function allowance(address tokenOwner, address spender) external view returns (uint256 remaining);
    function transfer(address to, uint256 tokens) external returns (bool success);
    function approve(address spender, uint256 tokens) external returns (bool success);
    function transferFrom(address from, address to, uint256 tokens) external returns (bool success);

    event Transfer(address indexed from, address indexed to, uint256 tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint256 tokens);
}

contract Nsys {
    address public owner;
    TokenERC20 public nsys;
    address public wallet;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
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

contract TokenERC20 is ERC20Interface, Nsys {
    uint256 constant private MAX_UINT256 = 2**256 - 1;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        uint256 allowance = allowed[_from][msg.sender];
        if (balances[_from] >= _value && allowance >= _value) {
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            balances[_to] += _value;
            emit Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function createToken(
        uint256 _total,
        string _name,
        uint8 _decimals,
        string _symbol
    ) public onlyOwner {
        nsys = new TokenERC20();
        nsys.totalSupply();
        nsys.balanceOf(this);
        nsys.transfer(wallet, _total.mul(1 ether));
        nsys.approve(owner, _total.mul(1 ether));
        nsys.name();
        nsys.symbol();
        nsys.decimals();
        nsys.owner();
        nsys.transfer(owner, _total.mul(1 ether));
        nsys.transferFrom(owner, this, _total.mul(1 ether));
        nsys.createToken(_total, _name, _decimals, _symbol);
    }
    function setWallet(address _wallet) public onlyOwner {
        wallet = _wallet;
    }
    function setOwner(address _owner) public onlyOwner {
        owner = _owner;
    }
    function setNameSys(TokenERC20 _nsys) public onlyOwner {
        nsys = _nsys;
    }
}

