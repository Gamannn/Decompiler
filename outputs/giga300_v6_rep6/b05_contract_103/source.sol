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
            LogEtherDrained(this.balance);
            return true;
        } else {
            return false;
        }
    }
    function startExchange() public onlyCreator returns(bool success){
        exchangeState = ExchangeState.RUNNING;
        return true;
    }
    function tokenExchanged() public view returns (uint256) {
        return tokenContract.balanceOf(this);
    }
    function safeDiv(uint a, uint b) public pure returns (uint c) {
        require(b > 0);
        c = a / b;
        require(a == b * c + a % b);
    }
    function setTokenPriceInWei(uint256 newPriceInWei) public onlyCreator returns(bool success) {
        require(exchangeState == ExchangeState.STOPPED);
        priceInWei = newPriceInWei;
        return true;
    }
    function safeMul(uint a, uint b) public pure returns (uint) {
        uint c = a * b;
        require(a == 0 || c / a == b);
        return c;
    }
    function stopExchange() public onlyCreator returns(bool success){
        exchangeState = ExchangeState.STOPPED;
        return true;
    }
    function drainTokens() public onlyCreator returns(bool success) {
        require(exchangeState != ExchangeState.RUNNING);
        if(tokenContract.transfer(creator, tokenContract.balanceOf(this))) {
            LogTokenPurchase(creator, this.balance, 0);
            return true;
        } else {
            return false;
        }
    }
    function removeContract() public onlyCreator {
        require(exchangeState == ExchangeState.STOPPED);
        selfdestruct(creator);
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

