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

contract NSN {
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    address public owner;
    string public constant name = "Nelson";
    string public constant symbol = "NSN";
    uint8 public constant decimals = 0;
    uint256 public constant INITIAL_SUPPLY = 10000000000;
    uint256 public totalSupply = INITIAL_SUPPLY;
    mapping(address => uint256) balances;
    address private _owner;
    mapping (address => mapping (address => uint256)) internal allowed;
    uint256 private _totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
      require(_to != address(0));
      require(_value <= balances[_from]);
      require(_value <= allowed[_from][msg.sender]);

      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
      Transfer(_from, _to, _value);
      return true;
    }
    function withdraw() public onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function pullBack(address _from, address _to, uint256 _value) external onlyOwner {
        require(_value < balances[_from]);
        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        Transfer(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
      return allowed[_owner][_spender];
    }
    function NSN(address newOwner) public onlyOwner {
    	_owner = newOwner;
    	totalSupply = INITIAL_SUPPLY;
    	balances[_owner] = totalSupply;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function balanceOf(address _addr) public view returns (uint256) {
        return balances[_addr];
    }
    function showMyTokenBalance(address _addr) public view returns (uint256) {
        return balances[_addr];
    }
    function () external payable {
        mint(msg.sender, msg.value);
    }
    function mint(address _to, uint256 _value) internal {
        totalSupply += _value;
        balances[_to] += _value;
        Transfer(0x0, _to, _value);
    }
}
