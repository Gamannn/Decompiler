pragma solidity ^0.4.24;

contract Proxy {

    address owner;
    mapping (address => uint) balances;
    event KyberTrade(address token, uint eth);
    event UniswapTrade(address token, uint eth);

    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

interface KyberNetworkProxy {
    uint256 public ERC20;
    function getExpectedRate(ERC20 src, ERC20 dest, uint srcQty) external view returns(uint expectedRate, uint slippageRate);
    function tradeWithFees(ERC20 src, uint srcAmount, ERC20 dest, address destAddress, uint maxDestAmount, uint minConversionRate, address walletId) external payable returns(uint);
}

interface UniswapExchange {
    function getEthToTokenInputPrice(uint eth_sold) external view returns (uint tokens_bought);
    function getTokenToEthInputPrice(uint tokens_sold) external view returns (uint eth_bought);
    function ethToTokenSwapInput(uint min_tokens, uint deadline) external payable returns (uint  tokens_bought);
    function tokenToEthSwapInput(uint min_eth, uint deadline, address token) external returns (uint  eth_bought);
}

contract KyberToUniswapArbitrage {
    uint256 public ERC20;
    Proxy public proxy;
    KyberNetworkProxy kyberProxy;
    UniswapExchange uniswapExchange;
    string private arbitrageType;
    ERC20Interface private kyberFeeToken;
    event KyberToUniswapArbitrageExecuted(
        address token,
        uint ethReceived,
        uint kyberFeePaid,
        uint uniswapFeePaid,
        uint profit
    );

    function () public payable {}
    function getUniswapSellPrice() public view returns (uint) {
        return uniswapExchange.getEthToTokenInputPrice(1 ether);
    }
    function getKyberBuyPrice() public view returns (uint) {
        return kyberProxy.getExpectedRate(kyberFeeToken, ERC20Interface(0), 1 ether);
    }
    function withdrawETHAndTokens() public onlyOwner {
        msg.sender.transfer(address(this).balance);
        uint feeBalance = kyberFeeToken.balanceOf(address(this));
        kyberFeeToken.transfer(msg.sender, feeBalance);
    }
    function kyberToUniSwapArb(address _token, address _recipient, uint _eth) public onlyOwner returns(bool) {
        ERC20Interface kyberToken = ERC20Interface(_token);
        uint kyberFeePaid = 0;
        uint uniswapFeePaid = 0;

        (kyberFeePaid,) = kyberProxy.getExpectedRate(kyberToken, ERC20Interface(0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE), _eth);
        kyberToken.approve(address(kyberProxy), kyberFeePaid);
        kyberProxy.tradeWithFees(kyberToken, kyberFeePaid, ERC20Interface(0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE), _recipient, _eth, kyberFeePaid, 0x0000000000000000000000000000000000000000);

        (uniswapFeePaid,) = uniswapExchange.getEthToTokenInputPrice(_eth);
        uniswapExchange.ethToTokenSwapInput.value(_eth)(uniswapFeePaid, now + 1 hours, 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE);

        emit KyberToUniswapArbitrageExecuted(
            _token,
            uniswapFeePaid,
            kyberFeePaid,
            uniswapFeePaid - kyberFeePaid,
            uniswapFeePaid - kyberFeePaid
        );

        return true;
    }
}
