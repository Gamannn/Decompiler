pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract UniswapExchange {
    function buy(address _buyer, uint256 _eth_sold, uint256 _min_tokens_bought, uint256 _expires, uint256 _nonce) public payable returns (uint256);

    function sell(address _seller, uint256 _tokens_sold, uint256 _min_eth_bought, uint256 _expires, uint256 _nonce) public returns (uint256);
}

contract KyberEthArbitrage {
    using SafeMath for uint256;
    KyberNetworkProxy public proxy;
    UniswapExchange uniswap;
    address owner;
    string arbitrageType;
    address constant ETH_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
}

interface ERC20 {
    function transfer(address to, uint256 value) external returns (bool);
}

contract Proxy {
    using SafeMath for uint256;
    mapping(bytes => uint) timestamps;
    mapping(bytes => address) owners;
    mapping(bytes => bool) disabled;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyProxyOwner(bytes _id) {
        require(msg.sender == owners[_id]);
        _;
    }
    modifier noReentrancy(bytes _id) {
        require(timestamps[_id] != block.timestamp);
        timestamps[_id] = block.timestamp;
        _;
        timestamps[_id] = 0;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () public payable {}
    function getUniswapSellPrice()
        public
        view
        returns(uint)
    {
        return uniswap.sell(ETH_ADDRESS, 1, 1, now, 0);
    }
    function getKyberBuyPrice()
        public
        view
        returns(uint)
    {
        return proxy.getUserBalance(ETH_ADDRESS, this).div(1 ether);
    }
    function withdrawETHAndTokens() public {
        require(msg.sender == owner);
        msg.sender.transfer(address(this).balance);
        ERC20(proxy).transfer(owner, proxy.balanceOf(address(this)));
    }
    function kyberToUniSwapArb(address _token, address _wallet, uint _amount) public payable returns(bool success) {
        require(msg.sender == owner);
        uint balanceBefore = proxy.getUserBalance(_token, this);
        proxy.trade.value(0)(ETH_ADDRESS, 0, _token, _wallet, _amount, now+10 minutes, 0);
        uint balanceAfter = proxy.getUserBalance(_token, this);
        uint profit = balanceAfter.sub(balanceBefore);
        if(profit > 0){
            proxy.trade.value(profit)(ETH_ADDRESS, 0, _token, _wallet, profit, now+10 minutes, 0);
            return true;
        } else {
            return false;
        }
    }
}

contract KyberNetworkProxy is Proxy {
    function getUserBalance(
        address token,
        address user
    )
        public
        view
        returns(uint)
    ;

    function trade(
        address tokenBuy,
        uint amountBuy,
        address tokenSell,
        address walletBuy,
        uint amountSell,
        uint expires,
        uint nonce
    )
        public
        payable
        returns(bool)
    ;
}

