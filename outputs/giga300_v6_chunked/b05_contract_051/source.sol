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

interface ERC20Interface {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Decompiled {
    event CollectedTokensMinted(address indexed to, address indexed ctoken, uint256 collectedBalance, uint256 tokensMinted);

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
    function mintCollectedTkns(address _ctoken, address _to, uint256 _minTokensOut) external {
        require(msg.sender == adminOne || msg.sender == adminTwo, "Not admin address");

        _mintCollectedTkns(_ctoken, _to, _minTokensOut);
    }
    function daiAddr() public view returns (address) {
        return daiAddress;
    }
    function _mintCollectedTkns(address _ctoken, address _to, uint256 _minTokensOut) internal {
        CTokenInterface ctoken = CTokenInterface(_ctoken);
        uint256 collectedBalance = ctoken.balanceOf(address(this));
        require(collectedBalance >= _minTokensOut, "Insufficient collected tokens");

        uint256 tokensToMint = ctoken.exchangeRateStored().mul(collectedBalance).div(1e18);
        require(tokensToMint >= _minTokensOut, "Insufficient collected tokens");

        ctoken.redeemUnderlying(_to, collectedBalance);
        emit CollectedTokensMinted(_to, _ctoken, collectedBalance, tokensToMint);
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
        return usdcAddr_;
    }
    function cDai() public view returns (address) {
        return cDai_;
    }
    function cEth() public view returns (address) {
        return cEth_;
    }
    function ethAddr() public view returns (address) {
        return registry().ethAddr();
    }
    function cUsdc() public view returns (address) {
        return registry().cUsdc();
    }
    function adminOne() public view returns (address) {
        return registry().adminOne();
    }
    function totalDeposits(address _tkn) public view returns (uint256) {
        return deposits(_tkn)[address(0)];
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


// dropped 2 malformed fragment(s) from the model output
