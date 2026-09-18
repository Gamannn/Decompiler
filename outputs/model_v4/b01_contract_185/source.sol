pragma solidity ^0.4.18;

contract ShpToken {
    string public constant name = "ShapeShift";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;
    uint public INITIAL_SUPPLY = 100000000 * (10 ** uint(decimals));

    function ShpToken() public {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
    }
    function burn(uint _value) public returns (bool success) {
        require(_value > 0 );
        require(balances[msg.sender] >= _value);
        address burner = msg.sender;
        balances[burner] -= _value;
        totalSupply -= _value;
        Transfer(burner, address(0), _value);
        return true;
    }
    function setAllowTransfer(bool allowed) external onlyOwner {
      allowTransfer = allowed;
    }
    function mintTokens(uint amount, address beneficiary) external onlyOwner {
      shp.mint(beneficiary, amount);
    }
    function totalContributions() public view returns (uint) {
      return totalContributions;
    }
    function etherEscrowAddress() public view returns (address) {
      return etherEscrowAddress;
    }
    function trusteeAddress() public view returns (address) {
      return trusteeAddress;
    }
    function pauseContribution() external onlyOwner {
      paused = true;
    }
    function firstTierDiscountUpperLimitEther() public view returns (uint) {
      return firstTierDiscountUpperLimitEther;
    }
    function closed() public view returns (bool) {
      return closed;
    }
    function FOURTH_TIER_DISCOUNT() view public returns (uint discount) {
      return FOURTH_TIER_DISCOUNT;
    }
    function paused() public view returns (bool currentlyPaused) {
      return paused;
    }
    function onTransfer(address from, address to, uint tokens) external returns (bool success) {
      return super.transfer(to, tokens);
    }
    function setShpExchangeRate(uint rate) external onlyOwner {
      shpExchangeRate = rate;
    }
    function founderTokenCount() public view returns (uint) {
      return founderTokenCount;
    }
    function THIRD_TIER_DISCOUNT() public pure returns (uint) {
      return 15;
    }
    function shpExchangeRate() public view returns (uint) {
      return shpExchangeRate;
    }
    function shp() public view returns (StandardToken) {
      return shp;
    }
    function RESERVE_EXCHANGE_SHARE() public pure returns (uint) {
      return RESERVE_EXCHANGE_SHARE;
    }
    function CALLER_EXCHANGE_SHARE() public pure returns (uint) {
      return CALLER_EXCHANGE_SHARE;
    }
    function pegEtherValues(
      uint _minPresaleContribution,
      uint _maxPresaleContribution,
      uint _firstTierDiscountUpperLimit,
      uint _secondTierDiscountUpperLimit,
      uint _thirdTierDiscountUpperLimit,
      uint _minDiscount
    ) external onlyOwner {
      minPresaleContributionEther = _minPresaleContribution;
      maxPresaleContributionEther = _maxPresaleContribution;
      firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimit;
      secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimit;
      thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimit;
      minDiscountEther = _minDiscount;
    }
    function FOUNDER_EXCHANGE_SHARE() public pure returns (uint) {
      return FOUNDER_EXCHANGE_SHARE;
    }
    function minDiscountEther() public view returns (uint) {
      return minDiscountEther;
    }
    function owner() public view returns (address) {
      return owner;
    }
    function BOUNTY_EXCHANGE_SHARE() public pure returns (uint) {
      return BOUNTY_EXCHANGE_SHARE;
    }
    function thirdTierDiscountUpperLimitEther() public view returns (uint) {
      return thirdTierDiscountUpperLimitEther;
    }
    function allowTransfer() public view returns (bool) {
      return allowTransfer;
    }
    function reserveTokenCount() public view returns (uint) {
      return reserveTokenCount;
    }
    function onApprove(address _owner, address _spender, uint _value) public constant returns (bool) {
      return allowTransfer;
    }
    function changeOwner(address _newOwner) external onlyOwner {
      if (_newOwner != owner) {
        owner = _newOwner;
      }
    }
    function secondTierDiscountUpperLimitEther() public view returns (uint) {
      return secondTierDiscountUpperLimitEther;
    }
    function maxPresaleContributionEther() public view returns (uint) {
      return maxPresaleContributionEther;
    }
    function SECOND_TIER_DISCOUNT() public pure returns (uint) {
      return SECOND_TIER_DISCOUNT;
    }
    function resumeContribution() external onlyOwner {
      paused = false;
    }
    function minPresaleContributionEther() public view returns (uint) {
      return minPresaleContributionEther;
    }
    function etherPaid() public view returns (uint) {
      return etherPaid;
    }
    function bountyAddress() public view returns (address) {
      return bountyAddress;
    }
    function newOwner() public view returns (address) {
      return newOwner;
    }
    function destroyTokens(uint amount, address addr) external onlyOwner {
      shp.burn(amount);
    }
    function MAX_GAS_PRICE() view public returns (uint) {
      return MAX_GAS_PRICE;
    }
    function FIRST_TIER_DISCOUNT() view public returns (uint) {
      return FIRST_TIER_DISCOUNT;
    }
    function closeSale() external onlyOwner {
      closed = true;
      ContributionReceived(this, 0, 0);
    }
    function approvedAddresses(address addr) public view returns (bool) {
      return approvedAddresses[addr];
    }
    function proxyPayment(address ) public payable onlyEtherEscrow returns (bool) {
      return true;
    }
    function setShp(address _shp) external onlyOwner {
      shp = ShpToken(_shp);
    }
    function trustee() public view returns (address) {
      return trustee;
    }
}

// dropped 1 malformed fragment(s) from the model output
