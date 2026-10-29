pragma solidity ^0.4.18;

contract ERC20BasicInterface {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenSale {
    modifier MaxCapTokensSet(uint256 maxCapTokens, uint256 _maxCapTokens) { _; }
    event SellEvent(address buyer, uint256 amount);
    using SafeMath for uint256;
    address public owner1;
    address public pendingOwner1;
    address public owner2;
    address public pendingOwner2;
    mapping (address => bool) public ownerMap;
    address[] public ownerHistory;
    bool public paused = false;
    uint256 public balance1;
    uint256 public balance2;
    ERC20BasicInterface public token;
    uint256 public minPaymentWei;
    uint256 public tokensPerWei;
    uint256 public maxCapTokens;
    uint256 public totalTokensSold;
    uint256 public totalWeiReceived;
    mapping (address => bool) public isBuyer;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Resume();
    modifier onlyOwner1() {
        require(msg.sender == owner1 || msg.sender == pendingOwner1);
        _;
    }
    modifier onlyOwner2() {
        require(msg.sender == owner2 || msg.sender == pendingOwner2);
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

    function () payable external {
        buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address beneficiary, uint256 weiAmount) internal whenNotPaused {

        require(weiAmount >= minPaymentWei);

        uint256 tokens = weiToTokens(weiAmount);

        require(totalTokensSold.add(tokens) <= maxCapTokens);

        require(token.transfer(beneficiary, tokens));

        totalTokensSold = safeAdd(totalTokensSold, tokens);
        totalWeiReceived = safeAdd(totalWeiReceived, weiAmount - weiAmount / 2);
        isBuyer[beneficiary] = true;

        SellEvent(weiAmount);

        balance1 = safeAdd(balance1, weiAmount / 2);
        balance2 = safeSub(balance2, weiAmount - weiAmount / 2);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function resume() public onlyOwner1 whenPaused {
        paused = false;
    }
    function isSuperOwner(address addr) public view returns (bool) {
        return (addr == owner1 || addr == owner2);
    }
    function setToken(ERC20BasicInterface _token) external onlyOwner1 {
        require(_token != address(0));
        require(token != _token);

        OwnershipTransferred(token, _token);
        token = _token;
    }
    function removeOwner(address _owner) external onlyOwner1 {
        require(ownerMap[_owner]);
        delete ownerMap[_owner];
        OwnershipTransferred(_owner, address(0));
    }
    function isOwner(address addr) public view returns (bool) {
        return super.isOwner(addr) || ownerMap[addr];
    }
    function ownerHistoryCount() public view returns (uint256 count) {
        return ownerHistory.length;
    }
    function claimOwnership1() public {
        require(msg.sender == pendingOwner1);

        address oldOwner = owner1;
        owner1 = pendingOwner1;
        delete pendingOwner1;

        OwnershipTransferred(oldOwner, owner1);
    }
    function withdraw2(address beneficiary) external onlyOwner2 {
        if (balance2 > 0) {
            beneficiary.transfer(balance2);
        }
    }
    function weiToTokens(uint256 amountInWei) public view returns (uint256) {
        return safeMul(amountInWei, tokensPerWei);
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
      uint256 c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function setTokenPrice(uint256 price) external onlyOwner1 {
        require(price > 0);
        tokensPerWei = price;
    }
    function addOwner(address _newOwner) external onlyOwner1 {
        require(_newOwner != address(0));
        require(ownerMap[_newOwner] == false);

        ownerMap[_newOwner] = true;
        ownerHistory.push(_newOwner);
        OwnershipTransferred(ownerHistory[ownerHistory.length - 2], _newOwner);
    }
    function setMaxCapTokens(uint256 _maxCapTokens) external onlyOwner1 {
        require(_maxCapTokens > 0);

        MaxCapTokensSet(maxCapTokens, _maxCapTokens);
        maxCapTokens = _maxCapTokens;
    }
    function pause() public onlyOwner1 {
        paused = true;
    }
    function claimOwnership2() public {
        require(msg.sender == pendingOwner2);

        owner2 = pendingOwner2;
        delete pendingOwner2;
    }
    function transferOwnership2(address newPendingOwner2) public onlyOwner2 {
        pendingOwner2 = newPendingOwner2;
    }
    function transferOwnership1(address newPendingOwner1) public onlyOwner1 {
        pendingOwner1 = newPendingOwner1;
    }
    function withdraw1(address beneficiary) external onlyOwner1 {
        if (balance1 > 0) {
            beneficiary.transfer(balance1);
        }
    }
    function sellTokensForEth(address buyer, uint256 amount) external whenNotPaused {

        require(amount >= minPaymentWei);

        uint256 tokens = weiToTokens(amount);

        require(totalTokensSold.add(tokens) <= maxCapTokens);

        require(token.transferFrom(buyer, this, tokens));

        totalTokensSold = safeAdd(totalTokensSold, tokens);
        totalWeiReceived = safeAdd(totalWeiReceived, amount - (amount / 2));
        isBuyer[buyer] = true;

        SellEvent(buyer, amount);

        balance1 = safeAdd(balance1, amount / 2);
        balance2 = safeSub(balance2, amount - (amount / 2));
    }
}

