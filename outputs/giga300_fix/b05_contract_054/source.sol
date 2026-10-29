pragma solidity ^0.5.12;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IOneSplit {
    function getExpectedReturn(
        IERC20 fromToken,
        IERC20 destToken,
        uint256 amount,
        uint256 parts,
        uint256 flags
    ) external view returns (
        uint256 returnAmount,
        uint256 fee
    );
}

interface IUniswapExchange {
    function getEthToTokenInputPrice(uint256 eth_sold) external view returns (uint256 tokens_bought);
    function getTokenToEthInputPrice(uint256 tokens_sold) external view returns (uint256 eth_bought);
    function ethToTokenSwapInput(uint256 min_tokens, uint256 deadline) external payable returns (uint256  tokens_bought);
    function tokenToEthSwapInput(uint256 min_eth, uint256 deadline, address token) external returns (uint256  eth_bought);
}

interface IComptroller {
    function claimComp(address holder) external;
}

interface ICompound {
    function mint() external payable;
    function redeem(uint256 _redeemTokens) external returns (uint);
    function redeemUnderlying(uint256 _amount) external returns (uint);
    function borrow(uint256 _borrowAmount) external returns (uint);
    function repayBorrow() external payable returns (uint);
    function repayBorrowBehalf(address borrower) external payable returns (uint);
    function liquidateBorrow(address borrower, address cTokenCollateral, uint256 repayAmount) external payable returns (uint);
    function exchangeRateStored() external view returns (uint);
    function balanceOf(address account) external view returns (uint);
    function balanceOfUnderlying(address account) external returns (uint);
    function underlying() external view returns (address);
}

interface IDai {
    function join(address dst, uint wad) external;
    function exit(address src, uint wad) external;
    function freeUpTo(uint wad) external returns (uint);
    function balanceOf(address guy) external returns (uint);
    function approve(address usr, uint wad) external returns (bool);
    function transfer(address dst, uint wad) external returns (bool);
    function transferFrom(address src, address dst, uint wad) external returns (bool);
}

interface IOneSplitPrivate {
    function makeTransfer(
        IERC20 fromToken,
        IERC20 destToken,
        uint256 amount,
        uint256 min_return,
        address wallet
    ) external payable returns(uint256);

    function makeTransferWithFees(
        IERC20 fromToken,
        IERC20 destToken,
        uint256 amount,
        uint256 min_return,
        address wallet,
        uint256 fee,
        address feeWallet
    ) external payable returns(uint256);

    function makeTransferWithController(
        IERC20 fromToken,
        IERC20 destToken,
        uint256 amount,
        uint256 min_return,
        address wallet,
        address controller
    ) external payable returns(uint256);

    function makeTransferWithFeesAndController(
        IERC20 fromToken,
        IERC20 destToken,
        uint256 amount,
        uint256 min_return,
        address wallet,
        uint256 fee,
        address feeWallet,
        address controller
    ) external payable returns(uint256);
}

interface IUniSwapFactory {
    function createExchange(address template, address token) external returns (IUniswapExchange exchange);
}

interface iCDai {
    function mint(uint256 mintAmount) external returns (uint256);
    function redeem(uint256 redeemTokens) external returns (uint256);
    function exchangeRateStored() external view returns (uint);
}

interface iDAI {
    function mint(uint256 mintAmount) external payable;
    function redeem(uint256 redeemTokens) external;
    function borrow(uint256 borrowAmount) external;
    function repayBorrow(uint256 repayAmount) external returns (uint256);
    function liquidateBorrow(address borrower, address assetBorrowed, uint256 repayAmount) external returns (uint256);
    function seizeInternal(address liquidator, address borrower, uint256 seizeTokens, uint256 seizeAmount) external;
    function accrueInterest() external returns (uint256);
    function exchangeRateStored() external view returns (uint);
}

interface IUniswapFactory {
    function createExchange(address template, address token) external returns (IUniswapExchange exchange);
}

interface IUniswapExchangeProxy {
    function proxyBuy(address uniswapExchange, address token, uint256 min_return, uint256 max_amount) external payable;
    function proxySell(address uniswapExchange, address token, uint256 amount, uint256 min_return) external;
}

interface IUniswapExchangeWithFees {
    function buy(uint256 eth_sold, uint256 min_tokens_bought, uint256 deadline, address buyer) external payable returns (uint256  tokens_bought);
    function sell(uint256 tokens_sold, uint256 min_eth_bought, uint256 deadline, address seller) external returns (uint256  eth_bought);
}

interface IUniswapExchangeWithFeesAndLiquidity {
    function addLiquidity(uint256 min_liquidity, uint256 max_additional_ether) external payable returns (uint256  liquidity);
    function removeLiquidity(uint256 amount, uint256 min_eth, uint256 min_tokens, uint256 deadline) external returns (uint256  eth, uint256  tokens);
}

interface IUniswapV2Pair {
    function getReserves() external view returns (uint112 reserve0, uint112 reserve1, uint32 blockTimestampLast);
}

contract Decompiled {


    function () external payable {
        if(msg.sender != _owner){
            deposit();
        }
    }
    function set_OneSplitInterfaceAddress(address new_OneSplitInterfaceAddress) public {
        require(isOwner());
        OneSplitInterfaceAddress = new_OneSplitInterfaceAddress;
    }
    function set_new_DAI_TOKEN_ADDRESS(address new_DAI_TOKEN_ADDRESS_) public {
        require(isOwner());
        DAI_TOKEN_ADDRESS = new_DAI_TOKEN_ADDRESS_;
    }
    function toggleContractActive() public {
        require(isOwner(), "Caller is not owner");
        active = !active;
    }
    function ETH_TOKEN_ADDRESS() public view returns (address) {
        return address(ETH_TOKEN_ADDRESS);
    }
    function getReturn(address _fromToken, address _toToken, uint256 _amount) public view returns(uint256, uint256, uint256) {
        uint256 fee;
        (uint256 returnAmount, fee) = IOneSplit(OneSplitInterfaceAddress).getExpectedReturn(IERC20(_fromToken),IERC20(_toToken),_amount,1,0);
        uint256 slippage = returnAmount.mul(99).div(100);
        return (returnAmount,fee,slippage);
    }
    function destruct() public {
        require(isOwner(), "Ownable: caller is not the owner");
        selfdestruct(_owner);
    }
    function OneSplitInterfaceAddress() public view returns (address) {
        return OneSplitInterfaceAddress_;
    }
    function COMPOUND_TOKEN_ADDRESS() public view returns (address) {
        return COMPOUND_TOKEN_ADDRESS_;
    }
    function ONESPLIT_ADDRESS() public view returns (address) {
        return OneSplitInterfaceAddress;
    }
    function withdraw() public {
        require(isOwner(), "Ownable: caller is not the owner");
        _withdraw();
    }
    function _withdraw() private {
        _owner.transfer(address(this).balance);
    }
    function getEthBalance(address _tokenAddress) public view returns (uint256) {
        return address(_tokenAddress).balance;
    }
    function UniSwapFactoryAddress() public view returns (address) {
        return UniSwapFactoryAddress_;
    }
    function inCaseTokengetsStuck(IERC20 _TokenAddress) public {
        require(isOwner());
        uint256 qty=_TokenAddress.balanceOf(address(this));
        _TokenAddress.transfer(_owner,qty);
    }
    function set_new_cDAI_TokenContractAddress(address new_cDAI_TokenContractAddress_) public {
        require(isOwner());
        cDAI_TokenContractAddress = new_cDAI_TokenContractAddress_;
    }
    function DAI_TOKEN_ADDRESS() public view returns (address) {
        return DAI_TOKEN_ADDRESS_;
    }
    function owner() public view returns (address payable) {
        return _owner;
    }
    function isOwner() public view returns(bool){
        return msg.sender == _owner;
    }
    function getExpectedReturn(uint256 _amount) public view returns (uint256) {
        return IOneSplit(OneSplitInterfaceAddress).getExpectedReturn(
            IERC20(DAI_TOKEN_ADDRESS),
            IERC20(new_DAI_TOKEN_ADDRESS),
            _amount,
            3,
            0
        ).returnAmount;
    }
    function set_new_UniSwapFactoryAddress(address new_UniSwapFactoryAddress_) public {
        require(isOwner(), "Ownable: caller is not the owner");
        _set_new_UniSwapFactoryAddress(new_UniSwapFactoryAddress_);
    }
    function _set_new_UniSwapFactoryAddress(address new_UniSwapFactoryAddress_) private {
        uniSwapFactoryAddress = new_UniSwapFactoryAddress_;
    }
    function getMaxTokens(IERC20 _token, uint256 _eth) public view returns (uint256) {
        uint256 _balance = address(_token).balance;
        uint256 _return = getReturn(ETH_TOKEN_ADDRESS, address(_token), _eth);
        uint256 _maxTokens = _balance.sub(_return).add(1);
        return _maxTokens;
    }
    function getTokenReserves(address tokenA, address tokenB) public view returns (uint256[3] memory reserves) {
        IUniswapV2Pair uniswapPair = IUniswapV2Pair(0xB4e16744d65BDdBb2B0dd3931cA214f7b7568Acb);
        (reserves[0], reserves[1], ) = uniswapPair.getReserves();
    }
    function NEWDAI_TOKEN_ADDRESS() public view returns (address) {
        return new_DAI_TOKEN_ADDRESS;
    }
    function getTotalShares(address _token) public view returns (uint256) {
        return IERC20(_token).totalSupply();
    }
    function transferOwnership(address payable newOwner) public {
        require(isOwner(), "Ownable: caller is not the owner");
        _owner = newOwner;
    }
}


// dropped 4 malformed fragment(s) from the model output
