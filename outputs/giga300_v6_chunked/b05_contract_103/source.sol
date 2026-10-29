pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);

}

contract EtherToToken {
    uint256 public priceInWei;
    address public creator;
    Token tokenContract;
    ExchangeState public exchangeState;
    uint256 public multiplier;
    enum ExchangeState { STOPPED, RUNNING }
    event LogTokenPurchase(address indexed purchaser, uint256 value, uint256 amount);
    modifier onlyCreator {
        require(msg.sender == creator);
        _;
    }

    function drainEther() public onlyCreator returns(bool) {
        require(exchangeState != ExchangeState.RUNNING);
        if(creator.send(this.balance)) {
            LogDrainEtherEvent(this.balance);
            return true;
        } else {
            return false;
        }
    }
    function LogDrainEtherEvent(uint256 amount) private {
        LogTokenPurchase(creator, amount, 0);
    }
    function setTokenPriceInWei(uint256 newPriceInWei) public onlyCreator returns(bool success) {
        require(exchangeState == ExchangeState.RUNNING);
        priceInWei = newPriceInWei;
        return true;
    }
    function drainTokens() public onlyCreator returns(bool success) {
        require(exchangeState == ExchangeState.STOPPED);
        bool result = tokenContract.transfer(creator, tokenContract.balanceOf(this));
        if(result) {
            LogTokenPurchase(creator, this.balance, tokenContract.balanceOf(this));
            return true;
        } else {
            return false;
        }
    }
    function () payable public {
        require(exchangeState == ExchangeState.RUNNING);
        uint256 weiAmount = msg.value;
        uint256 tokensBought = safeMul(weiAmount, priceInWei);
        tokensBought = safeDiv(tokensBought, multiplier);
        uint256 tokenBalance = tokenContract.balanceOf(this);
        if (tokensBought <= tokenBalance) {
            tokenContract.transfer(msg.sender, tokensBought);
            LogTokenPurchase(msg.sender, weiAmount, tokensBought);
        } else {
            LogTokenPurchase(msg.sender, weiAmount, tokensBought);
            revert();
        }
    }
}

