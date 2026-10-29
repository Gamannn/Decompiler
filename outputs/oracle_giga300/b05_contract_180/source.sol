pragma solidity ^0.4.15;

library SafeMath {
  function mul(uint256 a, uint256 b) pure internal returns (uint256) {
    uint256 c = a * b;
    assert(a == 0 || c / a == b);
    return c;
  }
  function div(uint256 a, uint256 b) pure internal returns (uint256) {
    uint256 c = a / b;
    return c;
  }
  function sub(uint256 a, uint256 b) pure internal returns (uint256) {
    assert(b <= a);
    return a - b;
  }
  function add(uint256 a, uint256 b) pure internal returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract LCBrixTokenCrowdsale {
    using SafeMath for uint256;
    address public beneficiary = 0x8399a0673487150f7C5D22b88546EC991814aB03;
    LCBrixToken public token = LCBrixToken(0xC257bF0a9D24A62a12898dcdeD755196D20FAc17);
    uint256 public tokenPrice = 0.00375 ether;
    uint256 public deadline = 1518652800;
    uint256 public goalInEthers = 1000 ether;
    uint256 public amountRaised = 0;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public tokenBalanceOf;
    bool public crowdsaleClosed = false;
    bool public goalReached = false;
    event FundTransfer(address backer, uint amount, bool isContribution);

    function recalcFlags() public {
      if (block.timestamp >= deadline || token.balanceOf(this) <= 0)
        crowdsaleClosed = true;
      if (amountRaised >= goalInEthers)
        goalReached = true;
    }
    function transferRemainingTokens() public {
      require(crowdsaleClosed);
      require(msg.sender == beneficiary);
      token.transfer(beneficiary, token.balanceOf(this));
    }
    function recalcTokenPrice() public {
      uint256 tokensLeft = token.balanceOf(this);
      if (tokensLeft <=  400000000000)
        tokenPrice = 0.00500 ether;
      else
      if (tokensLeft <= 1200000000000)
        tokenPrice = 0.00438 ether;
    }
    function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public {
      _extraData = "";
      require(crowdsaleClosed && !goalReached);
      uint256 amount = balanceOf[_from];
      uint256 tokenAmount = tokenBalanceOf[_from];
      require(token == _token && tokenAmount == _value && tokenAmount == token.balanceOf(_from) && amount >0);
      token.transferFrom(_from, this, tokenAmount);
      _from.transfer(amount);
      balanceOf[_from] = 0;
      tokenBalanceOf[_from] = 0;
      FundTransfer(_from, amount, false);
    }
    function transferGainedEther() public {
      require(goalReached);
      require(msg.sender == beneficiary);
      if (beneficiary.send(this.balance)) {
        FundTransfer(beneficiary, this.balance, false);
      }
    }
    function () payable public {
      require(!crowdsaleClosed);
      uint256 amount = msg.value;
      uint256 tokenAmount = amount.mul(1000000);
      tokenAmount = tokenAmount.div(tokenPrice);
      require(token.balanceOf(this) >= tokenAmount);
      amountRaised = amountRaised.add(amount);
      balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);
      tokenBalanceOf[msg.sender] = tokenBalanceOf[msg.sender].add(tokenAmount);
      FundTransfer(msg.sender, amount, true);
      token.transfer(msg.sender, tokenAmount);
      recalcTokenPrice();
    }
}


// dropped 1 malformed fragment(s) from the model output
