pragma solidity ^0.4.18;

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

contract BitcraticDEX {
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

    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount) public {

      require(whitelistedUsers[msg.sender]);
      require(whitelistedTokens[tokenGet] && whitelistedTokens[tokenGive]);
      require(block.number <= expires);
      require(Signed.orderValid(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s));
      require(amount <= availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s));

      bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

      orderFills[user][hash] = SafeMath.add(orderFills[user][hash], amount);

      Trade(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, msg.sender);

      tokens[tokenGet][msg.sender] = SafeMath.sub(tokens[tokenGet][msg.sender], amount);
      tokens[tokenGet][user] = SafeMath.add(tokens[tokenGet][user], amount);

      tokens[tokenGive][user] = SafeMath.sub(tokens[tokenGive][user], SafeMath.mul(amount, amountGive) / amountGet);
      tokens[tokenGive][msg.sender] = SafeMath.add(tokens[tokenGive][msg.sender], SafeMath.mul(amount, amountGive) / amountGet);
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
      if (!whitelistedUsers[msg.sender]) revert();
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) revert();
      bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) public {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) revert();
      orderFills[msg.sender][hash] = amountGet;
      emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function addWhitelistedUserAddr(address userAddr) public {
      if (msg.sender != admin) revert();
      if (userAddr == 0x0 || whitelistedUsers[userAddr]) revert();
      whitelistedUsers[userAddr] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant returns(uint) {
      if (!whitelistedUsers[user]) throw;
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      return orderFills[user][sha3(tokenGet, amountGet, tokenGive, amountGive, expires, nonce)];
    }
    function withdraw(uint amount) public {
      if (tokens[0][msg.sender] < amount) revert();
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      msg.sender.transfer(amount);
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function depositToken(address token, uint amount) payable {
      if (token==0 || !whitelistedTokens[token]) throw;
      if (!whitelistedUsers[msg.sender]) throw;
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function changeFeeMake(uint feeMake_) public {
      if (msg.sender != admin) revert();
      feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public {
      if (msg.sender != admin) revert();
      if (feeRebate_ > feeTake) revert();
      feeRebate = feeRebate_;
    }
    function removeWhitelistedTokenAddr(address _token) public {
      if (msg.sender != admin) revert();
      if (_token != 0 && !whitelistedTokens[_token]) revert();
      whitelistedTokens[_token] = false;
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant returns(bool) {

      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
      if (!whitelistedUsers[user] || !whitelistedUsers[sender]) throw;
      if (tokens[tokenGet][this] < amountGet) throw;
      if (!validateOrder(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s)) return false;
      uint available1 = availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, amount, sender);
      if (available1 < amount) return false;
      uint available2 = availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, safeSub(amount, available1), sender);
      return available2 >= amount;
    }
    function validateOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant returns(bool) {
      if (!(
        tokens[tokenGet][user] >= amountGet &&
        availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s, 0, 0x0) > 0
      )) return false;
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return (
        (expires == 0 || block.number <= expires) &&
        ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user
      );
    }
    function changeFeeAccount(address feeAccount_) public {
      if (msg.sender != admin) revert();
      if (feeAccount_ == 0) revert();
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) public {
      if (msg.sender != admin) revert();
      if (feeTake_ < feeRebate) revert();
      feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public {
      if (msg.sender != admin) revert();
      if (admin_ == 0x0 || admin_ == admin) revert();
      admin = admin_;
    }
    function addWhitelistedTokenAddr(address _token) public {
      require(msg.sender == admin && _token != 0x0 && !whitelistedTokens[_token]);
      whitelistedTokens[_token] = true;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function removeWhitelistedUserAddr(address user) public {
      if (msg.sender != admin) revert();
      if (user == 0 || whitelistedUsers[user]) revert();
      whitelistedUsers[user] = false;
    }
    function deposit() payable {
      if (!whitelistedUsers[msg.sender]) throw;
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public {
      if (msg.sender != admin) revert();
      accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) constant returns (uint) {
      return tokens[token][user];
    }
    function availableVolume(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant public returns(uint) {
      if (!whitelistedUsers[user]) throw;
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) throw;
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
    function safeMul(uint a, uint b) internal returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
}

