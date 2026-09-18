pragma solidity ^0.4.24;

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

contract SacToken is StandardToken {
    using SafeMath for uint256;
    string public constant name = "Sac Token";
    string public constant symbol = "SAC";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * (10 ** uint256(decimals));
    address ownerAddress;
    mapping (address => bool) allowedToMint;
    modifier onlyOwner() {
        require(msg.sender == ownerAddress);
        _;
    }
    modifier onlyAllowedToMint() {
        require(allowedToMint[msg.sender]);
        _;
    }
    constructor () public {
        ownerAddress = msg.sender;
        balances[ownerAddress] = totalSupply;
        allowedToMint[ownerAddress] = true;
    }
    function mintTokens(address receiver, uint256 amount) external onlyOwner returns (bool success) {
        require(receiver != address(0));
        require(amount > 0);

        balances[receiver] += amount;
        totalSupply += amount;
        emit Transfer(address(this), receiver, amount);
        return true;
    }
    function setAllowedToMint(address _address, bool value) external onlyOwner {
        allowedToMint[_address] = value;
    }
}

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Sniper {
    using SafeMath for uint256;
    SacToken sacToken;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    uint256 public harvestableBalance;
    uint256 public fetchBalance;
    uint256 public unfetchedVault;
    mapping (address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Harvest(address indexed sender, uint256 amount);
    event Fetch(address indexed sender, uint256 amount);
    event Unfetch(address indexed sender, uint256 amount);
    event ToSnipe(address indexed sender, uint256 amount);
    event SacUp(address indexed sender, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract StandardToken is ERC20Basic {
    using SafeMath for uint256;
    mapping (address => mapping (address => uint256)) internal allowed;
    mapping(address => uint256) balances;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public
    returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function fetchvault() public {
        sacToken.harvest();
    }
    function sacUpto(address _address) public {
        require(toSnipe < 1 ether);
        toSnipe = toSnipe.sub(sacToken.balanceOf(_address));
        sacUpto[_address] = 1;
    }
    function newOwner() public view returns (address) {
        return newOwner;
    }
    function unfetchedVault() public view returns (uint256) {
        return sacToken.balanceOf(address(this));
    }
    function toSnipe() public view returns (uint256) {
        return toSnipe;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable public {}
    function fetchBalance() external onlyOwner {
        uint256 amount = address(this).balance.sub(toSnipe);
        msg.sender.transfer(amount);
    }
    function harvestableBalance() public view returns (uint256) {
        return toSnipe.sub(toSnipe.div(100).mul(10));
    }
    function sacUp() public {
        toSnipe = toSnipe.add(1);
    }
    function owner() public view returns (address) {
        return owner;
    }
}
