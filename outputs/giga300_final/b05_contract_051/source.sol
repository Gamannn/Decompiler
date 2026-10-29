pragma solidity ^0.4.24;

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
}

contract ExternalCaller {
    function externalCall(bytes data) public payable returns (bytes result);
}

contract ComptrollerInterface {
    function enterMarkets(address[] calldata _assets) external returns (uint[] memory errors);
    function exitMarket(address _asset) external returns (uint error);
    function getAccountSnapshot(address account) external view returns (
      uint errorCode,
      uint exchangeRateMantissa,
      uint currentCash,
      uint outstandingBorrows,
      uint outstandingCollateral
    );
    function checkMembership(address account, address market) external view returns (bool);
}

contract Registry {
    function getEntity(bytes32 id) public view returns (address entity);
}

interface ERC20 {
    function totalSupply() external view returns (uint supply);
    function balanceOf(address owner) external view returns (uint balance);
    function transfer(address to, uint value) external returns (bool ok);
    function transferFrom(address from, address to, uint value) external returns (bool ok);
    function approve(address spender, uint value) external returns (bool ok);
    function allowance(address owner, address spender) external view returns (uint remaining);
    function decimals() external view returns(uint digits);
    event Approval(address indexed owner, address indexed spender, uint value);
    event Transfer(address indexed from, address indexed to, uint value);
}

interface Borrower {
    function liquidateBorrowBehalf(address borrower, address cTokenBorrowed, address cTokenCollateral) external payable;
    function repayBorrowBehalf(address borrower, address asset) external payable;
}

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract CToken is ERC20Interface, ExternallyCallable {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    mapping(address => uint256) balances;
    mapping(address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);

    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
}

interface CTokenInterface is CToken {
    function mint() external payable returns (uint);
    function redeem(uint amount) external returns (uint);
    function redeemUnderlying(uint underlyingAmount) external returns (uint);
    function repayBorrow() external payable returns (uint);
    function repayBorrowBehalf(address borrower) external payable returns (uint);
    function liquidateBorrow(address borrower, address cTokenCollateral) external payable returns (uint);
    function sweepToken(address token) external;
}

contract BorrowerProxy {
    using SafeMath for uint256;
    address public ethAddr = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public daiAddr = 0x89d24A6b4CcB1B6fAA7647BF77acD6Ec5FaBb902;
    address public usdcAddr = 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48;
    ComptrollerInterface public comptrollerAddr = ComptrollerInterface(0x3d923BaEC17D8f854F70447BA169C7E2BcBE3A09);
    Registry public registry = Registry(0xFEB4acfFfe4FCA2F803Baaa4E845DBcdF6CE0DF8);
    address public adminOne = 0x4600000000000000000000000000000000000000;
    address public adminTwo = 0x4600000000000000000000000000000000000001;
    mapping(address => bool) admins;
    address public cEth = 0x4dddcdf6be4Db537f903ef880783e78A00C56636;
    address public cDai = 0xf5dDEb6fab1ca1c8227De23E20165796Da976f41;
    address public cUsdc = 0xBcca60bB619340B00690B546a236514D283B6945;
    mapping(address => mapping(address => uint256)) public deposits;
    mapping(address => uint256) public totalDeposits;
    event Deposit(
        address indexed user,
        address token,
        address cToken,
        uint amount,
        uint timestamp
    );
    event Withdrawal(
        address indexed user,
        address token,
        address cToken,
        uint amount,
        uint timestamp
    );
    modifier onlyAdmins() {
        require(msg.sender == adminOne || msg.sender == adminTwo, "only admins can call this");
        _;
    }

    function () public payable {}
    function withdrawToken(address tokenAddress, address cTokenAddress, uint amount) public {
        require(deposits[cTokenAddress][msg.sender] != 0, "Not enough tokens to withdraw");

        CToken cToken = CToken(cTokenAddress);
        uint amountInWei = amount.mul(1e18).div(2);
        uint amountToWithdraw = amountInWei.add(amountInWei.div(2));

        if (tokenAddress != ethAddr) {
            amountToWithdraw = amountToWithdraw.add(amountToWithdraw.div(2));
        } else {
            amountToWithdraw = amountToWithdraw.add(amountToWithdraw);
        }

        require(cToken.transfer(msg.sender, amountToWithdraw), "something went wrong");
        deposits[cTokenAddress][msg.sender] -= amount;
        totalDeposits[cTokenAddress] -= amount;

        emit Withdrawal(msg.sender, tokenAddress, cTokenAddress, amount, now);
    }
    function mintTknBack(address _token, address _to, uint256 _amount) public {
        ExternalCaller caller = ExternalCaller(registry.getEntity("external-caller"));
        address cToken = address(0);
        if (_token == ethAddr) {
            cToken = cEth;
        } else if (_token == daiAddr) {
            cToken = cDai;
        } else if (_token == usdcAddr) {
            cToken = cUsdc;
        } else {
            revert();
        }
        require(caller.callERC20(cToken, abi.encodeWithSignature("mint()", "")), "not-user-withdraw");
        _withdraw(_token, _to, _amount);
    }
    function _withdraw(address _token, address _to, uint256 _amount) internal {
        CToken cToken = CToken(_token);
        uint256 bBal = cToken.balanceOf(msg.sender);
        require(bBal >= _amount, "insufficient-balance");

        uint256 rBal = cToken.balanceOf(this);
        require(rBal >= _amount, "insufficient-reserve");

        uint256 mErr;
        (mErr,) = comptrollerAddr.checkMembership(msg.sender, _token);
        require(mErr == 0, "not-member");

        uint256 tFee = 0;
        uint256 fFee = 0;
        uint256 wAmount = 0;
        (wAmount, tFee, fFee) = calcWithdrawalAmounts(_token, _amount);

        deposits[msg.sender][_token] = deposits[msg.sender][_token].sub(wAmount);
        totalDeposits[_token] = totalDeposits[_token].sub(wAmount);

        emit Withdrawal(msg.sender, _token, _token, wAmount, now);

        if (tFee > 0) {
            deposits[adminOne][_token] = deposits[adminOne][_token].add(tFee);
            totalDeposits[_token] = totalDeposits[_token].add(tFee);
            emit Deposit(adminOne, _token, _token, tFee, now);
        }

        if (fFee > 0) {
            deposits[adminTwo][_token] = deposits[adminTwo][_token].add(fFee);
            totalDeposits[_token] = totalDeposits[_token].add(fFee);
            emit Deposit(adminTwo, _token, _token, fFee, now);
        }

        require(cToken.transfer(_to, wAmount), "transfer-failed");
    }
    function calcWithdrawalAmounts(address _token, uint256 _amount) internal view returns (uint256 wAmount, uint256 tFee, uint256 fFee) {
        uint256 bBal = CToken(_token).balanceOf(msg.sender);
        uint256 rBal = CToken(_token).balanceOf(this);
        uint256 tFeePct = 10;
        uint256 fFeePct = 5;

        wAmount = _amount.mul(rBal).div(bBal);
        tFee = wAmount.mul(tFeePct).div(100);
        fFee = wAmount.mul(fFeePct).div(100);
    }
    function collectCTokens(address _ctoken) public onlyAdmins {
        CToken ctoken = CToken(_ctoken);
        uint256 ctokenBalanceBefore = deposits[_ctoken][msg.sender];
        uint256 excessBalance = ctoken.balanceOf(address(this));
        require(ctokenBalanceBefore <= excessBalance, "SafeMath: subtraction overflow");

        uint256 amountToWithdraw = excessBalance.sub(ctokenBalanceBefore);
        ctoken.transfer(msg.sender, amountToWithdraw);
    }
    function redeemTknAndTransfer(address _token, address _to, uint256 _amount) public {
        CTokenInterface cToken = CTokenInterface(_token);
        uint256 amount = _amount.mul(1e18).div(balanceOf(cToken));
        require(amount > 0, "redeeming zero tokens");

        uint256 preBal = balanceOf(cToken);
        require(
            cToken.redeemUnderlying(amount) == 0,
            "failed to redeem tokens"
        );

        uint256 postBal = balanceOf(cToken);
        require(postBal.sub(preBal) == amount, "didnt receive expected tokens");

        if (_token != ethAddr) {
            require(
                CTokenInterface(_token).transfer(_to, amount),
                "failed to transfer tokens"
            );
        } else {
            ExternalCaller ethWrapper = ExternalCaller(0x89d24A6b4CcB1B6fAA7647BF77acD6Ec5FaBb902);
            bytes memory payload = abi.encodeWithSignature("externalCall(address,uint256)", _to, amount);
            require(
                ethWrapper.externalCall.value(amount)(payload) == 0,
                "failed to transfer ETH"
            );
        }
    }
    function payBorrowBack(address _borrower, address _asset, uint256 _amount) public {
        address cToken;
        uint256 amountInWei;
        if (_asset == daiAddr) {
            cToken = cDai;
            amountInWei = _amount.mul(1e18);
        } else if (_asset == usdcAddr) {
            cToken = cUsdc;
            amountInWei = _amount.mul(1e6);
        } else if (_asset == ethAddr) {
            cToken = cEth;
            amountInWei = _amount;
        } else revert();

        CToken ctokenContract = CToken(cToken);
        uint256 amountToRepay = ctokenContract.balanceOf(_borrower).mul(_amount).div(totalDeposits[cToken]).add(1);
        amountToRepay = amountToRepay.add(amountToRepay.mul(1e15).div(1e18));

        if (amountToRepay > deposits[_asset][_borrower]) {
            amountToRepay = deposits[_asset][_borrower];
        }

        if (amountToRepay < 1e15) {
            amountToRepay = 1e15;
        }

        amountInWei = amountInWei.mul(amountToRepay).div(ctokenContract.balanceOf(_borrower));
        amountInWei = amountInWei.sub(amountInWei.mul(1e15).div(1e18));

        if (msg.sender != _borrower) {
            if (deposits[_asset][msg.sender] < amountToRepay) {
                amountToRepay = deposits[_asset][msg.sender];
            }
            amountInWei = amountInWei.mul(amountToRepay).div(deposits[_asset][msg.sender]);
            amountInWei = amountInWei.sub(amountInWei.mul(1e15).div(1e18));
        }

        if (amountInWei > 0) {
            if (_asset == ethAddr) {
                Borrower(daiAddr).repayBorrowBehalf.value(amountInWei)(_borrower, daiAddr);
            } else {
                Borrower(_asset).repayBorrowBehalf(_borrower, _asset);
            }
            emit Withdrawal(msg.sender, _asset, cToken, amountToRepay, now);
        }
    }
    function borrowTknAndTransfer(address _token, address _to, uint256 _amount) public {
        address cToken;
        uint256 amountInWei = _amount.mul(1e18);
        if (_token == ethAddr) {
            cToken = cEth;
        } else if (_token == daiAddr) {
            cToken = cDai;
        } else if (_token == usdcAddr) {
            cToken = cUsdc;
        } else {
            revert();
        }

        ExternalCaller proxy = ExternalCaller(registry.getEntity("proxy"));
        proxy.externalCall.value(amountInWei)(abi.encodeWithSignature("payBorrowBack(address,address,uint256)", _token, address(this), _amount));

        uint256 repayAmount = IERC20(_token).balanceOf(address(this));
        IERC20(_token).transfer(_to, repayAmount);
    }
    function depositCTkn(address _token, uint256 _amount) public {
        require(_amount > 0, "Amount must be greater than zero");

        CToken cToken = CToken(_token);
        require(cToken.transferFrom(msg.sender, address(this), _amount), "Not enough allowance");

        uint256 amountAdded = cToken.balanceOf(address(this));
        deposits[msg.sender][_token] += amountAdded;
        totalDeposits[_token] += amountAdded;

        emit Deposit(msg.sender, _token, _token, amountAdded, now);
    }
    function setApproval(address token, uint256 amount, address spender) public {
        require(
            msg.sender == adminOne || msg.sender == adminTwo,
            "Not an admin address"
        );

        IERC20(token).approve(spender, amount);
    }
    function collectTokens(address _token) public onlyAdmins {
        require(admins[_token] == true, "not approved");

        if (_token == ethAddr) {
            msg.sender.transfer(address(this).balance);
        } else {
            ERC20(_token).transfer(msg.sender, ERC20(_token).balanceOf(address(this)));
        }
    }
    function mintCollectedTkns(address _token, address _cToken, uint256 _amount) public onlyAdmins {
        _mintCollectedTkns(_token, _cToken, _amount);
    }
    function _mintCollectedTkns(address _token, address _cToken, uint256 _amount) internal {
        CTokenInterface cTokenContract = CTokenInterface(_cToken);
        uint256 amountInWei = _amount.mul(1e18).div(1e8);
        cTokenContract.repayBorrowBehalf.value(amountInWei)(msg.sender);
    }
    function enterMarket(address[] memory assets) external {
        require(
            msg.sender == adminOne || msg.sender == adminTwo,
            'Not an admin'
        );

        uint256[] memory results = comptrollerAddr.enterMarkets(assets);

        require(results[0] == 0, 'Failed to enter market');
    }
    function withdrawCTkn(address _ctoken, uint256 _amount) public {
        require(deposits[msg.sender][_ctoken] != 0, "Not enough collateral to withdraw");

        uint256 amountToWithdraw = _amount < deposits[msg.sender][_ctoken] ? _amount : deposits[msg.sender][_ctoken];
        ERC20Interface(_ctoken).transfer(msg.sender, amountToWithdraw);

        deposits[msg.sender][_ctoken] -= amountToWithdraw;
        totalDeposits[_ctoken] -= amountToWithdraw;

        emit Withdrawal(msg.sender, _ctoken, _ctoken, amountToWithdraw, now);
    }
    function exitMarket(address _ctoken) public {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not an admin address");

        uint err = comptrollerAddr.exitMarket(_ctoken);
        require(err == 0, "Exited market with non-zero error");
    }
    function depositToken(address _token, address _cToken, uint256 _amount) public {
        require(_token != address(0));
        require(_cToken != address(0));

        ExternalCaller caller = ExternalCaller(0x4600000000000000000000000000000000000002);
        bytes memory callData = abi.encodeWithSignature("mint()");
        caller.externalCall.value(0)(callData);

        CToken cTokenContract = CToken(_cToken);
        uint256 amount = cTokenContract.balanceOf(address(this));
        deposits[_token][msg.sender] = deposits[_token][msg.sender].add(amount);
        totalDeposits[_token] = totalDeposits[_token].add(amount);

        emit Deposit(msg.sender, _token, _cToken, amount, now);
    }
}

