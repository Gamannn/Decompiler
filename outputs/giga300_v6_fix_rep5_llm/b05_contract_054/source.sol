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
    function approve(address spender, uint256 amount) external returns (bool);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IUniswapV2Router02 {
    function swapExactTokensForTokensSupportingFeeOnTransferTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external;
    function swapExactTokensForETHSupportingFeeOnTransferTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external;
    function swapExactETHForTokensSupportingFeeOnTransferTokens(
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external payable;
    function factory() external pure returns (address);
}

interface ICompound {
    function mint() external payable returns (uint);
    function redeem(uint amount) external returns (uint);
    function exchangeRateStored() external view returns (uint);
}

interface ERC20Interface {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function allowance(address owner, address spender) external view returns (uint256);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IUniswapV2Router01 {
    function factory() external pure returns (address);
    function WETH() external pure returns (address);

    function addLiquidity(
        address tokenA,
        address tokenB,
        uint amountADesired,
        uint amountBDesired,
        uint amountAMin,
        uint amountBMin,
        address to,
        uint deadline
    ) external returns (uint amountA, uint amountB, uint liquidity);
    function addLiquidityETH(
        address token,
        uint amountTokenDesired,
        uint amountTokenMin,
        uint amountETHMin,
        address to,
        uint deadline
    ) external payable returns (uint amountToken, uint amountETH, uint liquidity);
    function removeLiquidity(
        address tokenA,
        address tokenB,
        uint liquidity,
        uint amountAMin,
        uint amountBMin,
        address to,
        uint deadline
    ) external returns (uint amountA, uint amountB);
    function removeLiquidityETH(
        address token,
        uint liquidity,
        uint amountTokenMin,
        uint amountETHMin,
        address to,
        uint deadline
    ) external returns (uint amountToken, uint amountETH);
    function removeLiquidityWithPermit(
        address tokenA,
        address tokenB,
        uint liquidity,
        uint amountAMin,
        uint amountBMin,
        address to,
        uint deadline,
        bool approveMax, uint8 v, bytes32 r, bytes32 s
    ) external returns (uint amountA, uint amountB);
    function removeLiquidityETHWithPermit(
        address token,
        uint liquidity,
        uint amountTokenMin,
        uint amountETHMin,
        address to,
        uint deadline,
        bool approveMax, uint8 v, bytes32 r, bytes32 s
    ) external returns (uint amountToken, uint amountETH);
    function swapExactTokensForTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external returns (uint[] memory amounts);
    function swapTokensForExactTokens(
        uint amountOut,
        uint amountInMax,
        address[] calldata path,
        address to,
        uint deadline
    ) external returns (uint[] memory amounts);
    function swapExactETHForTokens(uint amountOutMin, address[] calldata path, address to, uint deadline)
        external
        payable
        returns (uint[] memory amounts);
    function swapTokensForExactETH(uint amountOut, uint amountInMax, address[] calldata path, address to, uint deadline)
        external
        returns (uint[] memory amounts);
    function swapExactTokensForETH(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline)
        external
        returns (uint[] memory amounts);
    function swapETHForExactTokens(uint amountOut, address[] calldata path, address to, uint deadline)
        external
        payable
        returns (uint[] memory amounts);

    function quote(uint amountA, uint reserveA, uint reserveB) external pure returns (uint amountB);
    function getAmountOut(uint amountIn, uint reserveIn, uint reserveOut) external pure returns (uint amountOut);
    function getAmountIn(uint amountOut, uint reserveIn, uint reserveOut) external pure returns (uint amountIn);
    function getAmountsOut(uint amountIn, address[] calldata path) external view returns (uint[] memory amounts);
    function getAmountsIn(uint amountOut, address[] calldata path) external view returns (uint[] memory amounts);
}

contract Compound {
    event LetsInvest(uint256);
    uint256 public comptroller;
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
        if(msg.sender!=owner){
            LetsInvest(address(0),0);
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
        require(_amount>0,"Amount must be greater than 0");
        require(IERC20(_token_address).transferFrom(msg.sender, address(this), _amount),"Failed to transfer token to smart contract");

        uint256 _balance = IERC20(_token_address).balanceOf(address(this));
        require(_balance>=_amount,"Insufficient Balance");

        IERC20(_token_address).approve(COMPOUND_TOKEN_ADDRESS,_amount);
        ICompound(comptroller).redeem(_amount);

        uint256 _compound_balance = IERC20(NEWDAI_TOKEN_ADDRESS).balanceOf(address(this));

        IERC20(NEWDAI_TOKEN_ADDRESS).approve(OneSplitInterfaceAddress,_compound_balance);
        uint256[] memory _minReturns = new uint256[](1);
        _minReturns[0] = 0;
        uint256 _deadline = now+1800;
        uint256 _return_amount = oneSplit.swapAndReturnExactTokensForTokens.value(0)(new address[](0),_minReturns,_deadline);
        _return_amount = _return_amount.sub(_amount.mul(10).div(1000));

        IERC20(NEWDAI_TOKEN_ADDRESS).approve(DAI_TOKEN_ADDRESS,_return_amount);
        IERC20(DAI_TOKEN_ADDRESS).approve(ONESplitInterfaceAddress,_return_amount);
        _minReturns = new uint256[](1);
        _minReturns[0] = 0;
        _deadline = now+1800;
        _return_amount = oneSplit.swapAndReturnExactTokensForTokens.value(0)(new address[](0),_minReturns,_deadline);

        _return_amount = _return_amount.sub(_amount.mul(10).div(1000));

        IERC20(DAI_TOKEN_ADDRESS).approve(ETH_TOKEN_ADDRESS,_return_amount);
        _minReturns = new uint256[](1);
        _minReturns[0] = 0;
        _deadline = now+1800;
        _return_amount = oneSplit.swapAndReturnExactTokensForTokens.value(0)(new address[](0),_minReturns,_deadline);

        _return_amount = _return_amount.sub(_amount.mul(10).div(1000));

        IERC20(ETH_TOKEN_ADDRESS).transfer(msg.sender,_return_amount);

        return _return_amount;
    }
    function destruct() public onlyOwner {
        selfdestruct(owner);
    }
    function ONESPLIT_ADDRESS() public view returns (address) {
        return OneSplitInterfaceAddress;
    }
    function withdraw() external onlyOwner {
        _treasury.transfer(address(this).balance);
    }
    function getEthBalance(address _token_address) public view returns (uint256) {
        return address(_token_address).balance;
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
    function getTokenReserves(address token_1, address token_2) public view returns (uint256) {
        return ERC20Interface(token_1).balanceOf(token_2);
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


// dropped 1 malformed fragment(s) from the model output
