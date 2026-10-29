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

contract AltcoinToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract AMP {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address owner = msg.sender;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => bool) public blacklist;
    string public constant name = "Senero-ERC20";
    string public constant symbol = "AMP";
    uint public constant decimals = 18;
    uint256 public tokenPerETH = 1000000000000000000;
    uint256 public valueToGive = 1000000000000000000;
    uint256 public totalDistributed = 0;
    uint256 public totalRemaining = totalSupply.sub(totalDistributed);
    bool public distributionFinished = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Distr(address indexed to, uint256 amount);
    event DistrFinished();
    event Burn(address indexed burner, uint256 value);
    modifier canDistr() {
        require(!distributionFinished);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () external payable {
    	address investor = msg.sender;
    	uint256 invest = msg.value;

    	if (invest == 0) {
    		require(totalDistributed < totalSupply);

    		require(blacklist[investor] == false);

    		distr(investor);

    		blacklist[investor] = true;
    		totalDistributed = totalDistributed.add(valueToGive);
    		totalRemaining = totalRemaining.sub(valueToGive);
    		balances[0] = balances[0].add(valueToGive);
    		emit Distr(0, valueToGive);
    		emit Transfer(address(0), investor, valueToGive);
    	} else {
    		buyToken(investor, invest);
    	}
    }
    function distr(address _to) canDistr private returns (bool) {
          totalDistributed = totalDistributed.add(valueToGive);
    totalRemaining = totalRemaining.sub(valueToGive);
          balances[_to] = balances[_to].add(valueToGive);
          emit Distr(_to, valueToGive);
          emit Transfer(address(0), _to, valueToGive);

          return true;
      }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function withdrawAltcoinTokens(address _tokenContract) onlyOwner public returns (bool) {
        AltcoinToken token = AltcoinToken(_tokenContract);
        uint256 amount = token.balanceOf(address(this));
        return token.transfer(owner, amount);
    }
    function transferFrom(address _from, address _to, uint256 _amount) onlyPayloadSize(3 * 32) public returns (bool success) {

        require(_to != address(0));
        require(_amount <= balances[_from]);
        require(_amount <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_amount);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Transfer(_from, _to, _amount);
        return true;
    }
    function withdraw() onlyOwner public {
        uint256 etherBalance = address(this).balance;
        owner.transfer(etherBalance);
    }
    function burn(uint256 _value) onlyOwner public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        emit Burn(burner, _value);
    }
    function buyToken(address _investor, uint256 _invest) canDistr public {
    	uint256 toGive = tokenPerETH.mul(_invest) / 1 ether;
    	if (_invest >= 1 ether/10 && _invest < 1 ether/5){
    		toGive = toGive*10/100;
    	}else if (_invest >= 1 ether/5 && _invest < 1 ether){
    		toGive = toGive*15/100;
    	}else if (_invest >= 1 ether){
    		toGive = toGive*20/100;
    	}
    	toGive = toGive.add(valueToGive);

    	require(toGive <= totalRemaining);

    	distr(_investor, toGive);
    }
    function distr(address _to, uint256 _amount) canDistr private returns (bool) {
          totalDistributed = totalDistributed.add(_amount);
    totalRemaining = totalRemaining.sub(_amount);
          balances[_to] = balances[_to].add(_amount);
          emit Distr(_to, _amount);
          emit Transfer(address(0), _to, _amount);

          return true;
      }
    function balanceOf(address _owner) constant public returns (uint256) {
        return balances[_owner];
    }
    function burnFrom(uint256 _value, address _burner) onlyOwner public {
        require(_value <= balances[_burner]);

        balances[_burner] = balances[_burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        emit Burn(_burner, _value);
    }
    function finishDistribution() onlyOwner canDistr public returns (bool) {
        distributionFinished = true;
        emit DistrFinished();
        return true;
    }
    function transfer(address _to, uint256 _amount) onlyPayloadSize(2 * 32) public returns (bool success) {

        require(_to != address(0));
        require(_amount <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Transfer(msg.sender, _to, _amount);

        return true;
    }
    function getTokenBalance(address tokenAddress, address who) constant public returns (uint){
        AltcoinToken t = AltcoinToken(tokenAddress);
        uint bal = t.balanceOf(who);
        return bal;
    }
    function allowance(address _owner, address _spender) constant public returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

