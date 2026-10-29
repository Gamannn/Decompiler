pragma solidity ^0.4.11;

contract ShpToken is StandardToken, SafeMath {

    string public constant name = "ShapeShift";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));

    address public minter;

    event Mint(address indexed to, uint256 amount);

    modifier onlyMinter { if (msg.sender != minter) throw; _ }

    function ShpToken() {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        minter = msg.sender;
    }

    function mint(address _to, uint256 _amount) onlyMinter returns (bool success) {
        require(_to != 0);
        require(_amount > 0);

        totalSupply = safeAdd(totalSupply, _amount);
        balances[_to] = safeAdd(balances[_to], _amount);

        Mint(_to, _amount);
        return true;
    }
}

contract ShapeShiftPreSale {
    address public owner;
    address public newOwner;
    address public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    ShpToken public shp;
    address public trusteeAddress;
    uint256 public founderTokenCount;
    uint256 public reserveTokenCount;
    uint256 public shpExchangeRate;
    bool public closed;
    bool public paused;
    bool public allowTransfer;
    mapping (address => bool) public approvedAddresses;
    uint256 public etherPaid;
    uint256 public totalContributions;
    uint256 public minPresaleContributionEther;
    uint256 public maxPresaleContributionEther;
    uint256 public minDiscountEther;
    uint256 public constant FOURTH_TIER_DISCOUNT = 30;
    uint256 public constant THIRD_TIER_DISCOUNT = 20;
    uint256 public constant SECOND_TIER_DISCOUNT = 10;
    uint256 public constant FIRST_TIER_DISCOUNT = 5;
    uint256 public constant BOUNTY_EXCHANGE_SHARE = 10;
    uint256 public constant FOUNDER_EXCHANGE_SHARE = 20;
    uint256 public constant RESERVE_EXCHANGE_SHARE = 30;
    uint256 public constant CALLER_EXCHANGE_SHARE = 40;
    uint256 public firstTierDiscountUpperLimitEther;
    uint256 public secondTierDiscountUpperLimitEther;
    uint256 public thirdTierDiscountUpperLimitEther;
    uint256 public minDiscountEther;
    uint256 public constant MAX_GAS_PRICE = 200 * 1 finney;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    event TokenDestroyed(address indexed burner, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNewOwner() {
      require(msg.sender == newOwner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }
    modifier whenClosed() {
      require(closed);
      _;
    }
    modifier whenNotClosed() {
      require(!closed);
      _;
    }
    modifier whenAllowTransfer() {
      require(allowTransfer);
      _;
    }
    modifier whenNotAllowTransfer() {
      require(!allowTransfer);
      _;
    }
    modifier whenApproved(address _owner, address _spender) {
      require(approvedAddresses[_owner]);
      _;
    }

    function setAllowTransfer(bool _allowTransfer) onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 _tokenCount, address _beneficiary) onlyOwner {
        shp.mint(_beneficiary, _tokenCount);
        TokenMinted(_beneficiary, _tokenCount);
    }
    function TokenMinted(address _beneficiary, uint256 _tokenCount) {
    }
    function pauseContribution() onlyOwner {
        paused = true;
    }
    function onTransfer(address _from, address _to, uint256 _value) whenNotAllowTransfer returns (bool success) {
        return super.onTransfer(_from, _to, _value);
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address newOwner, address _trustee) onlyOwner whenNotClosed {
      require(newOwner != address(0));
      require(_trustee != address(0));
      trustee = _trustee;
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function pegEtherValues(
        uint256 _minPresaleContributionEther,
        uint256 _maxPresaleContributionEther,
        uint256 _minDiscountEther,
        uint256 _firstTierDiscountUpperLimitEther,
        uint256 _secondTierDiscountUpperLimitEther,
        uint256 _thirdTierDiscountUpperLimitEther
    ) onlyOwner {
        minPresaleContributionEther = _minPresaleContributionEther;
        maxPresaleContributionEther = _maxPresaleContributionEther;
        minDiscountEther = _minDiscountEther;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimitEther;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimitEther;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimitEther;
    }
    function onApprove(address _owner, address _spender, uint256 _value) whenNotAllowTransfer returns (bool success) {
        return super.onApprove(_owner, _spender, _value);
    }
    function changeOwner(address _newOwner) onlyOwner {
        if (owner != _newOwner) {
            owner = _newOwner;
        }
    }
    function resumeContribution() onlyOwner {
        paused = false;
    }
    function destroyTokens(uint256 _value, address _burner) onlyOwner {
        shp.destroyTokens(_value, _burner);
    }
    function closeSale() onlyOwner {
      closed = true;
      TokenPurchase(this, this, now, 0);
    }
    function proxyPayment(address _beneficiary) payable whenNotClosed returns (bool success) {
        return true;
    }
    function setShp(address _shp) onlyOwner {
        shp = ShpToken(_shp);
    }
}

