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

contract WanPort {
    using SafeMath for uint256;
    address public walletAddress;
    uint256 public totalSupply;
    uint256 public soldAmount;
    uint256 public reservedAmount;
    uint256 public reservedAmountForPresale;
    uint256 public reservedAmountForMiners;
    uint256 public reservedAmountForFoundation;
    uint256 public reservedAmountForDevTeam;
    bool public halted = false;
    mapping(address => uint256) public earlyUserQuotas;
    mapping(address => uint256) public fullWhiteList;
    uint256 public openSoldTokens;
    address public wanToken;
    uint256 public constant WAN_TOTAL_SUPPLY = 1000000000000000000000000000;
    uint256 public constant MAX_OPEN_SOLD = 100000000000000000000000000;
    uint256 public constant OPEN_SALE_STAKE = 50000000000000000000000000;
    uint256 public constant MINERS_STAKE = 10000000000000000000000000;
    uint256 public constant FOUNDATION_STAKE = 19000000000000000000000000;
    uint256 public constant DEV_TEAM_STAKE = 20000000000000000000000000;
    uint256 public constant DIVISOR_STAKE = 1000;
    uint256 public constant PRESALE_RESERVERED_AMOUNT = 100000000000000000000000000;
    uint256 public constant PRESALE_HOLDER = 0x577C25A81FA2401C5246F4A7D5EBAFFA4B00AA;
    uint256 public constant MINERS_HOLDER = 0xF870D11EA43AA1C4C715C61DC045E32D232787;
    uint256 public constant FOUNDATION_HOLDER = 0xDB4023B32008C45E62ADD57DE256A9399752D4;
    uint256 public constant DEV_TEAM_HOLDER = 0x1CDC69B1EB8BCCE29311C01092BDCC92F8F8F;
    uint256 public constant PRICE_RATE_FIRST = 900;
    uint256 public constant PRICE_RATE_SECOND = 750;
    uint256 public constant PRICE_RATE_LAST = 750;
    uint256 public constant EARLY_CONTRIBUTION_DURATION = 1 weeks;
    uint256 public constant MAX_CONTRIBUTION_DURATION = 1 months;
    uint256 public startTime;
    uint256 public endTime;
    uint256 public priceRate;
    uint256 public normalBuyLimit;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier canOnlyBeCalledByOwner(){
        require(msg.sender == owner);
        _;
    }
    modifier whenNotPaused() {
      require(!halted);
      _;
    }
    modifier whenPaused() {
      require(halted);
      _;
    }

    function setEarlyWhitelistQuotas(address[] _addresses, uint256 _reservedAmount, uint256 _soldAmount) external canOnlyBeCalledByOwner{
        require(now < startTime);

        for (uint i = 0; i < _addresses.length; i++) {
            earlyUserQuotas[_addresses[i]] = _reservedAmount;
            fullWhiteList[_addresses[i]] = _soldAmount;
        }
    }
    function setNormalBuyLimit(uint256 _normalBuyLimit) external{
        require(wanToken != address(0));
        require(msg.sender == owner);
        require(now < endTime);

        normalBuyLimit = _normalBuyLimit;
    }
    function saleNotEnd() public view returns(bool){
        return now < endTime && openSoldTokens < soldAmount;
    }
    function halt() external canOnlyBeCalledByOwner {
        halted = true;
    }
    function unHalt() external canOnlyBeCalledByOwner{
        halted = false;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function wanport() public view returns (address){
        return wanToken;
    }
    function setLaterWhiteList(address[] _addresses, uint256 _amount) external canOnlyBeCalledByOwner{
        require(now < endTime);
        require(saleNotEnd());
        for (uint i = 0; i < _addresses.length; i++) {
            fullWhiteList[_addresses[i]] = _amount;
        }
    }
    function owner() public view returns (address) {
        return super.owner();
    }
    function changeOwner(address _newOwner) external canOnlyBeCalledByOwner{
        owner = _newOwner;
    }
    function newOwner() public view returns (address){
        return walletAddress;
    }
    function buyWanCoin(address _beneficiary) external payable whenNotPaused returns(bool){
        require(wanToken != address(0));
        require(openSoldTokens < MAX_OPEN_SOLD);
        require(now < reservedAmountForPresale);
        require(now < endTime);

        require(_beneficiary != address(0));
        require(msg.value >= 0.1 ether);

        require(!isContract(_beneficiary));

        if(now < reservedAmountForMiners || now < reservedAmountForPresale){
            earlyContribution(_beneficiary);
        }else{
            laterContribution(_beneficiary);
        }

        return true;
    }
    function isContract(address _addr) view internal returns (bool) {
        uint size;
        assembly { size := extcodesize(_addr) }
        return size > 0;
    }
    function earlyContribution(address _beneficiary) internal{

        uint256 quota = earlyUserQuotas[_beneficiary];
        require(quota > 0);

        uint256 weiAmount = msg.value;
        uint256 tokens = weiAmount.mul(quota).div(1000);
        earlyUserQuotas[_beneficiary] -= quota;

        _processPurchase(_beneficiary, weiAmount, tokens);
    }
    function laterContribution(address _beneficiary) internal{

        uint256 quota = fullWhiteList[_beneficiary];
        require(quota > 0);

        uint256 tokens = quota.mul(WAN_TOTAL_SUPPLY).div(MAX_OPEN_SOLD);
        fullWhiteList[_beneficiary] = 0;

        _processPurchase(_beneficiary, msg.value, tokens);
    }
    function _processPurchase(address _beneficiary, uint256 _weiAmount, uint256 _tokens) internal {

        require(tokensAvailable(_tokens));

        uint256 weiRaised = _weiAmount;

        uint256 tokenPrice = priceRate;

        uint256 bonus = _calculateBonus(tokenPrice, _weiAmount);

        uint256 bonusWeiAmount = _weiAmount.add(bonus);

        uint256 bonusTokens = _tokens.mul(bonus).div(DIVISOR_STAKE);

        _updatePurchasingState(_beneficiary, weiRaised, _tokens);

        _forwardFunds(bonusWeiAmount);

        _postProcessPurchase(_beneficiary, bonusTokens);
    }
    function tokensAvailable(uint256 _tokens) view internal returns(bool){

        uint256 tokensLeft = openSoldTokens.sub(_tokens);

        return tokensLeft > 0;
    }
    function _calculateBonus(uint256 _tokenPrice, uint256 _weiAmount) internal view returns(uint256) {
        uint256 bonus = 0;

        if (_weiAmount >= 0.1 ether && _weiAmount < 1 ether) {
            bonus = _tokenPrice.mul(PRICE_RATE_FIRST).sub(_tokenPrice);
        } else if (_weiAmount >= 1 ether && _weiAmount < 10 ether) {
            bonus = _tokenPrice.mul(PRICE_RATE_SECOND).sub(_tokenPrice);
        } else if (_weiAmount >= 10 ether) {
            bonus = _tokenPrice.mul(PRICE_RATE_LAST).sub(_tokenPrice);
        }

        return bonus;
    }
    function _updatePurchasingState(address _beneficiary, uint256 _weiAmount, uint256 _tokens) internal {

        soldAmount += _tokens;

        openSoldTokens -= _tokens;

        walletAddress.transfer(_weiAmount);
    }
    function _forwardFunds(uint256 _bonusWeiAmount) internal {
        walletAddress.transfer(_bonusWeiAmount);
    }
    function _postProcessPurchase(address _beneficiary, uint256 _bonusTokens) internal {
        mint(_beneficiary, _bonusTokens);
    }
    function mint(address _to, uint256 _amount) internal returns (bool) {
        require(_to != address(0));
        require(_amount > 0);

        balanceOf[_to] = balanceOf[_to].add(_amount);
        totalSupply = totalSupply.add(_amount);
        emit Transfer(0, _to, _amount);
        return true;
    }
    function claimTokens(address token) external whenNotSaleOpen {
        ERC20Interface erc20token = ERC20Interface(token);
        uint256 balance = erc20token.balanceOf(this);
        erc20token.transfer(owner, balance);
    }
    function whenNotSaleOpen() view internal {
        require(now > endTime || soldAmount >= WAN_TOTAL_SUPPLY);
    }
    function changeWalletAddress(address _walletAddress) external canOnlyBeCalledByOwner{
        walletAddress = _walletAddress;
    }
    function earlyReserveBeginTime() public view returns(uint256){
        return startTime;
    }
}

