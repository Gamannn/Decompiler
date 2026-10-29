pragma solidity ^0.4.11;

contract Token {

  function totalSupply() constant returns (uint256 supply) {}

  function balanceOf(address _owner) constant returns (uint256 balance) {}

  function transfer(address _to, uint256 _value) returns (bool success) {}

  function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

  function approve(address _spender, uint256 _value) returns (bool success) {}

  function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

  event Transfer(address indexed _from, address indexed _to, uint256 _value);
  event Approval(address indexed _owner, address indexed _spender, uint256 _value);

  uint public decimals;
  string public name;
}

contract Exch {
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

    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) {

      if (!whitelistedUsers[sender]) throw;
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      if (safeBlockNumber() > expires) throw;
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(
        (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
        safeAdd(orderFills[user][hash], amount) <= amountGet
      )) throw;
      orderFills[user][hash] = safeAdd(orderFills[user][hash], amount);

      var feeMakeXfer = safeMul(amount, feeMake);
      var feeRebateXfer = safeMul(amount, feeRebate);
      var feeTakeXfer = safeMul(amount, feeTake);

      if (feeAccount != 0x0) {
        if (AccountLevels(accountLevelsAddr).level(user) == 1) feeTakeXfer = safeMul(amount, feeRebate);
        else if (AccountLevels(accountLevelsAddr).level(user) == 2) ;
        else feeTakeXfer = safeMul(amount, feeRebate);
      }

      tokens[tokenGet][sender] = safeSub(tokens[tokenGet][sender], safeAdd(amount, feeMakeXfer));
      tokens[tokenGet][user] = safeAdd(tokens[tokenGet][user], safeSub(amount, feeRebateXfer));
      tokens[tokenGive][user] = safeAdd(tokens[tokenGive][user], safeDiv(safeMul(amount, feeTakeXfer), 1 ether));
      tokens[tokenGive][this] = safeAdd(tokens[tokenGive][this], safeSub(amount, feeTakeXfer));

      Trade(tokenGet, amount, tokenGive, safeSub(amount, feeRebateXfer), sender, user, safeDiv(safeMul(amount, feeTakeXfer), 1 ether));
    }
    function safeBlockNumber() internal returns (uint) {
      return block.number;
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function safeMul(uint a, uint b) internal returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
      assert(b > 0);
      uint c = a / b;
      assert(a == b * c + a % b);
      return c;
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function assert(bool assertion) internal {
      if (!assertion) throw;
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) {
      if (!whitelistedUsers[msg.sender]) throw;
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) throw;
      orderFills[msg.sender][hash] = amountGet;
      Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function addWhitelistedUserAddr(address userAddr) {
      if (msg.sender != admin) throw;
      if (userAddr == 0 || whitelistedUsers[userAddr]) throw;
      whitelistedUsers[userAddr] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant returns(uint) {
      if (!whitelistedUsers[user]) throw;
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      return orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)];
    }
    function withdraw(uint amount) {
      if (tokens[0][msg.sender] < amount) throw;
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      if (!msg.sender.call.value(amount)()) throw;
      Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function depositToken(address token, uint amount) {

      if (token==0) throw;
      if (!whitelistedTokens[token]) throw;
      if (!whitelistedUsers[msg.sender]) throw;
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function changeFeeMake(uint feeMake_) {
      if (msg.sender != admin) throw;
      feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) {
      if (msg.sender != admin) throw;
      if (feeRebate_ > feeTake) throw;
      feeRebate = feeRebate_;
    }
    function removeWhitelistedTokenAddr(address token) {
      if (msg.sender != admin) throw;
      if (token != 0 && !whitelistedTokens[token]) throw;
      whitelistedTokens[token] = false;
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant returns(bool) {

      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      if (!whitelistedUsers[user] || (!whitelistedUsers[tokenGet] && !whitelistedUsers[tokenGive])) throw;
      if (tokens[tokenGet][sender] < amount) throw;
      if (!isTradeValid(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, amount)) return false;
      return true;
    }
    function isTradeValid(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount) constant returns(bool) {
      if (!(
        tokens[tokenGet][user] >= amount &&
        availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, amount) >= amount
      )) return false;
      return true;
    }
    function changeFeeAccount(address feeAccount_) {
      if (msg.sender != admin) throw;
      if (feeAccount_ == 0) throw;
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) {
      if (msg.sender != admin) throw;
      if (feeTake_ < feeRebate) throw;
      feeTake = feeTake_;
    }
    function changeAdmin(address admin_) {
      if (msg.sender != admin) throw;
      if (admin_ == 0 || admin_ == admin) throw;
      admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) {
      if (msg.sender != admin) throw;
      if (token == 0 || whitelistedTokens[token]) throw;
      whitelistedTokens[token] = true;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function removeWhitelistedUserAddr(address user) {
      if (msg.sender != admin) throw;
      if (user == 0x0 || whitelistedUsers[user]) throw;
      whitelistedUsers[user] = false;
    }
    function deposit() payable {
      if (!whitelistedUsers[msg.sender]) throw;
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) {
      if (msg.sender != admin) throw;
      accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) constant returns (uint) {
      return tokens[token][user];
    }
    function availableVolume(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant returns(uint) {
      if (!whitelistedUsers[user]) throw;
      if (!(whitelistedTokens[tokenGet] && whitelistedTokens[tokenGive])) throw;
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

