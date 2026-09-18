pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ShpPreSale {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    ShpToken public shp;
    address public trustee;
    address public bountyAddress;
    address public etherEscrowAddress;
    uint public shpExchangeRate;
    uint public founderTokenCount;
    uint public reserveTokenCount;
    uint public etherPaid;
    uint public minPresaleContributionEther;
    uint public maxPresaleContributionEther;
    uint public minDiscountEther;
    uint public firstTierDiscountUpperLimitEther;
    uint public secondTierDiscountUpperLimitEther;
    uint public thirdTierDiscountUpperLimitEther;
    uint public fourthTierDiscount;
    uint public constant BOUNTY_EXCHANGE_SHARE = 10;
    uint public constant CALLER_EXCHANGE_SHARE = 28;
    uint public constant FOUNDER_EXCHANGE_SHARE = 14;
    uint public constant RESERVE_EXCHANGE_SHARE = 14;
    uint public constant FIRST_TIER_DISCOUNT = 5;
    uint public constant SECOND_TIER_DISCOUNT = 10;
    uint public constant THIRD_TIER_DISCOUNT = 14;
    uint public constant FOURTH_TIER_DISCOUNT = 18;
    uint public constant MAX_GAS_PRICE = 48 * 10**10;
    bool public closed;
    bool public paused;
    bool public allowTransfer;
    mapping (address => bool) public approvedAddresses;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenMinted(address indexed to, uint amount);
    event EtherReceived(address indexed from, uint amount);
    event ContributionClosed();
    event SaleResumed();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNewOwner() {
      require(msg.sender == newOwner);
      _;
    }
    modifier onlyTrustee() {
      require(msg.sender == trustee);
      _;
    }
    modifier onlyBountyAddress() {
      require(msg.sender == bountyAddress);
      _;
    }
    modifier onlyEtherEscrowAddress() {
      require(msg.sender == etherEscrowAddress);
      _;
    }
    modifier onlyApproved() {
      require(approvedAddresses[msg.sender]);
      _;
    }
    modifier onlyUnpaused() {
      require(!paused);
      _;
    }
    modifier onlyClosed() {
      require(closed);
      _;
    }
    modifier onlyActive() {
      require(!closed);
      _;
    }
    modifier onlyWhenNotPausedOrClosed() {
      require(!paused && !closed);
      _;
    }
    modifier onlyWhenPausedOrClosed() {
      require(paused || closed);
      _;
    }
    modifier onlyWhenAllowTransferIsFalse() {
      require(!allowTransfer);
      _;
    }
    modifier onlyWhenAllowTransferIsTrue() {
      require(allowTransfer);
      _;
    }

    function setAllowTransfer(bool _allowTransfer) external onlyOwner {
      allowTransfer = _allowTransfer;
    }
    function mintTokens(uint amount, address beneficiary) external onlyOwner {
      shp.mint(beneficiary, amount.mul(shpExchangeRate));
      emit TokenMinted(beneficiary, amount);
    }
    function totalContributions() public view returns (uint) {
      return etherPaid;
    }
    function trusteeAddress() public view returns (address) {
      return trustee;
    }
    function pauseContribution() external onlyOwner {
      paused = true;
    }
    function onTransfer(address from, address to, uint value) public returns (bool) {
      return true;
    }
    function setShpExchangeRate(uint rate) external onlyOwner {
      shpExchangeRate = rate;
    }
    function transferOwnership(address _newOwner, address _trustee) public onlyOwner onlyClosed {
      require(_newOwner != address(0));
      require(_trustee != address(0));

      newOwner = _newOwner;
      trustee = _trustee;
    }
    function pegEtherValues(
      uint _founderTokenCount,
      uint _reserveTokenCount,
      uint _minPresaleContributionEther,
      uint _maxPresaleContributionEther,
      uint _minDiscountEther,
      uint _firstTierDiscountUpperLimitEther,
      uint _secondTierDiscountUpperLimitEther,
      uint _thirdTierDiscountUpperLimitEther,
      uint _fourthTierDiscount
    ) onlyOwner public {

      founderTokenCount = _founderTokenCount;
      reserveTokenCount = _reserveTokenCount;
      minPresaleContributionEther = _minPresaleContributionEther;
      maxPresaleContributionEther = _maxPresaleContributionEther;
      minDiscountEther = _minDiscountEther;
      firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimitEther;
      secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimitEther;
      thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimitEther;
      fourthTierDiscount = _fourthTierDiscount;
    }
    function onApprove(address _from, address _to, uint _value) public returns (bool) {
      return true;
    }
    function changeOwner(address _newOwner) external onlyOwner {
      if (_newOwner != owner) {
        newOwner = _newOwner;
      }
    }
    function resumeContribution() external onlyOwner {
      paused = false;
    }
    function destroyTokens(uint amount, address beneficiary) onlyOwner public {
      shp.destroy(beneficiary, amount.mul(shpExchangeRate));
    }
    function closeSale() external onlyOwner {
      closed = true;
      emit ContributionClosed();
    }
    function proxyPayment(address) payable public returns (bool) {
      return true;
    }
    function setShp(address _shp) external onlyOwner {
      shp = ShpToken(_shp);
    }
}
