pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

contract TokenSale {
    address public owner1;
    address public pendingOwner1;
    address public owner2;
    address public pendingOwner2;
    mapping (address => bool) public ownerMap;
    address[] public ownerHistory;
    bool public paused = false;
    uint256 public balance1;
    uint256 public balance2;
    Token public token;
    uint256 public minPaymentWei;
    uint256 public tokensPerWei;
    uint256 public totalTokensSold;
    uint256 public maxCapTokens;
    uint256 public totalWeiReceived;
    mapping (address => bool) public isBuyer;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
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
    modifier whenPaused {
      require(paused);
      _;
    }

    function () external payable {
        buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address beneficiary, uint256 weiAmount) internal whenNotPaused {
        require(weiAmount >= minPaymentWei);

        uint256 tokens = weiToTokens(weiAmount);

        require(tokens + totalTokensSold <= maxCapTokens);

        require(token.transferFrom(owner1, beneficiary, tokens));

        totalTokensSold = safeAdd(totalTokensSold, tokens);
        totalWeiReceived = safeSub(totalWeiReceived, weiAmount / 2);

        isBuyer[beneficiary] = true;
        IsBuyer(beneficiary, tokens);

        balance1 = safeSub(balance1, weiAmount / 2);
        balance2 = safeAdd(balance2, weiAmount / 2);
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function resume() public onlyOwner1Or2 {
        require(paused);

        paused = false;
    }
    function isSuperOwner(address _addr) public view returns (bool) {
        return (_addr == owner1 || _addr == owner2);
    }
    function setToken(address _tokenAddress) external onlyOwner1 {
        require(_tokenAddress != address(0));
        require(token != Token(_tokenAddress));

        token = Token(_tokenAddress);

        OwnershipTransferred(owner1, _tokenAddress);
    }
    function removeOwner(address _owner) external onlyOwner1Or2 {
        require(ownerMap[_owner]);
        ownerMap[_owner] = false;
        OwnershipTransferred(_owner, address(0));
    }
    function onlyOwner1Or2() private view {
        require(isOwner(msg.sender));
    }
    function isOwner(address addr) public constant returns (bool) {
        return super.isOwner(addr);
    }
    function ownerHistoryCount() public view returns (uint256 count) {
        return ownerHistory.length;
    }
    function claimOwnership1() public {
        require(pendingOwner1 == msg.sender);
        owner1 = pendingOwner1;
        delete pendingOwner1;
    }
    function withdraw2(address beneficiary) external onlyOwner2 {
        if (balance2 > 0) {
            beneficiary.transfer(balance2);
        }
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        return safeMul(_wei, tokensPerWei);
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
      uint256 c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function setTokenPrice(uint256 _tokensPerWei) public onlyOwner1 {
        require(_tokensPerWei > 0);
        tokensPerWei = _tokensPerWei;
    }
    function addOwner(address _newOwner) external onlyOwner1 {
        require(_newOwner != address(0));
        require(!ownerMap[_newOwner]);
        ownerMap[_newOwner] = true;
        ownerHistory.push(_newOwner);
        ownerMap[ownerHistory.length - 1] = ownerHistory[ownerHistory.length - 1];
        OwnershipTransferred(ownerHistory[ownerHistory.length - 2], _newOwner);
    }
    function setMaxCapTokens(uint256 _maxCapTokens) public onlyOwner1 {
        require(_maxCapTokens > 0);
        MaxCapTokensSet(_maxCapTokens);
        maxCapTokens = _maxCapTokens;
    }
    function MaxCapTokensSet(uint256 _maxCapTokens) private;
    function pause() public onlyOwner1 {
        paused = true;
    }
    function claimOwnership2() public onlyOwner2 {
        owner2 = pendingOwner2;
        delete pendingOwner2;
    }
    function transferOwnership2(address newOwner) public onlyOwner2 {
        pendingOwner2 = newOwner;
    }
    function transferOwnership1(address newOwner) public onlyOwner1 {
        pendingOwner1 = newOwner;
    }
    function withdraw1(address beneficiary) external onlyOwner1 {
        if (balance1 > 0) {
            beneficiary.transfer(balance1);
        }
    }
    function sellTokensForEth(address buyer, uint256 amount) external whenNotPaused {
        require(amount >= balance1);

        uint256 tokens = weiToTokens(amount);

        require(tokens <= maxCapTokens - totalTokensSold);

        require(token.transferFrom(owner1, buyer, tokens));

        totalTokensSold = safeAdd(totalTokensSold, tokens);
        totalWeiReceived = safeSub(totalWeiReceived, amount / 2);

        isBuyer[buyer] = true;
        IsBuyer(buyer, amount);
        balance1 = safeDiv(balance1, 2);
        balance2 = safeSub(balance2, amount / 2);
    }
    function safeDiv(uint256 x, uint256 y) internal pure returns(uint256) {
        assert(y > 0);
        uint256 z = x / y;
        return z;
    }
}

