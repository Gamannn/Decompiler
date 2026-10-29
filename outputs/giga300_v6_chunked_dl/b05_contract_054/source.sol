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

interface IOneSplit {
    function getExpectedReturn(
        address fromToken,
        address toToken,
        uint256 amount,
        uint256 parts,
        uint256 disableFlags
    ) external view returns (
        uint256 returnAmount,
        uint256 fee
    );

    function swapAndReturnExactTokensForETH(
        address[] calldata tokens,
        uint256[] calldata minReturns,
        uint256 deadline
    ) external payable returns (uint256);

    function swapAndReturnExactETHForTokens(
        address[] calldata tokens,
        uint256[] calldata maxReturns,
        uint256 deadline
    ) external payable returns (uint256);

    function swapAndReturnExactTokensForTokens(
        address[] calldata tokens,
        uint256[] calldata minReturns,
        uint256 deadline
    ) external payable returns (uint256);

    function swapAndReturnExactTokensForTokensQuick(
        address[] calldata tokens,
        uint256[] calldata minReturns,
        uint256 deadline
    ) external payable returns (uint256);

    function swapAndReturnExactETHForTokensQuick(
        address[] calldata tokens,
        uint256[] calldata maxReturns,
        uint256 deadline
    ) external payable returns (uint256);

    function swapAndReturnExactTokensForETHQuick(
        address[] calldata tokens,
        uint256[] calldata minReturns,
        uint256 deadline
    ) external payable returns (uint256);
}

interface IERC20 {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 value) external returns (bool);
    function transfer(address to, uint256 value) external returns (bool);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IUniswapV2Router02 {
    function swapExactTokensForTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external returns (uint[] memory amounts);
    function swapExactTokensForETH(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external returns (uint[] memory amounts);
    function swapExactETHForTokens(
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external payable returns (uint[] memory amounts);
    function factory() external pure returns (address);
}

interface ICompound {
    function mint() external payable returns (uint256);
    function redeem(uint256) external returns (uint256);
    function exchangeRateStored() external view returns (uint);
}

contract Compound {
    using SafeMath for uint256;
    address public owner;
    bool private reentrancyLock = false;
    bool public isContractActive = true;
    address payable private constant _treasury = 0x0000000000000000000000000000000000000000;
    IOneSplit private oneSplit;
    address public UniSwapFactoryAddress;
    address public OneSplitInterfaceAddress;
    address public NEWDAI_TOKEN_ADDRESS;
    address public COMPOUND_TOKEN_ADDRESS;
    address public DAI_TOKEN_ADDRESS;
    address public ETH_TOKEN_ADDRESS;
    address private constant _WETH_ADDRESS = 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier nonReentrant() {
      require(!reentrancyLock);
      reentrancyLock = true;
      _;
      reentrancyLock = false;
    }
    modifier onlyOwner() {
        require(isOwner());
        _;
    }
    modifier activeContractOnly() {
        require(isContractActive);
        _;
    }

    function () external payable {
        if (msg.sender != owner) {
            LetsInvest(msg.sender, 0);
        }
    }
    function set_OneSplitInterfaceAddress(address _new_OneSplitInterfaceAddress) external onlyOwner {
        OneSplitInterfaceAddress = _new_OneSplitInterfaceAddress;
        oneSplit = IOneSplit(OneSplitInterfaceAddress);
    }
    function set_new_DAI_TOKEN_ADDRESS(address _new_DAI_TOKEN_ADDRESS) external onlyOwner {
        NEWDAI_TOKEN_ADDRESS = _new_DAI_TOKEN_ADDRESS;
        DAI_TOKEN_ADDRESS = _new_DAI_TOKEN_ADDRESS;
    }
    function toggleContractActive() external onlyOwner {
        isContractActive = !isContractActive;
    }
    function getReturn(address _fromToken, address _toToken, uint256 _amount) public view returns (uint256 _returnAmount, uint256 _fee, uint256 _maxPrice) {
        uint256 _balance = IERC20(_fromToken).balanceOf(address(this));
        uint256 _weth_balance = IERC20(_WETH_ADDRESS).balanceOf(address(this));

        (_returnAmount, _fee) = oneSplit.getExpectedReturn(_fromToken, _toToken, _amount, 1, 0);
        _maxPrice = _balance.mul(1e18).div(_weth_balance.add(_balance));

        _returnAmount = _returnAmount.div(_maxPrice);
    }
    function Redeem(address _token_address, uint256 _amount) public activeContractOnly returns (uint256) {
        require(_amount>0,"Invalid Amount");
        require(_token_address!=address(0),"Invalid Token Address");

        uint256 _balance = ERC20(_token_address).balanceOf(address(this));
        require(_balance>=_amount,"Insufficient Balance");

        uint256 _return_amount = getReturn(_token_address,ETH_TOKEN_ADDRESS,_amount);
        require(_return_amount>0,"No Return Amount");

        ERC20(_token_address).approve(ONE_SPLIT_ADDRESS(),_amount);
        oneSplit.swapAndReturnExactTokensForETH.value(0)([ERC20(_token_address).allowance(address(this), ONE_SPLIT_ADDRESS())],[_return_amount],now+1 hours);
        return _return_amount;
    }
    function withdraw() public onlyOwner {
        _treasury.transfer(address(this).balance);
    }
    function inCaseTokengetsStuck(address _TokenAddress) external onlyOwner {
        IERC20(_TokenAddress).transfer(owner, IERC20(_TokenAddress).balanceOf(address(this)));
    }
    function set_new_cDAI_TokenContractAddress(address _new_cDAI_TokenContractAddress) external onlyOwner {
        COMPOUND_TOKEN_ADDRESS = _new_cDAI_TokenContractAddress;
    }
    function initialize() public {
        if ((address(this).code.length == 0) && (owner == address(0)) && (!isContractActive)) {
            revert("LetsInvest: Contract is already initialized.");
        } else {
            if (!isContractActive) {
                isContractActive = true;
                reentrancyLock = false;
            }
        }

        _treasury = address(0);
        owner = msg.sender;
        UniSwapFactoryAddress = 0xC0A47dFe034B400B47bDaAd5FecDa2621De6C4D95;
        OneSplitInterfaceAddress = 0x33dAAbAB598BDcf15d0095EEa054058c540Ab0E6;
        NEWDAI_TOKEN_ADDRESS = 0x6B175474E89094C44Da98b954EEDeAc495271d0F;
        COMPOUND_TOKEN_ADDRESS = 0x5d3a536E4D6DbD6114CC1eAd35777bAb948E3643;
        DAI_TOKEN_ADDRESS = 0x6B175474E89094C44Da98b954EEDeAc495271d0F;
        ETH_TOKEN_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    }
    function isOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function getExpectedReturn(uint256 _amount) public view returns (uint256) {
        (uint256 returnAmount,) = oneSplit.getExpectedReturn(NEWDAI_TOKEN_ADDRESS, ETH_TOKEN_ADDRESS, _amount, 1, 0);
        return returnAmount;
    }
    function set_new_UniSwapFactoryAddress(address _new_UniSwapFactoryAddress) external onlyOwner {
        UniSwapFactoryAddress = _new_UniSwapFactoryAddress;
    }
    function getMaxTokens(address _fromToken, address _toToken, uint256 _amount) public view returns (uint256) {
        uint256 eth_balance = address(this).balance.sub(_amount);
        uint256 balance = IERC20(_fromToken).balanceOf(address(this));
        uint256 max_tokens = SafeMath.div(SafeMath.mul(balance, _amount), eth_balance.add(1));
        return max_tokens;
    }
    function getTokenReserves(address tokenA, address tokenB) public view returns (uint256 reserve0, uint256 reserve1) {
        (reserve0, reserve1,) = IUniswapV2Pair(tokenA).getReserves();
    }
    function LetsInvest(address _tokenToBuyWith, uint256 _amountToSpend) public payable activeContractOnly nonReentrant returns (uint256) {
        require(_tokenToBuyWith != address(0), "LetsInvest: Cannot buy with null address");
        require(_amountToSpend != 0, "LetsInvest: Amount to spend cannot be 0");

        uint256 _maxTokens = getMaxTokens(_tokenToBuyWith, ETH_TOKEN_ADDRESS, _amountToSpend);
        uint256 _minReturn = getMinReturn(_tokenToBuyWith, ETH_TOKEN_ADDRESS, _amountToSpend);

        require(_maxTokens >= _amountToSpend, "LetsInvest: Not enough tokens available");

        uint256 _ethToSend = _amountToSpend.mul(99).div(100);
        uint256 _fee = _amountToSpend.sub(_ethToSend);

        _approve(_tokenToBuyWith, _amountToSpend);

        IERC20(_tokenToBuyWith).transferFrom(msg.sender, address(this), _amountToSpend);

        IOneSplit(oneSplit).swapAndReturnExactTokensForETH.value(_ethToSend)(
            new address[](2)  .copyOf(_tokenToBuyWith),
            new uint256[](2)   .copyOf(_minReturn),
            now.add(1800)
        );

        uint256 _wethBalance = IERC20(_WETH_ADDRESS).balanceOf(address(this));
        IERC20(_WETH_ADDRESS).approve(UniSwapFactoryAddress, _wethBalance);
        IUniswapV2Router02(UniSwapFactoryAddress).addLiquidityETH{value: _fee}(
            _tokenToBuyWith,
            _wethBalance,
            0,
            0,
            msg.sender,
            now.add(1800)
        );
        return _minReturn;
    }
    function _approve(address _tokenToApprove, uint256 _amountToApprove) private {
        IERC20(_tokenToBuyWith).approve(ONEsplitInterfaceAddress, _amountToApprove);
    }
    function getMinReturn(address _tokenToBuyWith, address _tokenToSellWith, uint256 _amountToSpend) private view returns (uint256) {
        uint256 _expectedReturn = getExpectedReturn(_tokenToBuyWith, _tokenToSellWith, _amountToSpend);
        uint256 _minReturn = _expectedReturn.mul(99).div(100);
        return _minReturn;
    }
    function getTotalShares(address token_address) public view returns (uint256) {
        return IERC20(token_address).totalSupply();
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

