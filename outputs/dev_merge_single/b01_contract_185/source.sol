pragma solidity ^0.4.11;

contract Token {

    function totalSupply() constant returns (uint256 supply) {}

    function balanceOf(address _owner) constant returns (uint256 balance) {}

    function transfer(address _to, uint256 _value) returns (bool success) {}

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

    function approve(address _spender, uint256 _value) returns (bool success) {}

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

}

contract StandardToken is Token {

    event Approval(address indexed owner, address indexed spender, uint256 value);

    mapping (address => mapping (address => uint256)) allowed;

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        if ((_value != 0) && (allowed[msg.sender][_spender] != 0)) throw;
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

}

contract ShpToken is StandardToken {

    string public constant name = "ShapeShift";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));

    address public minter;

    modifier onlyMinter() {
        require(msg.sender == minter);
        _;
    }

    function ShpToken() {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        minter = msg.sender;
    }

    function mint(address who, uint256 value) onlyMinter returns (bool) {
        assert(totalSupply.add(value) > totalSupply);
        assert(balances[who].add(value) > balances[who]);
        balances[who] = balances[who].add(value);
        totalSupply = totalSupply.add(value);
        Transfer(0x0, who, value);
        return true;
    }
}

contract ShapeShiftPreSale {
    address public owner;
    address public newOwner;
    ShpToken public shp;
    address public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    address public etherReserveAddress;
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
    uint256 public firstTierDiscountUpperLimitEther;
    uint256 public secondTierDiscountUpperLimitEther;
    uint256 public thirdTierDiscountUpperLimitEther;
    uint256 public FOURTH_TIER_DISCOUNT;
    uint256 public THIRD_TIER_DISCOUNT;
    uint256 public SECOND_TIER_DISCOUNT;
    uint256 public FIRST_TIER_DISCOUNT;
    uint256 public BOUNTY_EXCHANGE_SHARE;
    uint256 public CALLER_EXCHANGE_SHARE;
    uint256 public FOUNDER_EXCHANGE_SHARE;
    uint256 public RESERVE_EXCHANGE_SHARE;
    uint256 public MAX_GAS_PRICE;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event ContributionReceived(address indexed contributor, uint256 weiAmount, uint256 shpAmount);
    event TokensDestroyed(uint256 amount);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    modifier whenNotClosed() {
        require(!closed);
        _;
    }
    modifier whenClosed() {
        require(closed);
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
    modifier whenAllowTransfer() {
        require(allowTransfer);
        _;
    }
    modifier whenDisallowTransfer() {
        require(!allowTransfer);
        _;
    }

    function setAllowTransfer(bool _allowTransfer) onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 _amount, address _recipient) onlyOwner {
        shp.mint(_recipient, _amount);
        TokenPurchase(0x0, _recipient, 0, _amount);
    }
    function trusteeAddress() constant returns (address) {
        return trustee;
    }
    function pauseContribution() onlyOwner {
        paused = true;
    }
    function onTransfer(address from, address to, uint256 amount) constant returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) external onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address newOwnerAddress, address trusteeAddress) onlyOwner whenClosed {
        require(newOwnerAddress != address(0));
        require(trusteeAddress != address(0));
        OwnershipTransferred(owner, newOwnerAddress);
        owner = newOwnerAddress;
        trustee = trusteeAddress;
    }
    function pegEtherValues(
        uint256 _minPresaleContribution,
        uint256 _maxPresaleContribution,
        uint256 _minDiscount,
        uint256 _firstTierDiscountUpperLimit,
        uint256 _secondTierDiscountUpperLimit,
        uint256 _thirdTierDiscountUpperLimit
    ) onlyOwner external {
        minPresaleContributionEther = _minPresaleContribution;
        maxPresaleContributionEther = _maxPresaleContribution;
        minDiscountEther = _minDiscount;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimit;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimit;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimit;
    }
    function onApprove(address _owner, address _spender, uint256 _value) constant returns (bool) {
        return allowTransfer;
    }
    function changeOwner(address nextOwner) onlyOwner {
        if (msg.sender == owner) {
            owner = nextOwner;
        }
    }
    function resumeContribution() external onlyOwner {
        paused = false;
    }
    function destroyTokens(uint256 _amount, address _recipient) external onlyOwner {
        shp.destroyTokens(_amount, _recipient);
    }
    function closeSale() onlyOwner {
        closed = true;
        TokenPurchase(this, msg.sender, now, 0);
    }
    function proxyPayment(address _beneficiary) payable whenNotClosed returns (bool) {
        return true;
    }
    function setShp(address _shp) external onlyOwner {
        shp = ShpToken(_shp);
    }
}

