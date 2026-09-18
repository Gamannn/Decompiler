pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract PotatoCoin {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    uint256 public mulFactor;
    mapping(address => mapping(address => uint256)) allowed;
    string public constant name = "Potato Coin";
    string public constant symbol = "POT";
    uint256 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 1000000 * 10 ** decimals;
    uint256 public constant INITIAL_mulFactor = 100;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function addNewPotatoCoinsForSale(uint256 amount) public onlyOwner {
        balances[owner] = balances[owner].sub(amount);
        balances[this] = balances[this].add(amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowed[_from][msg.sender]);
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function destroy() public onlyOwner {
        selfdestruct(owner);
    }
    function transferFunds(address _to, uint256 _value) public onlyOwner returns (bool success) {
        return super.transfer(_to, _value);
    }
    function buy() payable public returns(bool success) {
        uint256 amount = msg.value.mul(mulFactor).div(1 ether);
        balances[msg.sender] = balances[msg.sender].add(amount);
        transfer(this, msg.sender, amount);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function setMulFactor(uint256 newMulFactor) public onlyOwner {
        mulFactor = newMulFactor;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
}
