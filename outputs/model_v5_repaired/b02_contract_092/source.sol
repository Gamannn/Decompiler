pragma solidity ^0.4.24;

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

contract BitDex {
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

    function () public {
      revert();
    }
    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) public {

      if (!(orders[user][getHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] ||
              ecrecover(sha3("\x19Ethereum Signed Message:\n32", getHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)),v,r,s) == user)) revert();
      require(block.number <= expires);
      require(amountFill(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user) + amount > amountFill(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user));
      require(tokens[tokenGet][sender] >= amount && tokens[tokenGive][msg.sender] >= amount * amountGet / amountGive);

      tokens[tokenGet][sender] = safeSub(tokens[tokenGet][sender],amount);
      tokens[tokenGet][msg.sender] = safeAdd(tokens[tokenGet][msg.sender],amount * amountGet / amountGive);
      tokens[tokenGive][sender] = safeAdd(tokens[tokenGive][sender],amount);
      tokens[tokenGive][msg.sender] = safeSub(tokens[tokenGive][msg.sender],amount * amountGet / amountGive);

      tokens[tokenGet][user] = safeAdd(tokens[tokenGet][user],safeMul(amount,amountGet/tokenGive));
      tokens[tokenGive][user] = safeSub(tokens[tokenGive][user],safeMul(amount,amountGet/tokenGive));

      emit Trade(tokenGet, amount, tokenGive, amount * amountGet / amountGive, msg.sender, sender);
    }
    function getHash(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) pure internal returns (bytes32 hash) {
      return sha3(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) public {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) revert();
      orderFills[msg.sender][hash] = amountGet;
      emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function withdraw(uint amount) public {
      if (tokens[0][msg.sender] < amount) revert();
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      msg.sender.transfer(amount);
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function depositToken(address token, uint amount) public {

      if (token==0) revert();
      if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant public returns(uint) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function changeFeeMake(uint feeMake_) public {
      if (msg.sender != admin) revert();
      if (feeMake_ > feeMake) revert();
      feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public {
      if (msg.sender != admin) revert();
      if (feeRebate_ < feeRebate || feeRebate_ > feeTake) revert();
      feeRebate = feeRebate_;
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant returns(bool) {

      if (!(
        tokens[tokenGet][sender] >= amount &&
        availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s) >= amount
      )) return false;
      return true;
    }
    function changeFeeAccount(address feeAccount_) public {
      if (msg.sender != admin) revert();
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) public {
      if (msg.sender != admin) revert();
      if (feeTake_ > feeTake || feeTake_ < feeRebate) revert();
      feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public {
      if (msg.sender != admin) revert();
      admin = admin_;
    }
    function withdrawToken(address token, uint amount) public {
      if (token==0) revert();
      if (tokens[token][msg.sender] < amount) revert();
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) revert();
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable public {
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public {
      if (msg.sender != admin) revert();
      accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) constant public returns (uint) {
      return tokens[token][user];
    }
    function availableVolume(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant public returns(uint) {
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
