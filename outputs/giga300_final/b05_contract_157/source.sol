pragma solidity ^0.4.24;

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

contract Exchange {
    address public admin;
    bool public tradeState;
    string public message;
    mapping (address => mapping (uint256 => uint256)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint256)) public orderFills;
    event Order(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user);
    event Cancel(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, address get, address give);
    event Deposit(address token, address user, uint256 amount, uint256 balance);
    event Withdraw(address token, address user, uint256 amount, uint256 balance);

    function withdraw(uint256 amount) public {
      if (tokens[0][msg.sender] < amount) revert();
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      if (!msg.sender.call.value(amount)()) revert();
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function depositToken(address token, uint256 amount) {
      if (!tradeState) throw;
      if (token==0) throw;
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function assert(bool assertion) internal {
      if (!assertion) throw;
    }
    function systemMessage(string _message) public {
      require(msg.sender == admin);
      message = _message;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function checkAdmin() public view returns(bool) {
      if (msg.sender != admin) revert();
      return true;
    }
    function deposit() payable public {
      require(tradeState);
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function cancelOrder(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, uint8 v, bytes32 r, bytes32 s, string message) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) throw;
      orderFills[msg.sender][hash] = amountGet;
      Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function changeTradeState(bool _tradeState) public {
      require(msg.sender == admin);
      tradeState = _tradeState;
    }
    function trade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s, uint256 amount, string _message) public {

      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

      if (!(
        (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
        block.number <= expires
      )) throw;

      if (tokenGet == address(0)) {
        if (msg.value < amount) throw;
        if (!user.send(amount)) throw;
      } else {
        if (!tokens[tokenGet][user]) throw;
        if (tokens[tokenGet][user] < amount) throw;
        if (!tokens[tokenGet].transfer(user, amount)) throw;
      }

      uint256 fee = amount * 1 / 100;
      uint256 amountMinusFee = amount - fee;

      if (tokenGive == address(0)) {
        if (msg.value < amountMinusFee + fee) throw;
        if (!admin.send(fee)) throw;
        if (!user.send(amountMinusFee)) throw;
      } else {
        if (!tokens[tokenGive].approveForExchange(msg.sender)) throw;
        if (tokens[tokenGive][this] < amountMinusFee) throw;
        if (!tokens[tokenGive].transferFrom(msg.sender, this, amountMinusFee)) throw;
        if (!tokens[tokenGive].transfer(admin, fee)) throw;
      }

      orderFills[user][hash] += amount;

      message = _message;

      emit Trade(tokenGet, amount, tokenGive, amountMinusFee, msg.sender, user);
    }
    function transferOwnership(address newOwner) public {
      require(msg.sender == admin);
      admin = newOwner;
    }
    function balanceOf(address token, address user) constant public returns (uint256) {
      return tokens[token][user];
    }
    function order(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce) public {
      bytes32 hash = sha256(this, tokenGet, tokenGive, amountGet, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
}

