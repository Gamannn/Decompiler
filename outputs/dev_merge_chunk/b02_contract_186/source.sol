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

contract PotatoCoin {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    uint256 public mulFactor = 10**18;
    mapping (address => mapping (address => uint256)) allowed;
    string public name = "Potato Coin";
    string public symbol = "POTATO";
    uint256 public decimals = 18;
    uint256 public INITIAL_SUPPLY = 100000000000000000000000000;
    uint256 public INITIAL_mulFactor = 10**18;
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function addNewPotatoCoinsForSale(uint256 amount) external onlyOwner{
        balances[owner] -= amount;
        balances[this] += amount;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function destroy() external onlyOwner {
        selfdestruct(owner);
    }
    function transferFunds(address _to, uint256 _value) external onlyOwner {
        super.transfer(_to, _value);
    }
    function buy() payable public {
        uint256 amount = msg.value.mul(mulFactor).div(INITIAL_mulFactor);
        balances[msg.sender] = amount;
        _transfer(this, msg.sender, amount);
    }
    function _transfer(address _from, address _to, uint _value) internal returns (bool success) {
        require(_value > 0 );
        uint256 fromBalance = balances[_from];
        uint256 toBalance = balances[_to];

        balances[_from] = fromBalance.sub(_value);
        balances[_to] = toBalance.add(_value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setMulFactor(uint256 newMulFactor) external onlyOwner{
        mulFactor = newMulFactor;
    }
    function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
}

