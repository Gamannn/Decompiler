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

contract Exchange {
    address public admin;
    bool public tradeState;
    string public message;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyAdmin() {
        if (msg.sender != admin) throw;
        _;
    }

    function withdraw(uint amount) {
        if (tokens[0][msg.sender] < amount) throw;
        tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
        if (!msg.sender.call.value(amount)()) throw;
        Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function depositToken(address token, uint amount) {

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
    function systemMessage(string _message) onlyAdmin {
        message = _message;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function checkAdmin() returns (bool){
      if (msg.sender != admin) throw;
      return true;
    }
    function deposit() payable {
        if (!tradeState) throw;
        tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
        Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s, string message) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) throw;
        orderFills[msg.sender][hash] = amountGet;
        Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function changeTradeState(bool newState) onlyAdmin {
        tradeState = newState;
    }
    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, string feeMethod) {

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        if (!(
        (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
        block.number <= expires
        )) throw;

        if (keccak256(feeMethod) == keccak256("buyer")) {
            if (tokens[0][user] < amount * amountGet / amountGive) throw;
            tokens[0][user] = safeSub(tokens[0][user], amount * amountGet / amountGive);
        } else if (keccak256(feeMethod) == keccak256("seller")) {
            if (tokens[0][msg.sender] < amount * amountGet / amountGive) throw;
            tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount * amountGet / amountGive);
        }

        if (tokens[tokenGive][user] < amountGive) throw;
        if (tokens[tokenGet][msg.sender] < amountGet) throw;

        tokens[tokenGet][msg.sender] = safeAdd(tokens[tokenGet][msg.sender], amountGet);
        tokens[tokenGet][user] = safeSub(tokens[tokenGet][user], amountGet);
        tokens[tokenGive][user] = safeAdd(tokens[tokenGive][user], amountGive);
        tokens[tokenGive][msg.sender] = safeSub(tokens[tokenGive][msg.sender], amountGive);

        orderFills[user][hash] += amount;

        Trade(tokenGet, amountGet, tokenGive, amountGive, msg.sender, user);
    }
    function transferOwnership(address newOwner) onlyAdmin {
        admin = newOwner;
    }
    function balanceOf(address token, address user) constant returns (uint) {
        return tokens[token][user];
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        orders[msg.sender][hash] = true;
        Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
}