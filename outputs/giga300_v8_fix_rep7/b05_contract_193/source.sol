pragma solidity ^0.4.24;

contract ERC20Interface {
    function totalSupply() public view returns (uint256);
    function balanceOf(address tokenOwner) public view returns (uint256 balance);
    function allowance(address tokenOwner, address spender) public view returns (uint256 remaining);
    function transfer(address to, uint256 tokens) public returns (bool success);
    function approve(address spender, uint256 tokens) public returns (bool success);
    function transferFrom(address from, address to, uint256 tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint256 tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint256 tokens);
}

interface KyberNetworkProxy {
    function getExpectedRate(ERC20 srcToken, ERC20 destToken, uint256 srcAmount) external view returns (uint256 expectedRate, uint256 slippageRate);
    function tradeWithEstimate(ERC20 srcToken, uint256 srcAmount, ERC20 destToken, address payable destAddress, uint256 minConversionRate, bool shouldUnwrapEth, address walletId) external payable;
}

interface UniswapExchange {
    function getEthToTokenInputPrice(uint256 eth_sold) external view returns (uint256 tokens_bought);
    function getTokenToEthInputPrice(uint256 tokens_sold) external view returns (uint256 eth_bought);
    function ethToTokenSwapInput(uint256 min_tokens, uint256 deadline) external payable returns (uint256  tokens_bought);
    function balanceOf(address _owner) external view returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);
    function transferFrom(address _from, address _to, uint256 value) external returns (bool);
    function approve(address _spender, uint256 _value) external returns (bool);
    function addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) external payable returns (uint256);
    function removeLiquidity(uint256 amount, uint256 min_eth, uint256 min_tokens, uint256 deadline) external returns (uint256, uint256);
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract IERC20 is ERC20Interface {

    uint256 constant private MAX_UINT256 =
    0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;

    function maxTransfer() public view returns(uint256);

    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
        public
        returns(bool success);
}

contract Arbitrage {
    using SafeMath for uint256;
    KyberNetworkProxy public proxy;
    UniswapExchange uniswap;
    IERC20 weth;
    string networkName;
    address owner;

    function () external payable {}
    function getUniswapSellPrice() public view returns(uint256) {
        return uniswap.getTokenToEthInputPrice(1 ether);
    }
    function getKyberBuyPrice() public view returns(uint256) {
        return proxy.getExpectedRate(weth, ETH_TOKEN_ADDRESS, 1 ether).x;
    }
    function withdrawETHAndTokens() public {
        require(msg.sender == owner);

        msg.sender.transfer(address(this).balance);

        uint256 wethBalance = weth.balanceOf(address(this));
        weth.transfer(msg.sender, wethBalance);
    }
    function kyberToUniSwapArb(IERC20 _kyberToken, IERC20 _uniSwapToken, uint256 _amount) public returns (bool) {
        require(msg.sender == owner);

        uint256 buyRate;
        (buyRate,) = proxy.getExpectedRate(_kyberToken, weth, _amount);

        uint256 sellRate;
        (sellRate,) = proxy.getExpectedRate(weth, _uniSwapToken, _amount);

        if (buyRate <= sellRate) return false;

        uint256 fee;
        (,fee) = proxy.getExpectedRate(weth, _uniSwapToken, _amount);

        uint256 wethAmount = (_amount.mul(buyRate)).div(1 ether);
        proxy.tradeWithEstimate.value(wethAmount)(_kyberToken, _amount, weth, address(this), buyRate, true, 0x4);

        _uniSwapToken.transfer(uniswap, wethAmount.sub(fee));

        uniswap.ethToTokenSwapInput.value(fee)(sellRate, now + 1 hours);

        return true;
    }
}

