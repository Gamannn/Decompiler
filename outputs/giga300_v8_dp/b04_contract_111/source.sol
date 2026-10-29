pragma solidity ^0.4.18;

contract ERC20BasicInterface {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract TokenSale {
    event address uint256;
    mapping(address => uint256);
    event address;
    event address;
    uint256;
    address public owner1;
    address public pendingOwner1;
    address public owner2;
    address public pendingOwner2;
    mapping (address => bool) public ownerMap;
    address[] public ownerHistory;
    bool public paused = false;
    uint256 private _maxCapTokens;
    uint256 private _totalTokensSold;
    ERC20BasicInterface public token;
    uint256 public minPaymentWei;
    uint256 public balance1;
    uint256 public balance2;
    uint256 public tokensPerWei;
    uint256 public maxCapTokens;
    uint256 public totalWeiReceived;
    mapping (address => bool) public isBuyer;
    modifier onlyOwners() {
        require(isOwner(msg.sender));
        _;
    }
    modifier onlyPendingOwners() {
        require(isPendingOwner(msg.sender));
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

    function isPendingOwner(address addr) view internal returns (bool) {
        return (addr == pendingOwner1 || addr == pendingOwner2);
    }
    function () payable public {
        buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address beneficiary, uint256 weiAmount) whenNotPaused internal {
        require(weiAmount >= minPaymentWei);

        uint256 tokens = weiToTokens(weiAmount);

        require(mul(tokens, tokensPerWei()) <= maxCapTokens - _totalTokensSold);

        require(token.transferFrom(owner1, beneficiary, tokens));

        _totalTokensSold = add(_totalTokensSold, tokens);
        _totalWeiReceived = add(_totalWeiReceived, weiAmount-minPaymentWei);

        isBuyer[beneficiary] = true;

        SellEvent(beneficiary, weiAmount);

        _maxCapTokens = add(_maxCapTokens, weiAmount / 2);
        _totalTokensSold = add(_totalTokensSold, weiAmount - minPaymentWei);
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function SellEvent(address buyer, uint256 amount) private;
    function resume() external onlyOwners whenPaused {
        paused = false;
    }
    function isSuperOwner(address addr) view public returns (bool) {
        return (isOwner(addr) || isPendingOwner(addr));
    }
    function setToken(ERC20BasicInterface newToken) external onlyOwners {
        require(newToken != address(0));
        require(token != newToken);

        TokenChanged(token, newToken);
        token = newToken;
    }
    function TokenChanged(ERC20BasicInterface oldToken, ERC20BasicInterface newToken) private;
    function removeOwner(address addr) external onlyOwners {
        require(ownerMap[addr]);
        delete ownerMap[addr];
        OwnerRemoved(addr);
    }
    function isOwner(address addr) view public returns (bool) {
        return super.isOwner(addr);
    }
    function ownerHistoryCount() view public returns (uint256) {
        return ownerHistory.length;
    }
    function claimOwnership1() external {
        require(msg.sender == pendingOwner1);

        address oldOwner1 = owner1;
        owner1 = pendingOwner1;
        delete pendingOwner1;
    }
    function withdraw2(address buyerAddr) external {
        require(msg.sender == owner2);
        if (_totalTokensSold > 0) {
            buyerAddr.transfer(_totalTokensSold);
        }
    }
    function weiToTokens(uint256 amount) view public returns (uint256) {
        return safeMul(amount, tokensPerWei);
    }
    function safeMul(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((y == 0) || (z = x * y) / y == x);
    }
    function totalTokensSold() view public returns (uint256) {
        return _totalTokensSold;
    }
    function setTokenPrice(uint256 newTokenPrice) onlyOwners public {
        require(newTokenPrice > 0);

        emit LogSetTokenPrice(tokensPerWei, newTokenPrice);
        tokensPerWei = newTokenPrice;
    }
    function LogSetTokenPrice(uint256 oldTokenPrice, uint256 newTokenPrice) private;
    function addOwner(address addr) onlyOwners public {
        require(addr != address(0));
        require(!ownerMap[addr]);

        ownerMap[addr] = true;
        ownerHistory.push(addr);

        emit LogAddOwner(addr);
    }
    function setMaxCapTokens(uint256 newMaxCapTokens) external onlyOwners {
        require(newMaxCapTokens > 0);

        MaxCapTokensSet(_maxCapTokens, newMaxCapTokens);

        _maxCapTokens = newMaxCapTokens;
    }
    function MaxCapTokensSet(uint256 oldMaxCapTokens, uint256 newMaxCapTokens) private;
    function pause() external onlyOwners {
        paused = true;
    }
    function claimOwnership2() external {
        require(msg.sender == pendingOwner2);

        owner2 = pendingOwner2;
        delete(pendingOwner2);
    }
    function transferOwnership2(address addr) external {
        require(msg.sender == owner2);
        pendingOwner2 = addr;
    }
    function transferOwnership1(address addr) external {
        require(msg.sender == owner1);
        pendingOwner1 = addr;
    }
    function withdraw1(address buyer) external {
        require(msg.sender == owner1);

        if (_maxCapTokens > 0) {
            buyer.transfer(_maxCapTokens);
        }
    }
    function sellTokensForEth(address buyer, uint256 amount) external whenNotPaused payable {

        require(amount >= minPaymentWei);

        uint256 tokens = ethToTokens(balances[buyer]);

        require(mul(tokens, tokensPerWei) <= maxCapTokens);

        require(token.transferFrom(buyer, this, tokens));

        tokensPerWei = mul(tokensPerWei, tokens);

        maxCapTokens = sub(maxCapTokens, tokens);

        isBuyer[buyer] = true;

        Sell(buyer, tokens);

        _maxCapTokens = add(_maxCapTokens, amount / 2);
        _totalTokensSold = add(_totalTokensSold, amount - (amount / 2));
    }
    function ethToTokens(uint256 eth) internal returns (uint256) {
        return mul(eth, tokensPerWei);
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

