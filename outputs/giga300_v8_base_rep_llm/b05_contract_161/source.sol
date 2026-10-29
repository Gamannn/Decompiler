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

contract TokenTimelock is Ownable {
    using SafeERC20 for ERC20Basic;
    using SafeMath for uint256;
    ERC20Basic public token;
    address public beneficiary;
    uint256 public releaseTime;
    function TokenTimelock(ERC20Basic _token, address _beneficiary, uint256 _releaseTime) public {
        require(_releaseTime > now);
        token = _token;
        beneficiary = _beneficiary;
        releaseTime = _releaseTime;
    }
    function release() public {
        require(now >= releaseTime);
        uint256 amount = token.balanceOf(this);
        require(amount > 0);
        token.safeTransfer(beneficiary, amount);
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeERC20 {
    function safeTransfer(ERC20Basic token, address to, uint256 value) internal {
        assert(token.transfer(to, value));
    }
    function safeTransferFrom(ERC20 token, address from, address to, uint256 value) internal {
        assert(token.transferFrom(from, to, value));
    }
    function safeApprove(ERC20 token, address spender, uint256 value) internal {
        assert(token.approve(spender, value));
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 totalSupply_;
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) internal allowed;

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
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function () payable public {
        buyTokens(msg.sender);
    }
    function name() public view returns (string _name) {
        return name;
    }
    function reclaimToken(ERC20Basic token) external onlyOwner {
        uint256 balance = token.balanceOf(this);
        token.transfer(owner, balance);
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function decimals() public constant returns (uint8) {
        return decimals;
    }
    function endTime() public constant returns (uint256) {
        return endTime;
    }
    function cap() public constant returns (uint256) {
        return cap;
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        Unpause();
    }
    function weiRaised() public constant returns (uint256) {
        return weiRaised;
    }
    function mint(address _to, uint256 _amount) onlyOwner public returns (bool success) {
        totalSupply = totalSupply.add(_amount);
        balanceOf[_to] = balanceOf[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(address(0), _to, _amount);
        return true;
    }
    function withdrawToAdress(address _adress, uint256 _amount) public payable{
    	require(msg.sender==owner);
    	require(_adress!=0x0);
    	require(this.balance>=_amount);
    	_adress.transfer(_amount);

    }
    function paused() public view returns (bool currentlyPaused) {
        return pausedState;
    }
    function withdrawToOwner(uint256 _weiAmount) public {
        require(msg.sender == owner);
        require(this.balance >= _weiAmount);
        owner.transfer(_weiAmount);
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function startTime() public view returns (uint256) {
        return startTime;
    }
    function changeCap(uint256 newCap) public {
        require(msg.sender == owner);
        require(newCap > 0);
        cap = newCap;
    }
    function destroy() public {
        require(msg.sender == owner);
        selfdestruct(owner);
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function owner() public view returns (address) {
        return owner;
    }
    function symbol() public view returns (string) {
        return symbol;
    }
    function price() public constant returns (uint256) {
        return getRate();
    }
    function getRate() internal constant returns (uint256) {
        return price;
    }
    function changePrice(uint256 newPrice) public {
        require(owner == msg.sender);
        price = newPrice;
        ChangePrice(price);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(mintingFinished);
        require(_to != 0x0);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function buyTokens(address _investor) payable public {
    	require(mintingFinished == false);
    	require(_investor != address(0));
    	require(validPurchase());
    	uint256 tokens = msg.value.div(price());
    	mintingFinished = false;
    	balanceOf[owner] = balanceOf[owner].add(tokens);
    	balanceOf[_investor] = balanceOf[_investor].add(tokens);
    	Transfer(owner, _investor, tokens);
    }
    function validPurchase() internal view returns (bool) {
    	bool withinPeriod = now >= startTime && now <= endTime;
    	bool nonZeroPurchase = msg.value != 0;
    	return withinPeriod && nonZeroPurchase && weiRaised.add(msg.value) <= cap();
    }
    function hasEnded() public constant returns (bool) {
        return now > endTime || super.hasEnded();
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
        OwnershipTransferred(owner, newOwner);
    }
    function destroyAndSend(address _recipient) onlyOwner public {
        selfdestruct(_recipient);
    }
}

contract MintableToken is StandardToken, Ownable {
    event Mint(address indexed to, uint256 amount);
    event MintFinished();
    bool public mintingFinished = false;
    modifier canMint() {
        require(!mintingFinished);
        _;
    }
    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply_ = totalSupply_.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(address(0), _to, _amount);
        return true;
    }
    function finishMinting() onlyOwner canMint public returns (bool) {
        mintingFinished = true;
        MintFinished();
        return true;
    }
}

