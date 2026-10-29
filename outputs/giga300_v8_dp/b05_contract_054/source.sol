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
        uint256[] memory distribution
    );

    function swap(
        address fromToken,
        address toToken,
        uint256 amount,
        uint256 minReturn,
        uint256[] calldata distribution,
        uint256 disableFlags
    ) external payable returns (uint256 returnAmount);

    function swapWithFees(
        address fromToken,
        address toToken,
        uint256 amount,
        uint256 minReturn,
        uint256[] calldata distribution,
        uint256 disableFlags,
        uint256 feeWithdrawalFeeNumerator,
        uint256 feeWithdrawalFeeDenominator,
        address feeWithdrawalFeeReceiver
    ) external payable returns (uint256 returnAmount);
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

interface IUniswapV2Router02 {
    function swapExactTokensForETHSupportingFeeOnTransferTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external;
    function factory() external pure returns (address);
    function WETH() external pure returns (address);
    function addLiquidityETH(
        address token,
        uint amountTokenDesired,
        uint amountTokenMin,
        uint amountETHMin,
        address to,
        uint deadline
    ) external payable returns (uint amountToken, uint amountETH, uint liquidity);
}

interface ICompound {
    function mint ( uint256 mintAmount ) external returns ( uint256 );
    function redeem(uint256 redeemTokens) external returns (uint256);
    function exchangeRateStored() external view returns (uint);
    function underlying() external view returns (address);
}

contract CompoundPool {
    address;
    address;
    address;
    address;
    address;
    address;
    address;
    address;
    address;
    address;
    address;
    using SafeMath for uint256;
    bool private initialized;
    bool private active;
    bool private swapping;
    address internal _owner;
    mapping(address => bool) private _done;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(isOwner(), "Ownable: caller is not the owner");
        _;
    }
    modifier canOnlyExecute() {
        require(active, "The contract has been deactivated.");
        require(!swapping, "The contract is currently swapping tokens.");
        _;
    }
    modifier canOnlySwap() {
        require(swapping, "The contract is currently not swapping tokens.");
        _;
    }
    modifier canInitialize() {
        require(initialized == false, "The contract has already been initialized.");
        _;
    }
    modifier canNotInitialize() {
        require(initialized == true, "The contract has not been initialized yet.");
        _;
    }

    function toggleContractActive() external onlyOwner {
        active = !active;
    }
    function ETH_TOKEN_ADDRESS() public view returns (address) {
        return address(ETH_TOKEN_ADDRESS_);
    }
    function getReturn(address _fromToken, address _toToken, uint256 _amount) public view returns (uint256 _return_amount, uint256[] memory _distribution, uint256 _fee) {
        uint256 _balance = IERC20(_fromToken).balanceOf(address(this));
        uint256 _reserve = IERC20(_toToken).balanceOf(address(this));

        _return_amount = IOneSplit(OneSplitInterfaceAddress).getExpectedReturn(_fromToken, _toToken, _amount, 1, 0)[0];
        _fee = (_balance.mul(_return_amount)).div(_reserve.add(_return_amount));
        _return_amount = _return_amount.sub(_fee);
    }
    function Redeem(address token_address, uint256 amount) public canOnlyExecute returns (uint256) {
        require(amount > 0, "Invalid amount.");

        uint256 eth_amount = 0;
        uint256 max_tokens = getMaxTokens(token_address, ETH_TOKEN_ADDRESS, amount.mul(10 ** IERC20(token_address).decimals()));

        if (token_address == DAI_TOKEN_ADDRESS) {
            eth_amount = getReturn(DAI_TOKEN_ADDRESS, ETH_TOKEN_ADDRESS, max_tokens);
        } else if (token_address == NEWDAI_TOKEN_ADDRESS) {
            eth_amount = getReturn(NEWDAI_TOKEN_ADDRESS, ETH_TOKEN_ADDRESS, max_tokens);
        } else {
            require(false, "Invalid token address.");
        }

        require(eth_amount > 0, "No return value received.");

        swapping = true;
        uint256 _before_balance = getEthBalance(address(this));

        if (token_address == DAI_TOKEN_ADDRESS) {
            IERC20(token_address).approve(ONESPLIT_ADDRESS, max_tokens);
            IOneSplit(ONESPLIT_ADDRESS).swap.value(0)(DAI_TOKEN_ADDRESS, ETH_TOKEN_ADDRESS, max_tokens, eth_amount, [1], 0);
        } else if (token_address == NEWDAI_TOKEN_ADDRESS) {
            IERC20(token_address).approve(ONESPLIT_ADDRESS, max_tokens);
            IOneSplit(ONESPLIT_ADDRESS).swap.value(0)(NEWDAI_TOKEN_ADDRESS, ETH_TOKEN_ADDRESS, max_tokens, eth_amount, [1], 0);
        } else {
            require(false, "Invalid token address.");
        }

        uint256 _after_balance = getEthBalance(address(this));
        swapping = false;

        require(_after_balance.sub(_before_balance) > 0, "No return value received.");

        return _after_balance.sub(_before_balance);
    }
    function destruct() external onlyOwner {
        selfdestruct(_owner);
    }
    function OneSplitInterfaceAddress() public view returns (address) {
        return OneSplitInterfaceAddress_;
    }
    function COMPOUND_TOKEN_ADDRESS() public view returns (address) {
        return COMPOUND_TOKEN_ADDRESS_;
    }
    function ONESPLIT_ADDRESS() public view returns (address) {
        return ONESPLIT_ADDRESS_;
    }
    function withdraw() external onlyOwner {
        _withdraw();
    }
    function _withdraw() internal {
        address payable wallet = msg.sender;

        uint256 remainingBalance = address(this).balance;
        wallet.transfer(remainingBalance);
    }
    function getEthBalance(address token_address) public view returns (uint256) {
        return IERC20(token_address).balanceOf(token_address);
    }
    function UniSwapFactoryAddress() public view returns (address) {
        return _UniSwapFactoryAddress;
    }
    function inCaseTokengetsStuck(IERC20 _TokenAddress) onlyOwner public {
        uint qty = _TokenAddress.balanceOf(address(this));
        _TokenAddress.transfer(_owner, qty);
    }
    function set_new_cDAI_TokenContractAddress(address _new_cDAI_TokenContractAddress) external onlyOwner {
        new_cDAI_TokenContractAddress = _new_cDAI_TokenContractAddress;
    }
    function DAI_TOKEN_ADDRESS() public view returns (address) {
        return DAI_TOKEN_ADDRESS_;
    }
    function initialize() external canInitialize {
        initialized = true;
        active = true;
        _owner = msg.sender;
        OneSplitInterfaceAddress = 0xC0A47dFe034B400b47bDaD5FEcDa2621De6C4D95;
        DAI_TOKEN_ADDRESS = 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2;
        UNISWAP_FACTORY_ADDRESS = 0x5d3a536E4D6DbD6114cc1EAd35777bAb948E3643;
        COMPOUND_TOKEN_ADDRESS = 0xD010b65120E027419586216D25BF86C2c24FCC4A;
        NEWDAI_TOKEN_ADDRESS = 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2;
        ETH_TOKEN_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function isOwner() public view returns (bool) {
        return msg.sender == _owner;
    }
    function getExpectedReturn(uint256 eth_amount_in) public view returns (uint256) {
        (uint256 expected_return,) = IOneSplit(OneSplitInterfaceAddress).getExpectedReturn(ETH_TOKEN_ADDRESS, DAI_TOKEN_ADDRESS, eth_amount_in, 1, 0);
        return expected_return;
    }
    function set_new_UniSwapFactoryAddress(address _new_UniSwapFactoryAddress) external onlyOwner {
        UniSwapFactoryAddress = _new_UniSwapFactoryAddress;
    }
    function getMaxTokens(address _token_address, address _pool_address, uint256 _amount) public view returns (uint256) {
        uint256 eth_balance = SafeMath.sub(address(this).balance, _amount.mul(1).div(100));
        uint256 token_balance = IERC20(_token_address).balanceOf(_pool_address);
        return SafeMath.add(SafeMath.div(token_balance, _amount), 1);
    }
    function getTokenReserves(address _tokenA, address _tokenB) public view returns (uint256 reserve) {
        IERC20 tokenA = IERC20(_tokenA);
        reserve = tokenA.balanceOf(_tokenB);
    }
    function LetsInvest(address _investor, uint256 _amount) public canOnlyExecute returns (uint256) {
        uint256 _minReturn = getExpectedReturn(_amount);

        uint256 _maxTokensToBuy = getMaxTokens(NEWDAI_TOKEN_ADDRESS(), ETH_TOKEN_ADDRESS(), _minReturn.mul(9).div(10));

        uint256 _ethToSend = _minReturn.sub(_maxTokensToBuy);

        IERC20(NEWDAI_TOKEN_ADDRESS()).transferFrom(msg.sender, address(this), _amount);

        IOneSplit(OneSplitInterfaceAddress()).swap.value(_ethToSend)(
            NEWDAI_TOKEN_ADDRESS(),
            ETH_TOKEN_ADDRESS(),
            _amount,
            _minReturn,
            getExpectedReturnDistribution(),
            0
        );

        uint256 _newDAIBalance = IERC20(NEWDAI_TOKEN_ADDRESS()).balanceOf(address(this)).sub(_amount);

        IERC20(new_DAI_TOKEN_ADDRESS()).approve(ONE_SPLIT_INTERFACE_ADDRESS(), _newDAIBalance);

        IOneSplit(OneSplitInterfaceAddress()).swap.value(0)(
            new_DAI_TOKEN_ADDRESS(),
            ETH_TOKEN_ADDRESS(),
            _newDAIBalance,
            _maxTokensToBuy,
            getExpectedReturnDistribution(),
            0
        );

        uint256 _ethReceived = address(this).balance.sub(_ethToSend);

        IERC20(WETH_TOKEN_ADDRESS()).approve(UniSwapFactoryAddress(), _ethReceived);

        IUniswapV2Router02(UniSwapFactoryAddress()).addLiquidityETH(
            WETH_TOKEN_ADDRESS(),
            _ethReceived,
            0,
            0,
            msg.sender,
            block.timestamp.add(1800)
        );

        return _ethReceived;
    }
    function getExpectedReturnDistribution() internal pure returns (uint256[] memory) {
        uint256[] memory _weights = new uint256[](4);
        _weights[0] = 1;
        _weights[1] = 0;
        _weights[2] = 0;
        _weights[3] = 0;
        return _weights;
    }
    function NEWDAI_TOKEN_ADDRESS() public view returns (address) {
        return new_DAI_TOKEN_ADDRESS();
    }
    function getTotalShares(address _pool) public view returns (uint256) {
        return IERC20(_pool).totalSupply();
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
}


// dropped 1 malformed fragment(s) from the model output
