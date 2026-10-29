pragma solidity ^0.4.18;

contract TokenExchange {
    uint256 exchangeRate;
    uint256 reserveRatio;
    address owner;
    ERC20Interface tokenContract;
    event BuyEvent(address buyer, uint256 ethAmount, uint256 tokenAmount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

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

contract ERC20Interface {


    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function receiveApproval(address from, uint256 tokens, address tokenAddress, bytes extraData) public onlyOwner {
        uint256 amount = calculateTokenBuy(tokens, tokenAddress.balance);

        tokenContract.transferFrom(from, this, tokens);

        if (!from.send(amount)) throw;
    }
    function calculateTokenSell(uint256 amountInWei) public view returns (uint256) {
        uint256 tokenBalance = tokenContract.balanceOf(this);

        return SafeMath.div(SafeMath.mul(tokenBalance, SafeMath.sub(exchangeRate, SafeMath.div(amountInWei, tokenBalance))), exchangeRate);
    }
    function buyTokens() payable public {

        uint256 ethAmount = msg.value;
        uint256 tokenAmount = calculateTokenBuy(ethAmount, this.balance - ethAmount);

        tokenContract.transfer(msg.sender, tokenAmount);
    }
    function calculateTokenBuySimple(uint256 ethAmount) public view returns (uint256) {
        return calculateTokenBuy(ethAmount, this.balance);
    }
    function () public payable {}
    function getBalance() public view returns (uint256) {
        return this.balance;
    }
    function calculateTrade(uint256 amountIn, uint256 reserveIn, uint256 reserveOut) public view returns (uint256) {
        uint256 amountOut = SafeMath.div(SafeMath.mul(reserveOut, amountIn), SafeMath.add(reserveIn, amountIn));
        return amountOut;
    }
    function getTokenBalance() public view returns (uint256) {
        return tokenContract.balanceOf(this);
    }
    function calculateTokenBuy(uint256 ethAmount, uint256 contractBalance) public view returns (uint256) {
        uint256 tokenAmount = SafeMath.div(SafeMath.mul(ethAmount, exchangeRate), contractBalance);

        return SafeMath.add(tokenAmount, SafeMath.div(contractBalance, reserveRatio));
    }
}

