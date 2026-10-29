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

contract Bitcratic {
    address public admin;
    address public feeAccount;
    address public accountLevelsAddr;
    uint public feeMake;
    uint public feeTake;
    uint public feeRebate;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);

    function() {
      throw;
    }
    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) {

      if (!(
        (orders[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)),v,r,s) == user) &&
        block.number <= expires &&
        safeAdd(orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)], amount) <= amountGet
      )) throw;
      tradeBalances(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, amount, sender);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function tradeBalances(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) private {
      var feeMakeXfer = safeMul(amount, feeMake) / (1 ether);
      var feeTakeXfer = safeMul(amount, feeTake) / (1 ether);
      var feeRebateXfer = 0;
      if (accountLevelsAddr != 0x0) {
        var accountLevel = AccountLevels(accountLevelsAddr).get(sender);
        if (accountLevel==1) {
          feeRebateXfer = safeMul(amount, feeRebate) / (1 ether);
        }
        if (accountLevel==2) {
          feeRebateXfer = 0;
        }
      }

      var amountMaker = safeSub(amount, feeTakeXfer);
      var amountTaker = safeSub(amount, feeMakeXfer);

      if (feeRebateXfer>0) {
        amountMaker = safeAdd(amountMaker, feeRebateXfer);
      }

      tokens[tokenGet][sender] = safeSub(tokens[tokenGet][sender], amount);
      tokens[tokenGet][user] = safeAdd(tokens[tokenGet][user], amountMaker);
      tokens[tokenGet][feeAccount] = safeAdd(tokens[tokenGet][feeAccount], safeSub(safeAdd(amountTake, feeTakeXfer), feeRebateXfer));
      tokens[tokenGive][user] = safeAdd(tokens[tokenGive][user], safeMul(amount, (1 ether)/amountGive));

      Trade(tokenGet, amountMaker, tokenGive, safeMul(amount, (1 ether)/amountGive), sender, user);
    }
    function assert(bool assertion) internal {
      if (!assertion) throw;
    }
    function safeMul(uint a, uint b) internal returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) {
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
    function withdraw(uint amount) {
      if (tokens[0][msg.sender] < amount) throw;
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      if (!msg.sender.call.value(amount)()) throw;
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function depositToken(address token, uint amount) {

      if (token==0) throw;
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant returns(uint) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function changeFeeMake(uint feeMake_) {
      if (msg.sender != admin) throw;
      if (feeMake_ > feeMake) throw;
      feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) {
      if (msg.sender != admin) throw;
      if (feeRebate_ < feeRebate || feeRebate_ > feeTake) throw;
      feeRebate = feeRebate_;
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant returns(bool) {
      if (!(
        tokens[tokenGet][sender] >= amount &&
        availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s) >= amount
      )) return false;
      return true;
    }
    function changeFeeAccount(address feeAccount_) {
      if (msg.sender != admin) throw;
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) {
      if (msg.sender != admin) throw;
      if (feeTake_ > feeTake || feeTake_ < feeRebate) throw;
      feeTake = feeTake_;
    }
    function changeAdmin(address admin_) {
      if (msg.sender != admin) throw;
      admin = admin_;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable {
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

