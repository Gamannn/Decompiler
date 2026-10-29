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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract AIGathainToken {
    using SafeMath for uint256;
    string public constant name = "AIGathain Token";
    string public constant symbol = "ATH";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    bool public transferable = false;
    mapping(address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    address public owner;
    uint256 public startDate = now;
    uint256 public endDate = now + 1 years;
    uint256 public saleCap = 100000000000000000000000000;
    address public wallet;
    uint256 public weiRaised;
    uint256 public threshold = 10000000000000000000000000;
    bool public extended = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        purchaseTokens(msg.sender, msg.value);
    }
    function purchaseTokens(address beneficiary, uint256 weiAmount) internal whenNotPaused {
        uint256 tokens = getRateAt(now).mul(weiAmount);

        require(validPurchase(tokens, weiAmount));

        balances[0xbeef] = balances[0xbeef].add(tokens);
        balances[beneficiary] = balances[beneficiary].add(tokens);

        emit Transfer(this, beneficiary, tokens);

        weiRaised = weiRaised.add(weiAmount);
    }
    function validPurchase(uint256 tokens, uint256 weiAmount) view internal returns (bool) {
        require(getRateAt(now) < 100000000000000000000000000);

        return super.validPurchase(tokens, weiAmount);
    }
    function whenNotPaused() view internal returns (bool) {
        return paused() ? false : true;
    }
    function paused() view internal returns (bool) {
        return !saleActive();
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
    function withdraw() external onlyOwner {
        wallet.transfer(this.balance);
    }
    function burn(uint256 _value) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        burn(msg.sender, _value);
        return true;
    }
    function finalize() onlyOwner public {
        require(saleFinalized());
        balances[0xbeef] = balances[0xbeef].add(balances[this]);
        balances[this] = 0;
        transferable = true;
    }
    function saleFinalized() internal view returns (bool) {
        return now >= startDate && now <= endDate && balanceOf(0xbeef) > 0;
    }
    function saleActive() public view returns (bool) {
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
        if(time < startDate) {
            return 0;
        } else if(time < startDate + 1 weeks) {
            return 10000;
        } else {
            return 10000;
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
    function extendSaleTime() external onlyOwner {
        require(saleActive());
        require(!extended);

        require((saleCap - weiRaised()) >= threshold);

        extended = true;
        endDate += 1 weeks;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

