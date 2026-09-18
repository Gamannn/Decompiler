pragma solidity ^0.4.18;

contract ShpToken is StandardToken, SafeMath {

    string public constant name = "ShapeShift";
    string public constant symbol = "SHP";
    uint public constant decimals = 18;
    address public minter;

    event Mint(address indexed to, uint value);

    modifier onlyMinter {
        require(msg.sender == minter);
        _;
    }

    function ShpToken(address _minter) public {
        minter = _minter;
    }

    function mint(address _to, uint _value) public onlyMinter returns (bool success) {
        balances[_to] = add(balances[_to], _value);
        totalSupply = add(totalSupply, _value);
        Mint(_to, _value);
        return true;
    }
}

contract ShapeShiftICO {
    address public owner;
    address public newOwner;
    ShpToken public shp;
    address public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    uint public founderTokenCount;
    uint public reserveTokenCount;
    uint public shpExchangeRate;
    bool public closed = false;
    bool public paused = false;
    bool public allowTransfer = false;
    mapping (address => bool) public approvedAddresses;
    uint public etherPaid;
    uint public totalContributions;
    uint public minPresaleContributionEther;
    uint public maxPresaleContributionEther;
    uint public minDiscountEther;
    uint public firstTierDiscountUpperLimitEther;
    uint public secondTierDiscountUpperLimitEther;
    uint public thirdTierDiscountUpperLimitEther;
    uint public FOURTH_TIER_DISCOUNT = 28;
    uint public BOUNTY_EXCHANGE_SHARE = 10;
    uint public FOUNDER_EXCHANGE_SHARE = 20;
    uint public RESERVE_EXCHANGE_SHARE = 30;
    uint public CALLER_EXCHANGE_SHARE = 40;
    uint public MAX_GAS_PRICE = 2000000000000000000;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint weiAmount, uint tokens);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
        require(msg.sender == owner);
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
    modifier onlyTrusteeOrOwner() {
        require(msg.sender == trustee || msg.sender == owner);
        _;
    }
    modifier onlyApproved() {
        require(approvedAddresses[msg.sender]);
        _;
    }

    function setAllowTransfer(bool _allowTransfer) external onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint _amount, address _beneficiary) external onlyOwner {
        shp.mint(_beneficiary, _amount);
    }
    function trusteeAddress() public view returns (address) {
        return trustee;
    }
    function pauseContribution() external onlyOwner {
        paused = true;
    }
    function onTransfer(address from, address to, uint value) public constant returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint _shpExchangeRate) public onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address newOwnerAddress, address trusteeAddress) public onlyOwner {
        require(newOwner != address(0));
        require(owner != address(0));
        shp.approve(newOwnerAddress, shp.allowance(owner, newOwnerAddress));
        shp.approve(trusteeAddress, shp.allowance(owner, trusteeAddress));
    }
    function THIRD_TIER_DISCOUNT() public view returns (uint discount) {
        return 20;
    }
    function pegEtherValues(
        uint _minPresaleContribution,
        uint _maxPresaleContribution,
        uint _minDiscount,
        uint _firstTierDiscountUpperLimit,
        uint _secondTierDiscountUpperLimit,
        uint _thirdTierDiscountUpperLimit
    ) public onlyOwner {
        minPresaleContributionEther = _minPresaleContribution;
        maxPresaleContributionEther = _maxPresaleContribution;
        minDiscountEther = _minDiscount;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimit;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimit;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimit;
    }
    function onApprove(address _spender, uint _value, uint _fee) public onlyApproved returns (bool success) {
        return super.approve(_spender, _value);
    }
    function changeOwner(address _newOwner) public onlyOwner {
        if (_newOwner != owner) {
            owner = _newOwner;
        }
    }
    function SECOND_TIER_DISCOUNT() public view returns (uint discount) {
        return 10;
    }
    function resumeContribution () public onlyOwner {
        paused = false;
    }
    function destroyTokens(uint _tokenCount, address _beneficiary) public onlyOwner {
        shp.destroyTokens(_tokenCount, _beneficiary);
    }
    function FIRST_TIER_DISCOUNT() public pure returns (uint discount) {
        return 5;
    }
    function closeSale() external onlyOwner {
        closed = true;
        Pause();
    }
    function approvedAddresses(address _addr) public view returns (bool) {
        return approvedAddresses[_addr];
    }
    function proxyPayment(address ) public payable returns (bool) {
        return true;
    }
    function setShp(address _shp) public onlyOwner {
        shp = ShpToken(_shp);
    }
}
