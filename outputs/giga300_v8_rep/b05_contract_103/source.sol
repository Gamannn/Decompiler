pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);

}

contract Exchange {
    uint256 public priceInWei;
    address public creator;
    Token public tokenExchanged;
    ExchangeState public exchangeState;
    uint256 public multiplier;
    bool public drainEther;
    bool public drainTokens;
    enum ExchangeState { STOPPED, RUNNING }
    event LogExchangeStarted();
    event LogExchangeStopped();
    modifier onlyCreator() {
        require(msg.sender == creator);
        _;
    }
    modifier isRunning() {
        require(exchangeState == ExchangeState.RUNNING);
        _;
    }

    function startExchange() external onlyCreator returns (bool success) {
        exchangeState = ExchangeState.RUNNING;
        return true;
    }
    function safeDiv(uint256 x, uint256 y) pure public returns (uint256 z) {
        if (y > x) revert();
        if (x == 0) return 0;
        z = x / y;
        if (x != y * z + x % y) revert();
    }
    function setTokenPriceInWei(uint256 newPriceInWei) external onlyCreator isRunning returns (bool success) {
        priceInWei = newPriceInWei;
        return true;
    }
    function safeMul(uint256 x, uint256 y) pure public returns (uint256 z) {
        if (x == 0) return 0;
        z = x * y;
        if (x != z / y) revert();
    }
    function stopExchange() external onlyCreator returns (bool success) {
        exchangeState = ExchangeState.STOPPED;
        return true;
    }
    function removeContract() external onlyCreator {
        require(exchangeState == ExchangeState.STOPPED);
        selfdestruct(msg.sender);
    }
    function () payable isRunning external {
        uint256 tokensToMint = safeMul(msg.value, multiplier);
        uint256 amount = safeDiv(tokensToMint, priceInWei);
        if (tokenExchanged.balanceOf(this) >= amount) {
            tokenExchanged.transfer(msg.sender, amount);
            LogTokenPurchase(msg.sender, amount);
        } else {
            LogTokenPurchaseFailed(msg.sender, amount);
            revert();
        }
    }
    function LogTokenPurchase(address indexed buyer, uint256 amount);
    function LogTokenPurchaseFailed(address indexed buyer, uint256 amount);
}

