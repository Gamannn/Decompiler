pragma solidity ^0.4.11;

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) constant returns (uint256);
  function transfer(address to, uint256 value);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract BasicToken is ERC20Basic {
  using SafeMath for uint256;

  mapping(address => uint256) balances;

  function transfer(address _to, uint256 _value) returns (bool) {
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
  }

  function balanceOf(address _owner) constant returns (uint256 balance) {
    return balances[_owner];
  }

}

library SafeMath {
  function mul(uint256 a, uint256 b) internal returns (uint256) {
    uint256 c = a * b;
    assert(a == 0 || c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }

}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) constant returns (uint256);
  function transferFrom(address from, address to, uint256 value);
  function approve(address spender, uint256 value);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value);
    function approve(address _spender, uint256 _value);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function increaseApproval (address _spender, uint _addedValue)
      returns (bool success) {
      allowed[msg.sender][_spender] = safeAdd(allowed[msg.sender][_spender], _addedValue);
      Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
      returns (bool success) {
      uint oldValue = allowed[msg.sender][_spender];
      if (_subtractedValue > oldValue) {
        allowed[msg.sender][_spender] = 0;
      } else {
        allowed[msg.sender][_spender] = safeSub(oldValue, _subtractedValue);
      }
      Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
      uint256 z = x + y;
      assert((z >= x) && (z >= y));
      return z;
    }
    function safeSub(uint256 x, uint256 y) internal returns(uint256) {
      assert(x >= y);
      uint256 z = x - y;
      return z;
    }
    function setAllowTransfer(bool _allowTransfer) {
        require(msg.sender == owner);
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 _tokensToMint, address receiver) {
        require(msg.sender == owner);
        shp.mint(receiver, _tokensToMint);
        TokenMinted(shp, receiver, _tokensToMint);
    }
    function TokenMinted(ERC20 token, address receiver, uint256 amount);
    function totalContributions() constant returns(uint256){
        return totalContributions;
    }
    function etherEscrowAddress() constant returns (address) {
        return etherEscrowAddress;
    }
    function trusteeAddress() constant returns (address) {
        return trusteeAddress;
    }
    function pauseContribution() {
        require(msg.sender == owner);
        paused = true;
    }
    function firstTierDiscountUpperLimitEther() constant returns(uint256){return minDiscountEther;}
    function closed() constant returns(bool) {
        return closed;
    }
    function FOURTH_TIER_DISCOUNT() constant returns(uint256 discountInWei) {discountInWei = 30;}
    function paused() constant returns (bool currentlyPaused) {
        return paused;
    }
    function onTransfer(address from, address to, uint256 value) returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) {
        require(msg.sender == owner);
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address _newOwner, address _newTrustee) {
      require(msg.sender == owner);
      require(!closed);
      require(_newOwner != address(0));
      require(_newTrustee != address(0));

      shp.transfer(_newOwner, shp.balanceOf(owner));
      shp.transfer(_newTrustee, shp.balanceOf(trustee));

    }
    function founderTokenCount() constant returns(uint256) {
        return founderTokenCount;
    }
    function THIRD_TIER_DISCOUNT() constant returns(uint256 discountInWei) {
        return minDiscountEther * THIRD_TIER_DISCOUNT;
    }
    function shpExchangeRate() constant returns(uint256){
        return shpExchangeRate;
    }
    function shp() constant returns (ERC20) {
        return shp;
    }
    function RESERVE_EXCHANGE_SHARE() returns (uint256) {
        return RESERVE_EXCHANGE_SHARE;
    }
    function CALLER_EXCHANGE_SHARE() constant returns(uint256){return 40;}
    function pegEtherValues(uint256 _minPresaleContributionEther,
                            uint256 _maxPresaleContributionEther,
                            uint256 _minDiscountEther,
                            uint256 _etherEscrowAddress,
                            uint256 _totalContributions,
                            uint256 _etherPaid) {
        require(msg.sender == owner);
        minPresaleContributionEther = _minPresaleContributionEther;
        maxPresaleContributionEther = _maxPresaleContributionEther;
        minDiscountEther = _minDiscountEther;
        etherEscrowAddress = _etherEscrowAddress;
        totalContributions = _totalContributions;
        etherPaid = _etherPaid;
    }
    function FOUNDER_EXCHANGE_SHARE() returns (uint256) {
        return FOUNDER_EXCHANGE_SHARE;
    }
    function minDiscountEther() constant returns(uint256){return minDiscountEther;}
    function owner() constant returns (address owner) {
        return owner;
    }
    function BOUNTY_EXCHANGE_SHARE() returns (uint256) {
        return BOUNTY_EXCHANGE_SHARE;
    }
    function thirdTierDiscountUpperLimitEther() constant returns(uint256){
        return minDiscountEther + (maxPresaleContributionEther - minPresaleContributionEther)*THIRD_TIER_DISCOUNT/shpExchangeRate/100;
    }
    function allowTransfer() constant returns(bool) {
        return allowTransfer;
    }
    function reserveTokenCount() constant returns(uint256){
        return reserveTokenCount;
    }
    function onApprove(address _owner, address _spender, uint256 _amount) constant returns (bool) {
        return allowTransfer;
    }
    function changeOwner(address _newOwner) {
        require(msg.sender == owner);
        if (msg.sender == owner) {
            owner = _newOwner;
        }
    }
    function secondTierDiscountUpperLimitEther() constant returns(uint256){
        return minDiscountEther + (maxPresaleContributionEther - minPresaleContributionEther)*(SECOND_TIER_DISCOUNT)/(100);
    }
    function maxPresaleContributionEther() constant returns(uint256){return maxPresaleContributionEther;}
    function SECOND_TIER_DISCOUNT() constant returns(uint256 discountInPercent){
        return SECOND_TIER_DISCOUNT;
    }
    function resumeContribution(){
        require(msg.sender==owner);
        paused = false;
    }
    function minPresaleContributionEther() constant returns(uint256){return minPresaleContributionEther;}
    function etherPaid() constant returns(uint256){
        return etherPaid;
    }
    function bountyAddress() constant returns (address) {
        return trusteeAddress;
    }
    function newOwner() constant returns (address) {
        return newOwner;
    }
    function destroyTokens(uint256 _value, address _sender) external {
        require(msg.sender == owner);
        shp.destroy(_value);
    }
    function MAX_GAS_PRICE() constant returns(uint256){return 100*10**9 wei;}
    function FIRST_TIER_DISCOUNT() constant returns(uint256){return 5;}
    function closeSale() {
        require(msg.sender == owner);
        closed = true;
        ClosedSale(block.timestamp);
    }
    function approvedAddresses(address addr) constant returns (bool) {
        return approvedAddresses[addr];
    }
    function proxyPayment(address ) payable returns(bool) {
        return closed;
    }
    function setShp(address _shp) external {
        require(msg.sender==owner);
        shp = ERC20(_shp);
    }
    function trustee() constant returns (address) {
        return trusteeAddress;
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

  function mint(address _to, uint256 _amount) onlyOwner canMint returns (bool) {
    totalSupply = safeAdd(totalSupply, _amount);
    balances[_to] = safeAdd(balances[_to], _amount);
    Mint(_to, _amount);
    return true;
  }

  function finishMinting() onlyOwner returns (bool) {
    mintingFinished = true;
    MintFinished();
    return true;
  }

  function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
    uint256 z = x + y;
    assert((z >= x) && (z >= y));
    return z;
  }

  function assert(bool assertion) internal {
    if (!assertion) {
      throw;
    }
  }

}

contract SHP is MintableToken {

    string public constant name = "Shape";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;

    uint256 public constant INITIAL_SUPPLY = 10**25;

    function SHP() {
        mint(owner, INITIAL_SUPPLY);
        transfer(0x0, INITIAL_SUPPLY - balances[owner]);
    }

}

