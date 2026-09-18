pragma solidity ^0.4.18;

contract PotatoCoin {
    address public owner;
    mapping (address => uint256) balances;
    uint256 public totalSupply;
    uint256 public mulFactor;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "Potato Coin";
    string public constant symbol = "POTATO";
    uint256 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 1000000 * 1 ether;
    uint256 public constant INITIAL_mulFactor = 100;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function addNewPotatoCoinsForSale(uint256 amount) external onlyOwner {
        balances[owner] -= amount;
        balances[this] += amount;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = safeSub(balances[_from], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        allowed[_from][msg.sender] = safeSub(_allowance, _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function transferFunds(address _to, uint256 _amount) external onlyOwner returns (bool success) {
        return super.transfer(_to, _amount);
    }
    function buy() payable public returns(bool success) {
        uint256 amount = safeDiv(msg.value, mulFactor);
        uint256 amountInWei = safeMul(amount, 1 ether);

        balances[msg.sender] += amountInWei;

        return super.transferFrom(this, msg.sender, amountInWei);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256 c) {

        require(b > 0);
        c = a / b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256 c) {

        if (a == 0) {
            return 0;
        }

        c = a * b;
        assert(c / a == b);
        return c;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setMulFactor(uint256 newMulFactor) external onlyOwner {
        mulFactor = newMulFactor;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}
