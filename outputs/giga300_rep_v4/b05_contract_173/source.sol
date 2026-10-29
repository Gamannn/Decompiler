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

contract Aubomobilecoin {
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    string public constant name = "Aubomobilecoin";
    string public constant symbol = "AUAB";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 0;
    address public owner;
    uint256 public rate = 0;
    uint256 public totalFundingSupply = 0;
    uint256 public constant MAX_SUPPLY = 1000000000000000000000000000;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    string public constant version = '1.0';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0));
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        allowed[_from][msg.sender] = _allowance.sub(_amount);
        Transfer(_from, _to, _amount);
        return true;
    }
    function setRate(uint256 newRate) public onlyOwner {
        rate = newRate;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function withdrawCoinToOwner(uint256 amount) external onlyOwner {
        _transfer(this, msg.sender, amount);
    }
    function _transfer(address _from, address _to, uint256 _amount) internal {
        require(totalFundingSupply < totalSupply.mul(_amount));

        balances[_from] = balances[_from].add(_amount);

        Transfer(0, _to, _amount);
    }
    function etherProceeds() external payable onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable external {
        purchaseTokens(msg.value);
        totalFundingSupply = totalFundingSupply.add(msg.value);
    }
    function purchaseTokens(uint256 _ether) internal {
        uint256 tokens = _ether.mul(rate);

        assert(tokens > 0);

        totalSupply = totalSupply.add(tokens);
        balances[msg.sender] += tokens;
        Transfer(0, msg.sender, tokens);
    }
}
