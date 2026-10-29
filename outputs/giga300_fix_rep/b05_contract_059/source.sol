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

contract CryptoCatsToken {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public _totalSupply;
    uint256 public totalSupply;
    uint256 public ICOStart;
    uint256 public ICOEnd;
    mapping(address => uint256) balances;
    mapping(uint256 => address) owners;
    uint256 tokenCount = 0;
    mapping(uint256 => address) tokenOwners;
    mapping(address => mapping (address => uint256)) allowed;
    uint256 public drainAmount;
    address public owner;
    bool isDrainEnabled = false;
    mapping(uint256 => address) drains;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
    	allowed[msg.sender][_spender] = _value;
    	Approval(msg.sender, _spender, _value);
    	return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        if (_value > 0) {
            allowed[_from][msg.sender] = allowed[_from][msg.sender].add(_value);
            balances[_from] = balances[_from].sub(_value);
            balances[msg.sender] = balances[msg.sender].add(_value);
            emit Transfer(_from, msg.sender, _value);
            return true;
        } else {
            return false;
        }
    }
    function endICO () public onlyOwner{
        isDrainEnabled = true;
        if (balances[owner] > 1000000000000000){
            _totalSupply -= balances[owner];
            balances[owner] = 1000000000000000;
        }
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startICO () public onlyOwner{
        ICOStart = now;
        ICOEnd = now + 15 days;
        totalSupply = 0;
        _totalSupply = 0;
    }
    function drain() external onlyOwner {
        owner.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        if((balances[owner] - _value) >= 0 && now < ICOEnd && _value >= 0.001 ether){
            return true;
        }else if(owner == msg.sender && now >= ICOEnd && _value >= 0.001 ether){
            return true;
        }else if(owner == msg.sender && now >= ICOStart + 1 years && _value >= 0.001 ether){
            return true;
        }else if(owner == msg.sender && now >= ICOStart + 2 years && _value >= 0.001 ether){
            return true;
        }else if(owner == msg.sender && now >= ICOStart + 3 years && _value >= 0.001 ether){
            return true;
        }else{
            if(_value > 0){
                balances[msg.sender] = balances[msg.sender].sub(_value);
                balances[_to] = balances[_to].add(_value);
                Transfer(msg.sender, _to, _value);
            }
            return true;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      balances[newOwner] = balances[owner];
      balances[owner] = 0;
      owner = newOwner;
    }
}

