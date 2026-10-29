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

contract AIToken {
    event Burn(uint256);
    using SafeMath for uint256;
    string constant public name = "AIGathain Token";
    string constant public symbol = "ATH";
    uint8 constant public decimals = 18;
    uint256 public totalSupply;
    bool public transferable;
    mapping(address => uint256) public balances;
    mapping(address => mapping(address => uint256)) public allowed;
    address public owner;
    uint256 public startDate;
    uint256 public endDate;
    uint256 public saleCap;
    address public wallet;
    uint256 public weiRaised;
    uint256 public threshold;
    bool public extended;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        purchaseTokens(msg.sender, msg.value);
    }
    function purchaseTokens(address _beneficiary, uint256 _weiAmount) internal {
        require(saleActive());
        uint256 tokens = _getTokenAmount(_weiAmount);

        uint256 rate = getRateAt(now).mul(_weiAmount);
        require(rate < tokens);

        balances[0xbeef] = balances[0xbeef].sub(tokens);
        balances[_beneficiary] = balances[_beneficiary].add(tokens);
        Transfer(0xbeef, _beneficiary, tokens);

        weiRaised = _weiAmount.add(weiRaised);
    }
    function _getTokenAmount(uint256 _weiAmount) internal view returns (uint256) {
        return _weiAmount.mul(10 ** uint256(decimals));
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
        _transfer(_from, _to, _amount);
        return true;
    }
    function _transfer(address _from, address _to, uint _amount) internal {
        require(transferable);

        balances[_from] = balances[_from].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        Transfer(_from, _to, _amount);
    }
    function withdraw() onlyOwner public {
        wallet.transfer(this.balance);
    }
    function burn(uint256 _amount) public returns(bool success){
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);
        Burn(_amount);
        return true;
    }
    function finalise() onlyOwner public {
        require(!saleActive());
        balances[0xbeef] = balances[0xbeef].add(balances[this]);
        balances[this] = 0;
        transferable = true;
    }
    function saleActive() public view returns (bool) {
        return now >= startDate && now <= endDate && getRateAt(now) > 0;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint256 _amount) public returns (bool success) {
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
        balances[_from] = balances[_from].sub(_amount);
        totalSupply = totalSupply.sub(_amount);
        Burn(_amount); // Corrected to pass only _amount as an argument
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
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
    function push(address _to, uint256 _amount) external onlyOwner {
        require(balances[wallet] >= _amount);

        balances[wallet] = balances[wallet].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        Transfer(wallet, _to, _amount);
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

        require((saleCap.sub(weiRaised)) >= threshold);

        extended = true;
        endDate += 1 weeks;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      owner = newOwner;
    }
}

