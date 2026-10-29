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

contract Sofin {
    using SafeMath for uint256;
    string public constant name = "SOFIN";
    string public constant symbol = "SOFIN";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * (10 ** decimals);
    uint256 public constant token_creation_cap = 1000000000 * (10 ** decimals);
    address public multiSigWallet;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    bool public active = false;
    uint256 public oneTokenInWei = 0.0000000000000001 ether;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyActive() {
    	require(active);
    	_;
    }
    modifier onlyDuringIco() {
    	require(!active);
    	_;
    }
    modifier onlyPayloadSize(uint size) {
      	if(msg.data.length < size + 4) {
        	throw;
      	}
      	_;
    }

    function () external payable onlyActive {
    	require(msg.value > 0);

    	uint256 tokensBought = msg.value.div(oneTokenInWei).mul(10 ** decimals);

    	require(totalSupply.add(tokensBought) <= token_creation_cap);

    	balances[msg.sender] += tokensBought;
    	totalSupply = totalSupply.add(tokensBought);

    	Transfer(this, msg.sender, tokensBought);
    	Transfer(0, msg.sender, tokensBought);
    	Purchase(msg.sender, msg.sender, msg.value, tokensBought);
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
    	require(_from != address(0));
    	balances[msg.sender] = balances[msg.sender].sub(_amount);
    	balances[_to] = balances[_to].add(_amount);
    	allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
    	Transfer(_from, _to, _amount);
    	return true;
    }
    function withdraw() external {
    	require(msg.sender == multiSigWallet);
    	multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _amount) public {
    	require(_amount > 0);

    	balances[msg.sender] = balances[msg.sender].sub(_amount);
    	totalSupply = totalSupply.sub(_amount);

    	Transfer(msg.sender, address(0), _amount);
    }
    function finalize() external onlyOwner {
    	active = true;
    	Transfer(0, multiSigWallet, balances[0]);
    }
    function decreaseApproval (address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function owner() public view returns (address owner) {
        owner = multiSigWallet;
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
    	require(_to != address(0));
    	balances[msg.sender] = balances[msg.sender].sub(_amount);
    	balances[_to] = balances[_to].add(_amount);
    	Transfer(msg.sender, _to, _amount);
    	return true;
    }
    function setTokenPriceInWei(uint256 newTokenPriceInWei) external {
    	require(msg.sender == multiSigWallet);
    	oneTokenInWei = newTokenPriceInWei;
    }
    function increaseApproval (address _spender, uint _addedValue)
      public
      returns (bool success) {
      allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
      Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function mintTokens(address beneficiary, uint256 amount) external payable onlyOwner {
    	uint256 tokens = amount.mul(10 ** decimals);

    	uint256 newTotalSupply = totalSupply.add(tokens);

    	assert(newTotalSupply <= token_creation_cap);

    	balances[beneficiary] += tokens;
    	totalSupply = newTotalSupply;

    	Transfer(this, beneficiary, tokens);
    	Transfer(this, 0x0, tokens);
    }
}

