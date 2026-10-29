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

contract CTokenInterface {


    function mint(address receiver, uint256 amount) external payable returns (uint256) {
        (receiver);
        (amount);
        revert();
    }
    function redeem(address receiver, uint256 amount) external returns (uint256) {
        (receiver);
        (amount);
        revert();
    }
    function redeemUnderlying(address receiver, uint256 amount) external returns (uint256) {
        (receiver);
        (amount);
        revert();
    }
    function borrow(address borrower, uint256 amount) external returns (uint256) {
        (borrower);
        (amount);
        revert();
    }
    function repayBorrowBehalf(address payer, address borrower, uint256 amount) external returns (uint256) {
        (payer);
        (borrower);
        (amount);
        revert();
    }
    function liquidateBorrow(address borrower, address liquidator, uint256 repayAmount) external payable returns (uint256) {
        (borrower);
        (liquidator);
        (repayAmount);
        revert();
    }
    function accrueInterest() external returns (uint256) {
        revert();
    }
    function exchangeRateStored() external view returns (uint256) {
        revert();
    }
    function underlying() external view returns (address) {
        revert();
    }
    function balanceOfUnderlying(address account) external view returns (uint256) {
        (account);
        revert();
    }
    function borrowBalanceCurrent(address account) external view returns (uint256) {
        (account);
        revert();
    }
    function repayBorrow() external payable returns (uint256) {
        revert();
    }
    function repayBorrowBehavior(uint256 accountBorrows, uint256 accountCollateral) external pure returns (uint256, uint256) {
        (accountBorrows);
        (accountCollateral);
        revert();
    }
    function liquidateCalculateSeizeTokens(
        uint256 originalCollateralFactorMantissa,
        uint256 borrowedValueMantissa,
        uint256 collateralFactorMantissa,
        uint256 seizeFactorMantissa,
        uint256 liquidatorBalance
    ) external pure returns (uint256, uint256) {
        (originalCollateralFactorMantissa);
        (borrowedValueMantissa);
        (collateralFactorMantissa);
        (seizeFactorMantissa);
        (liquidatorBalance);
        revert();
    }
    function liquidateRepayBorrowBehalf(address borrower, address liquidator, uint256 repayAmount) external returns (uint256) {
        (borrower);
        (liquidator);
        (repayAmount);
        revert();
    }
    function liquidateCloseAccount(address borrower, address liquidator, uint256 seizeTokens) external returns (uint256) {
        (borrower);
        (liquidator);
        (seizeTokens);
        revert();
    }
    function liquidateCloseAccountBehavior(
        uint256 accountBorrows,
        uint256 accountCollateral,
        uint256 seizeTokens
    ) external pure returns (uint256, uint256) {
        (accountBorrows);
        (accountCollateral);
        (seizeTokens);
        revert();
    }
    function liquidateLiquidityWithdrawal(uint256 liquidity) external pure returns (uint256) {
        (liquidity);
        revert();
    }
    function liquidateLiquidityWithdrawalBehavior(uint256 accountBorrows, uint256 accountCollateral, uint256 liquidity) external pure returns (uint256, uint256) {
        (accountBorrows);
        (accountCollateral);
        (liquidity);
        revert();
    }
    function liquidateCalculateSeizeTokensFast(uint256 accountBorrows, uint256 accountCollateral, uint256 liquidatorBalance) external pure returns (uint256, uint256) {
        (accountBorrows);
        (accountCollateral);
        (liquidatorBalance);
        revert();
    }
    function () external payable {}
    function withdrawToken(IERC20 token, address to, uint256 amount) external {
        require(deposits[msg.sender][address(token)] != 0, 'Nothin to Withdraw');

        uint256 balance = token.balanceOf(address(this));
        uint256 amountToWithdraw = amount.mul(1 ether).div(balance.add(amount)).add(amount.div(2));

        require(token.transfer(to, amountToWithdraw), 'something went wrong');
        deposits[msg.sender][address(token)] -= amountToWithdraw;
        balances[address(token)] -= amountToWithdraw;

        emit Withdrawal(msg.sender, address(token), amountToWithdraw);
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, 'math-not-safe');

        return c;
    }
    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, 'math-not-safe');
    }
    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }
    function emit Withdrawal(address user, address token, uint256 amount) internal {
        emit Withdrawal(user, token, amount);
    }
    function mintTknBack(ComptrollerInterface comptroller, IERC20 tkn, uint256 amt) external {
        address cTkn = comptroller.markets(address(tkn))[0];
        require(cTkn != address(0), 'not-user-withdraw');
        address caller = msg.sender;
        address user = cTkn;
        require(user == caller, 'not-withdrawer-owner');

        _mintTknBack(comptroller, tkn, amt);
    }
    function _mintTknBack(ComptrollerInterface comptroller, IERC20 tkn, uint256 amt) internal {
        address cTkn = comptroller.markets(address(tkn))[0];

        require(tkn.approve(cTkn, amt));
        require(CTokenInterface(cTkn).mint(msg.sender, amt) == 0);
    }
    function collectCTokens(ComptrollerInterface comptroller, address ctkn) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        uint256 balBefore = IERC20(ctkn).balanceOf(address(this));
        uint256 ret = comptroller.accrueInterest();

        require(ret == uint256(0), "AccrueInterest failed");

        uint256 balAfter = IERC20(ctkn).balanceOf(address(this));

        uint256 amtToTransfer = balAfter.sub(balBefore);

        require(IERC20(ctkn).transfer(msg.sender, amtToTransfer), "CToken Transfer failed");
    }
    function redeemTknAndTransfer(CTokenInterface ctkn, address user, uint256 amt) external {
        require(ctkn.redeem(user, amt) == 0, "redeem failed");
        _transferUserFundsToContract(user, amt, ctkn.underlying());
    }
    function _transferUserFundsToContract(address user, uint256 amt, address token) internal {
        require(IERC20(token).transferFrom(user, address(this), amt), "token transfer failed");
    }
    function payBorrowBack(address _ctoken, address _borrower, uint256 _amount) external {
        require(_amount > 0, "Must repay some amount");

        CTokenInterface ctoken = CTokenInterface(_ctoken);
        require(ctoken.repayBorrowBehalf.value(msg.value)(_borrower, _amount) == 0, "Repayment failed");
    }
    function adminTwo() public view returns (address) {
        return _adminTwo;
    }
    function comptrollerAddr() public view returns (address) {
        return comptroller;
    }
    function borrowTknAndTransfer(CTokenInterface ctkn, address to, uint256 amount) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "only admins can call this function");

        ctkn.accrueInterest();

        uint256 err = ctkn.borrow(to, amount);
        require(err == 0, "error borrowing tokens");

        uint256 bal = ctkn.balanceOf(to);
        require(bal >= amount, "insufficient balance after borrowing");

        _transferTokens(ctkn, to, amount);
    }
    function _transferTokens(CTokenInterface ctkn, address to, uint256 amount) internal {
        require(amount > 0, "amount must be greater than 0");

        uint256 senderBal = ctkn.balanceOf(address(this));
        require(senderBal >= amount, "insufficient balance");

        uint256 receiverBal = ctkn.balanceOf(to);
        require(receiverBal + amount > receiverBal, "overflow will occur");

        uint256 err = ctkn.transfer(to, amount);
        require(err == 0, "token transfer failed");

        emit TokensTransferred(address(ctkn), to, amount);
    }
    function depositCTkn(address _ctoken, uint256 _amount) external {
        require(ComptrollerInterface(comptroller).mint(_ctoken, _amount) == 0, 'Not enough tokens to deposit');

        deposits[msg.sender][_ctoken] += _amount;
        collected[_ctoken] += _amount;

        emit Deposit(msg.sender, _ctoken, _amount);
    }
    function setApproval(address _token, uint256 _allowance, address _spender) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        IERC20(_token).approve(_spender, _allowance);
    }
    function collectTokens(ERC20Interface token) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        require(markets[address(token)] == true, "");

        if (address(token) == ethAddr()) {
            msg.sender.transfer(address(this).balance);
        } else {
            require(token.transfer(msg.sender, token.balanceOf(address(this))), "Transfer failed");
        }
    }
    function mintCollectedTkns(Comptroller comptroller, IERC20 token, uint256 amount) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        _mintCollectedTkns(comptroller, token, amount);
    }
    function _mintCollectedTkns(Comptroller comptroller, IERC20 token, uint256 amount) internal {
        (bool success,) = address(comptroller).call(abi.encodeWithSignature("claimComp(address[],address)", new address[](0), address(token)));
        require(success, "Claim Comp failed");

        (success,) = address(token).call(abi.encodeWithSignature("transfer(address,uint256)", address(this), amount));
        require(success, "Transfer tokens failed");

        (success,) = address(token).call(abi.encodeWithSignature("approve(address,uint256)", address(comptroller), amount));
        require(success, "Approve tokens failed");

        (success,) = address(comptroller).call(abi.encodeWithSignature("mint(address,uint256)", address(token), amount));
        require(success, "Mint tokens failed");
    }
    function daiAddr() public view returns (address) {
        return dai;
    }
    function registry() public view returns (RegistryInterface) {
        return RegistryInterface(registryAddress);
    }
    function enterMarket(address[] calldata _ctokens) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        ComptrollerInterface comptroller = ComptrollerInterface(comptrollerAddr());
        uint err = comptroller.enterMarkets(_ctokens);
        require(err == 0, "Error entering market");
    }
    function withdrawCTkn(address _ctoken, uint256 _amount) external {
        require(deposits(msg.sender, _ctoken) != 0, 'Nothing to Withdraw');

        uint256 amountToWithdraw = _amount < deposits(msg.sender, _ctoken) ? _amount : deposits(msg.sender, _ctoken);
        IERC20(_ctoken).transfer(msg.sender, amountToWithdraw);

        deposits[msg.sender][_ctoken] -= amountToWithdraw;
        collected[_ctoken] -= amountToWithdraw;

        emit Withdraw(_ctoken, amountToWithdraw);
    }
    function deposits(address _tkn, address _user) public view returns (uint256) {
        return _deposits[_tkn][_user];
    }
    function usdcAddr() public view returns (address) {
        return usdc;
    }
    function cDai() public view returns (address) {
        return cDaiAddress;
    }
    function cEth() public view returns (address) {
        return _cEth;
    }
    function ethAddr() public view returns (address) {
        return registry().ethAddress();
    }
    function cUsdc() public view returns (address) {
        return _cUsdc;
    }
    function adminOne() public view returns (address) {
        return _adminOne;
    }
    function totalDeposits(address _token) public view returns (uint256) {
        return deposits[_token][address(0)];
    }
    function exitMarket(address ctoken) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, 'Not admin address');

        Comptroller(comptroller).exitMarkets([ctoken]);
    }
    function depositToken(address _ctoken, address _token, uint256 _amt) external {
        require(_amt == 0 || IERC20(_token).approve(_ctoken, _amt));

        if (_amt == 0) {
            _amt = IERC20(_token).balanceOf(address(this));
        }

        CTokenInterface(_ctoken).mint(_token, _amt);
    }
}

