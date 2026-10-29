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
    uint public feeTake;
    address etherAddress = 0x0;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);

    function () {
      throw;
    }
    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) {

      if (!(
        (orders[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)),v,r,s) == user) &&
        block.number <= expires &&
        safeAdd(orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)], amount) <= amountGet &&
        safeMul(amount, amountGive) / amountGet < tokens[tokenGive][sender]
      )) throw;
      tradeBalances(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, amount, sender, true);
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
    function tradeBalances(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender, bool doTrade) private {
      var fee = safeMul(amount, feeTake);
      var taxAmount = safeSub(safeDiv(safeMul(amount, 100), 98), fee);

      if (doTrade) {
        tokens[tokenGet][sender] = safeSub(tokens[tokenGet][sender], safeAdd(amount, taxAmount));
        tokens[tokenGet][user] = safeAdd(tokens[tokenGet][user], amount);
        tokens[tokenGive][sender] = safeAdd(tokens[tokenGive][sender], safeDiv(safeMul(amount, amountGive) / amountGet, 100));
        tokens[tokenGive][feeAccount] = safeAdd(tokens[tokenGive][feeAccount], fee);
      }

      orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] = safeAdd(orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)], amount);
      Trade(tokenGet, amount, tokenGive, safeDiv(safeMul(amount, amountGive) / amountGet, 100), sender, user);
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
      if (tokens[etherAddress][msg.sender] < amount) throw;
      tokens[etherAddress][msg.sender] = safeSub(tokens[etherAddress][msg.sender], amount);
      if (!msg.sender.call.value(amount)()) throw;
      Withdraw(etherAddress, msg.sender, amount, tokens[etherAddress][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function depositToken(address token, uint amount) {

      if (token==0) throw;
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function assert(bool assertion) internal {
      if (!assertion) throw;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant returns(uint) {
      var hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function sha256(address a, address b, uint c, address d, uint e, uint f, uint g) internal constant returns (uint) {
      return uint(sha3(a, b, keccak256(c), d, e, f, g));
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
      FeeAccountChanged(feeAccount, feeAccount_);
      feeAccount = feeAccount_;
    }
    function FeeAccountChanged(address indexed previousFeeAccount, address indexed newFeeAccount);
    function changeFeeTake(uint feeTake_) {
      if (msg.sender != admin) throw;
      if (feeTake_ < 1 finney) throw;
      FeeTakenChanged(feeTake, feeTake_);
      feeTake = feeTake_;
    }
    function FeeTakenChanged(uint previousFeeTake, uint newFeeTake);
    function changeAdmin(address admin_) {
      if (msg.sender != admin) throw;
      AdminChanged(admin, admin_);
      admin = admin_;
    }
    function AdminChanged(address previousAdmin, address newAdmin);
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable {
      tokens[etherAddress][msg.sender] = safeAdd(tokens[etherAddress][msg.sender], msg.value);
      Deposit(etherAddress, msg.sender, msg.value, tokens[etherAddress][msg.sender]);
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

