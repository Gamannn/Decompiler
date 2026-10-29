pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint a, uint b) internal pure returns (uint) {
        if (a == 0) {
            return 0;
        }
        uint c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }

    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }

    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {

  function totalSupply() constant public returns (uint256 supply) {}

  function balanceOf(address _owner) constant public returns (uint256 balance) {}

  function transfer(address _to, uint256 _value) public returns (bool success) {}

  function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {}

  function approve(address _spender, uint256 _value) public returns (bool success) {}

  function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {}

  event Transfer(address indexed _from, address indexed _to, uint256 _value);
  event Approval(address indexed _owner, address indexed _spender, uint256 _value);

  uint public decimals;
  string public name;
}

contract Exchange {
    address public admin;
    address public feeAccount;
    address public accountLevelsAddr;
    uint public feeMake;
    uint public feeTake;
    uint public feeRebate;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => bool) public whitelistedTokens;
    mapping (address => bool) public whitelistedUsers;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }
    modifier onlyWhitelistedToken(address token) {
        require(whitelistedTokens[token]);
        _;
    }
    modifier onlyWhitelistedUser(address user) {
        require(whitelistedUsers[user]);
        _;
    }

    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount) public onlyWhitelistedUser(msg.sender) onlyWhitelistedToken(tokenGet) onlyWhitelistedToken(tokenGive) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (!(
        (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
        block.number <= expires
        )) revert();
        uint feeMakeXfer;
        uint feeTakeXfer;
        uint feeRebateXfer;
        if (accountLevelsAddr != 0x0) {
            AccountLevels accountLevels = AccountLevels(accountLevelsAddr);
            uint accountLevel = accountLevels.accountLevel(user);
            if (accountLevel == 1) {
                feeRebateXfer = SafeMath.div(SafeMath.mul(amount, feeRebate), 1 ether);
            } else if (accountLevel == 2) {
                feeRebateXfer = 0;
            }
            feeMakeXfer = SafeMath.div(SafeMath.mul(amount, feeMake), 1 ether);
            feeTakeXfer = SafeMath.div(SafeMath.mul(amount, feeTake), 1 ether);
        } else {
            feeMakeXfer = SafeMath.div(SafeMath.mul(amount, feeMake), 1 ether);
            feeTakeXfer = SafeMath.div(SafeMath.mul(amount, feeTake), 1 ether);
        }
        uint feeXfer = SafeMath.add(feeMakeXfer, feeTakeXfer);
        uint amountFee = SafeMath.sub(amount, feeXfer);
        uint amountMaker = SafeMath.sub(amount, feeTakeXfer);
        tokens[tokenGet][msg.sender] = SafeMath.sub(tokens[tokenGet][msg.sender], amount);
        tokens[tokenGet][user] = SafeMath.add(tokens[tokenGet][user], amountFee);
        tokens[tokenGive][user] = SafeMath.sub(tokens[tokenGive][user], SafeMath.div(SafeMath.mul(amount, amountGive), amountGet));
        tokens[tokenGive][msg.sender] = SafeMath.add(tokens[tokenGive][msg.sender], SafeMath.sub(SafeMath.div(SafeMath.mul(amount, amountGive), amountGet), feeRebateXfer));

        emit Trade(tokenGet, amount, tokenGive, SafeMath.div(SafeMath.mul(amount, amountGive), amountGet), user, msg.sender);
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public onlyWhitelistedUser(msg.sender) onlyWhitelistedToken(tokenGet) onlyWhitelistedToken(tokenGive) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        orders[msg.sender][hash] = true;
        emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) throw;
        orderFills[msg.sender][hash] = amountGet;
        Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function addWhitelistedUserAddr(address user) public onlyAdmin {
        require(user != 0 && !whitelistedUsers[user]);
        whitelistedUsers[user] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant returns(uint) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        return orderFills[user][hash];
    }
    function withdraw(uint amount) public {
        if (tokens[0][msg.sender] < amount) revert();
        tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
        msg.sender.transfer(amount);
        emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function depositToken(address token, uint amount) public onlyWhitelistedToken(token) onlyWhitelistedUser(msg.sender) {
        if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
        tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
        emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function changeFeeMake(uint feeMake_) public onlyAdmin {
        feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public onlyAdmin {

        if (feeRebate_ > feeTake) revert();
        feeRebate = feeRebate_;
    }
    function removeWhitelistedTokenAddr(address token) public onlyAdmin {
        if (token != 0 && !whitelistedTokens[token]) revert();
        whitelistedTokens[token] = false;
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant public returns(bool) {
        if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) return false;
        if (!whitelistedUsers[user] || (!whitelistedUsers[sender] && sender != feeAccount)) return false;
        if (!(
        ecrecover(keccak256(this, user, tokenGet, amountGet, tokenGive, amountGive, expires, nonce),v,r,s) == user &&
        block.number <= expires
        )) return false;
        uint feeMakeXfer = safeMul(amount, feeMake) / (1 ether);
        uint feeTakeXfer = safeMul(amount, feeTake) / (1 ether);
        uint feeRebateXfer = 0;
        if (sender == feeAccount) {
            feeRebateXfer = safeMul(amount, feeRebate) / (1 ether);
        }
        return safeAdd(tokens[tokenGet][sender], safeSub(amount, safeAdd(feeMakeXfer, feeRebateXfer))) >= amountGet &&
        safeAdd(tokens[tokenGive][sender], safeAdd(feeTakeXfer, feeRebateXfer)) >= amountGive;
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function changeFeeAccount(address feeAccount_) public onlyAdmin {
        if (feeAccount_ == 0) revert();
        feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) public onlyAdmin {
        if (feeTake_ < feeRebate) revert();
        feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public onlyAdmin {
        if (admin_ == 0 || admin_ == admin) revert();
        admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) public onlyAdmin {
        require(token != 0 && !whitelistedTokens[token]);
        whitelistedTokens[token] = true;
    }
    function withdrawToken(address token, uint amount) public {
        if (token==0) revert();
        if (tokens[token][msg.sender] < amount) revert();
        tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
        if (!Token(token).transfer(msg.sender, amount)) revert();
        emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function removeWhitelistedUserAddr(address user) onlyAdmin public {
        require(user != 0x0 && whitelistedUsers[user]);
        delete whitelistedUsers[user];
    }
    function deposit() payable onlyWhitelistedUser(msg.sender) public {
        tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
        emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public onlyAdmin {
        accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) view public returns (uint) {
        return tokens[token][user];
    }
    function availableVolume(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant public returns(uint) {
        if (!whitelistedUsers[user] || !(
        whitelistedTokens[tokenGet] &&
        whitelistedTokens[tokenGive])) return 0;
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (!(
        (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
        block.number <= expires
        )) return 0;
        uint available1 = safeSub(amountGet, orderFills[user][hash]);
        uint available2 = safeMul(tokens[tokenGive][user], amountGet) / amountGive;
        if (available1<available2) return available1;
        return available2;
    }
}

