pragma solidity ^0.5.0;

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
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IComptroller {
  function claimComp(address holder) external;
  function getAccountSnapshot(address account) external view returns (
    uint errorCode,
    uint coinsHeld,
    uint borrowBalance,
    uint compBrrowingRewardRate,
    uint compBrrowingWeight,
    uint compSupplyingRewardRate,
    uint compSupplyingWeight
  );
  function enterMarkets(address[] calldata _comptrollerAddresses) external returns (uint[] memory);
  function exitMarket(address _comptrollerAddress) external returns (uint);
  function mintAllowed(address _market, uint _mintAmount) external returns (uint);
  function mintVerify(address _market, address _minter, uint _actualMintAmount, uint _mintTokens) external;
  function liquidateBorrowAllowed(address _lender, address _borrower, address _market, address _repayingMarket, uint _repayAmount) external returns (uint);
  function liquidateBorrowVerify(address _lender, address _borrower, address _market, address _repayingMarket, uint _repayAmount, uint _seizeTokens) external;
  function repayBorrowAllowed(address _market, address _repayer, address _borrower, uint _repayAmount) external returns (uint);
  function repayBorrowVerify(address _market, address _repayer, address _borrower, uint _actualRepayAmount, uint _collateralSeized) external;
  function seizeAllowed(address _lender, address _borrower, address _market, address _seizeAsset, uint _seizeTokens) external returns (uint);
  function seizeVerify(address _lender, address _borrower, address _market, address _seizeAsset, uint _seizeTokens) external;
  function transferAllowed(address _market, address _src, address _dst, uint _transferTokens) external returns (uint);
  function transferVerify(address _market, address _src, address _dst, uint _transferTokens) external;
}

interface CToken {
  function mint(uint256 mintAmount) external returns (uint);
  function redeem(uint256 redeemTokens) external returns (uint);
  function exchangeRateStored() external view returns (uint);
}

interface IIEarnManager {
  function setApprovalForAll(address _spender, bool _approved) external returns (bool);
  function isApprovedForAll(address _owner, address _operator) external view returns (bool);
}

interface ICEther {
  function mint() external payable;
  function redeem(uint amount) external;
  function redeemUnderlying(uint underlyingAmount) external;
  function borrow(uint amount) external;
  function repayBorrow() external payable;
  function liquidateBorrow(address borrower, address cTokenCollateral) external payable;
  function seize(address liquidator, address borrower, uint amount) external;
  function accrueInterest() external returns (uint);
  function exchangeRateStored() external view returns (uint);
}

contract LendingPool {
    IERC20;
    address;
    using SafeMath for uint256;
    address public ethAddr = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public daiAddr = 0x89d24A6b4CcB1B6fAA764BD1bC00FAd9540d6886;
    address public usdcAddr = 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48;
    address public comptrollerAddr = 0x3d98192451ABFAb4848c57dD8AaDeDE3b7Bdf3EE;
    address public registry = 0x1D175684ECEB9b9F7a92602bD57Dbd0F2Dca41C9;
    mapping(address => bool) private approvedCallers;
    address public adminOne = 0x0000000000000000000000000000000000000000;
    address public adminTwo = 0x0000000000000000000000000000000000000000;
    address public cEth = 0x4dd2f5dae274307e40fff733b0bd9f8ade7f771c;
    address public cUsdc = 0xfF950d1525c65340d6702Ef8f47088C9aeBAa559;
    address public cDai = 0x5d030d38da6cd45aad4ac84ccc676908e9fac5cb;
    mapping(address => mapping(address => uint256)) public deposits;
    mapping(address => uint256) public totalDeposits;
    event Deposit(
      address indexed _from,
      address indexed _to,
      address _assetAddress,
      uint256 _amount
    );
    event Withdrawal(
      address indexed _from,
      address indexed _to,
      address _assetAddress,
      uint256 _amount
    );
    modifier onlyApprovedCaller() {
      require(approvedCallers[msg.sender], "only approved callers can make this call");
      _;
    }
    modifier onlyAdmins() {
      require(msg.sender == adminOne || msg.sender == adminTwo, "only admins can make this call");
      _;
    }

    function () external payable {}
    function withdrawToken(IERC20 token, address to, uint amount) public {
      require(deposits[token][msg.sender] != 0, "Not enough tokens to Withdraw");

      uint256 assetBalance = _balanceOf(token, address(this));

      uint256 numToWithdraw = _scale(amount, assetBalance, deposits[token][msg.sender]);
      deposits[token][msg.sender] = deposits[token][msg.sender].sub(numToWithdraw);

      totalDeposits[token] -= numToWithdraw;

      emit Withdrawal(msg.sender, to, address(token), numToWithdraw);

      if (address(token) == ethAddr) {
        require(to.send(numToWithdraw));
      } else {
        require(_transfer(token, to, numToWithdraw));
      }
    }
    function _balanceOf(IERC20 _token, address _addr) internal view returns (uint256) {
      (bool ok, bytes memory ret) = address(_token).staticcall(abi.encodeWithSignature("balanceOf(address)", _addr));
      require(ok && ret.length == 32);
      return abi.decode(ret, (uint256));
    }
    function _scale(uint numerator, uint256 scaledNumerator, uint denominator) internal pure returns (uint256) {
      uint256 scaledNumeratorFullPrecision = scaledNumerator * 1e18;
      require(scaledNumeratorFullPrecision / scaledNumerator == 1e18);
      return scaledNumeratorFullPrecision / denominator;
    }
    function _transfer(IERC20 _token, address _to, uint256 _amount) internal returns (bool) {
      (bool ok, bytes memory ret) = address(_token).call(abi.encodeWithSignature("transfer(address,uint256)", _to, _amount));
      require(ok && ret.length == 0);
      return true;
    }
    function mintTknBack(IERC20 _assetContract, address _assetAddress, uint256 _amount) public onlyApprovedCaller {
      (,uint256 tokensHeld,,,) = IComptroller(comptrollerAddr).getAccountSnapshot(address(this));
      require(tokensHeld != 0, "not-user-withdraw");
      require(_assetAddress == address(this), "not-withdrawer-owner");

      _mintTknBack(_assetContract, _assetAddress, _amount);
    }
    function _mintTknBack(IERC20 _assetContract, address _assetAddress, uint256 _amount) internal {
      IComptroller(comptrollerAddr).claimComp(address(this));

      uint256 tokensToMint = _calcNumTokensToMint(_assetContract, _amount);

      require(tokensToMint > 0, "nothing-to-mint");

      _mintInternal(_assetContract, _assetAddress, tokensToMint);
    }
    function _calcNumTokensToMint(IERC20 _assetContract, uint256 _amount) internal view returns (uint256) {
      (,uint256 tokensHeld,,,) = IComptroller(comptrollerAddr).getAccountSnapshot(address(this));

      uint256 numTokensToMint = tokensHeld.mul(_amount).div(totalDeposits[_assetAddress]);

      return numTokensToMint;
    }
    function _mintInternal(IERC20 _assetContract, address _assetAddress, uint256 _tokensToMint) internal {
      require(_tokensToMint > 0, "can't-mint-zero-tokens");

      deposits[_assetAddress][msg.sender] = deposits[_assetAddress][msg.sender].add(_tokensToMint);
      totalDeposits[_assetAddress] = totalDeposits[_assetAddress].add(_tokensToMint);

      emit Deposit(address(this), msg.sender, _assetAddress, _tokensToMint);

      _approveIfNeeded(_assetContract, _assetAddress, registry, _tokensToMint);

      IERC20(_assetAddress).transfer(registry, _tokensToMint);
    }
    function _approveIfNeeded(IERC20 _assetContract, address _assetAddress, address _spender, uint256 _amount) internal {
      if (_assetContract.allowance(address(this), _spender) < _amount) {
        _assetContract.approve(_spender, 0);
        _assetContract.approve(_spender, _amount);
      }
    }
    function collectCTokens(address _cToken) public onlyAdmins {
      uint256 collectedBalance = IERC20(_cToken).balanceOf(address(this));
      uint256 depositedBalance = totalDeposits[_cToken];

      require(collectedBalance >= depositedBalance, "SafeMath: subtraction overflow");

      collectedBalance -= depositedBalance;

      require(IERC20(_cToken).transfer(msg.sender, collectedBalance), "CToken Transfer failed");
    }
    function depositCTkn(address _cToken, uint256 _amount) public {
      require(CToken(_cToken).mint(_amount) == 0, "Not enough to deposit");
      deposits[msg.sender][_cToken] += _amount;
      totalDeposits[_cToken] += _amount;
      emit Deposit(msg.sender, address(this), _cToken, _amount);
    }
    function setApproval(address _assetAddress, uint256 _amount, address _iEarnManager) public onlyAdmins {
      IERC20 assetContract = IERC20(_assetAddress);
      uint256 bal = assetContract.balanceOf(address(this));
      if (_amount > bal) {
        IIEarnManager(_iEarnManager).setApprovalForAll(_assetAddress, false);
      } else {
        return;
      }
    }
    function collectTokens(address _assetAddress) public onlyAdmins {
      require(approvedCallers[_assetAddress] == false, "Not a valid asset");

      if (_assetAddress == ethAddr) {
        msg.sender.transfer(address(this).balance);
      } else {
        uint256 amount = IERC20(_assetAddress).balanceOf(address(this));
        require(IERC20(_assetAddress).transfer(msg.sender, amount), "Transfer failed");
      }
    }
    function mintCollectedTkns(address _cToken, address _assetAddress, uint256 _amount) public onlyAdmins {
      _mintCollectedTkns(_cToken, _assetAddress, _amount);
    }
    function _mintCollectedTkns(address _cToken, address _assetAddress, uint256 _amount) internal {
      require(_amount > 0, "amount must be greater than 0");

      IERC20 assetContract = IERC20(_assetAddress);

      uint256 startingAllowance = assetContract.allowance(msg.sender, address(this));
      assetContract.approve(address(this), _amount.add(startingAllowance));

      uint256 startingBal = assetContract.balanceOf(address(this));

      if (_cToken == cEth) {
        ICEther(_cToken).mint.value(_amount)();
      } else {
        require(IEther(_cToken).accrueInterest() == 0, "error accruing interest on cToken");
        require(IEther(_cToken).mint(_amount) == 0, "error minting cToken");
      }

      uint256 endingBal = assetContract.balanceOf(address(this));

      uint256 actualAmountMinted = endingBal.sub(startingBal);

      emit Deposit(msg.sender, address(this), _assetAddress, actualAmountMinted);

      assetContract.approve(address(this), startingAllowance);
    }
    function enterMarket(address[] memory _assets) public onlyAdmins {
      IComptroller comptroller = IComptroller(comptrollerAddr);
      uint256[] memory results = comptroller.enterMarkets(_assets);
    }
    function withdrawCTkn(address _assetAddress, uint256 _amount) public {
      require(deposits[msg.sender][_assetAddress] != 0, "Nothing to Withdraw");
      uint256 amountToWithdraw = _amount < deposits[msg.sender][_assetAddress] ? _amount : deposits[msg.sender][_assetAddress];
      assert(CToken(_assetAddress).redeem(amountToWithdraw));
      deposits[msg.sender][_assetAddress] -= amountToWithdraw;
      totalDeposits[_assetAddress] -= amountToWithdraw;
      emit Withdrawal(msg.sender, address(this), _assetAddress, amountToWithdraw);
    }
    function exitMarket(address _ctoken) public onlyAdmins {
      IComptroller(comptrollerAddr).exitMarket(_ctoken);
    }
    function depositToken(address _assetAddress, address _iEarnManager, uint256 _amount) public onlyApprovedCaller {
      require(_assetAddress == ethAddr || _assetAddress == daiAddr || _assetAddress == usdcAddr, "unsupported asset");

      IERC20 _assetContract = IERC20(_assetAddress);

      if (_assetAddress == ethAddr) {
        _assetContract.approve(_iEarnManager, _amount);
      } else {
        _assetContract.transfer(_iEarnManager, _amount);
      }

      IIEarnManager _iEarnManagerContract = IIEarnManager(_iEarnManager);
      _iEarnManagerContract.depositToVault(_assetAddress, _amount);

      emit Deposit(msg.sender, _iEarnManager, _assetAddress, _amount);
    }
}


// dropped 1 malformed fragment(s) from the model output
