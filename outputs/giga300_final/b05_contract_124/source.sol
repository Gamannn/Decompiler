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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract AithaneToken {
    using SafeMath for uint256;
    string public constant name = "Aithane Token";
    string public constant symbol = "ATH";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * 1 ether;
    bool public transferable = false;
    mapping(address => uint256) public balances;
    mapping(address => mapping(address => uint256)) public allowed;
    address public owner;
    uint256 public startDate;
    uint256 public endDate;
    uint256 public saleCap;
    address public wallet;
    uint256 public weiRaised;
    uint256 public threshold;
    bool public extended = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        buyTokens(msg.sender);
    }
    function buyTokens(address beneficiary) internal {
        require(acceptingInvestments());
        uint256 tokens = rate(now, msg.value);
        require(tokens >= minPurchase());

        balances[beneficiary] = balances[beneficiary].add(tokens);
        balances[this] = balances[this].sub(tokens);

        Transfer(this, beneficiary, tokens);
        weiRaised = weiRaised.add(msg.value);
    }
    function acceptingInvestments() internal view returns(bool) {
        return now >= startDate && now <= endDate && capNotReached();
    }
    function rate(uint256 time, uint256 amount) internal view returns(uint256) {
        return amount.mul(getRateAt(time));
    }
    function minPurchase() internal pure returns(uint256) {
        return 1 ether;
    }
    function capNotReached() internal view returns(bool) {
        return totalSupply.sub(balances[this]) > 0;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(transferable);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(_from, _to, _value);
    }
    function withdraw() external {
        require(msg.sender == owner);
        wallet.transfer(this.balance);
    }
    function burn(uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
        return true;
    }
    function finalize() external onlyOwner {
        require(isFinalizable());
        balances[owner] = balances[owner].add(balances[0xbeef]);
        balances[0xbeef] = 0;
        transferable = true;
    }
    function isFinalizable() internal view returns (bool) {
        return now >= startDate && now <= endDate && getRateAt(now) > 0;
    }
    function saleActive() public view returns(bool) {
        return now >= startDate && now <= endDate && getRateAt(now) > 0;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint256 _value) public returns (bool) {
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_from] = balances[_from].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(_from, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(transferable);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function getRateAt(uint256 time) public view returns (uint256 rate) {
        if(time < startDate){
            return 0;
        } else if(time < startDate + 1 weeks){
            return 10000;
        } else {
            return 2500;
        }
    }
    function push(address _to, uint256 _value) external onlyOwner {
        require(balances[wallet] >= _value);

        balances[wallet] = balances[wallet].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(wallet, _to, _value);
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function extendSaleTime () public onlyOwner {
    	require(!saleActive());
    	uint256 remainingTokens = getRateAt(now);
    	require((endDate + 1 weeks) < startDate);

    	extended = true;
    	endDate += 1 weeks;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

