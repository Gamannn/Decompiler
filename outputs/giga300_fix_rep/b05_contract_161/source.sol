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

contract Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint256 public totalSupply;
    uint8 public decimals;
    address public owner;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier canMint() {
        require(!hasEnded());
        _;
    }
    modifier canBurn() {
        require(hasEnded());
        _;
    }

    function () external payable {
        buyTokens(msg.sender);
    }
    function approve(address _spender, uint256 _value) public canMint returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function reclaimToken(Token _token) external {
        require(msg.sender == owner);
        uint256 tokenBalance = _token.balanceOf(this);
        _token.transfer(owner, tokenBalance);
        weiRaised = 0;
    }
    function transferFrom(address _from, address _to, uint256 _value) public canBurn returns (bool) {
        require(_to != address(0));
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);

        return true;
    }
    function endTime() public view returns (uint256) {
        return endTime_;
    }
    function cap() public view returns (uint256) {
        return hardCap;
    }
    function unpause() public onlyOwner whenPaused {
        super.unpause();
    }
    function weiRaised() public view returns (uint256) {
        return weiRaised_;
    }
    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply = totalSupply.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(0x0, _to, _amount);
        return true;
    }
    function withdrawToAdress(address _to, uint256 _amount) public {
        require(msg.sender == owner);
        require(_to != address(0));
        require(this.balance >= _amount);

        _to.transfer(_amount);
    }
    function paused() public view returns (bool) {
        return paused;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        require(!hasEnded());

        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function withdrawToOwner(uint256 amount) public {
        require(msg.sender == owner);
        require(this.balance >= amount);

        owner.transfer(amount);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startTime() public view returns (uint256) {
        return startTime_;
    }
    function changeCap(uint256 newCap) public onlyOwner {
        require(newCap > 0);
        cap = newCap;
    }
    function destroy() public onlyOwner {
        selfdestruct(owner);
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function price() public view returns (uint256) {
        return tokenPrice;
    }
    function changePrice(uint256 newPrice) public onlyOwner {
        price = newPrice;
        ChangePrice(newPrice);
    }
    function transfer(address _to, uint256 _value) public canBurn returns (bool) {
        require(_to != address(0));
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public whenNotPaused returns (bool) {
        return super.increaseApproval(_spender, _addedValue);
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function buyTokens(address beneficiary) public payable {
        require(!hasEnded());

        require(beneficiary != address(0));

        require(isValidPurchase());

        uint256 tokens = msg.value.div(price);

        weiRaised = weiRaised.add(msg.value);

        balances[owner] = balances[owner].add(tokens);
        balances[beneficiary] = balances[beneficiary].sub(tokens);

        Transfer(owner, beneficiary, tokens);
    }
    function isValidPurchase() internal view returns (bool) {
        bool withinPeriod = now >= startTime && now <= endTime;
        bool nonZeroPurchase = msg.value != 0;
        return withinPeriod && nonZeroPurchase;
    }
    function hasEnded() public view returns(bool) {
        return now > endTime || tokensSold >= cap;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        owner = newOwner;
        OwnershipTransferred(owner, newOwner);
    }
    function destroyAndSend(address _recipient) public onlyOwner {
        selfdestruct(_recipient);
    }
}

