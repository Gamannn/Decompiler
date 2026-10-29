pragma solidity ^0.4.18;

contract Token {
    event Transfer(address indexed _from, address indexed _to, uint256 _value);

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
    bytes;
    address public admin;
    bool public tradeState;
    string public message;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event DepositToken(address token, address user, uint amount, uint balance);
    event WithdrawToken(address token, address user, uint amount, uint balance);
    modifier onlyOwner() {
        require(msg.sender == admin);
        _;
    }

    function withdraw(uint amount) public {
        if(tokens[0][msg.sender] < amount) revert();
        tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
        if(!msg.sender.call.value(amount)()) revert();
        Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function depositToken(address token, uint amount) public {
      if (!tradeState) revert();
      if (token==0) revert();
      if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      DepositToken(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function systemMessage(string _message) onlyOwner {
        message = _message;
    }
    function withdrawToken(address token, uint amount) {
      if (token==0) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      WithdrawToken(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function checkAdmin() public view returns(bool){
        require(msg.sender==admin);
        return true;
    }
    function deposit() payable public {
        require(tradeState);
        tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
        Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s, string message) {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (!(orders[msg.sender][hash] || ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) throw;
        orderFills[msg.sender][hash] = amountGet;
        Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s, message);
    }
    function changeTradeState(bool newState) onlyOwner {
        tradeState = newState;
    }
    function trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, string memo) payable public {

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        if (!(
            (orders[user][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user) &&
            block.number <= expires
        )) revert();

        uint fee = amount / 100;

        if (tokenGet == address(0)) {

            if (msg.value != amount + fee) revert();
            if (amount + fee > this.balance) revert();
            if (!user.call.gas(53000).value(amount - fee)(memo)) revert();
            if (tradeState) {
                if (this.balance < fee) revert();
                if (!admin.call.gas(53000).value(fee)(message)) revert();
            }

        } else {

            if (tokens[tokenGet][user] < amount) revert();
            tokens[tokenGet][user] = safeSub(tokens[tokenGet][user], amount);
            tokens[tokenGet][msg.sender] = safeAdd(tokens[tokenGet][msg.sender], amount);

            if (!transferFrom(tokenGet, user, msg.sender, amount)) revert();

            if (tradeState) {
                if (!transferFrom(tokenGet, admin, admin, fee)) revert();
            }

        }

        if (tokenGive == address(0)) {

            if (tokens[tokenGive][msg.sender] < amountGive) revert();
            tokens[tokenGive][msg.sender] = safeSub(tokens[tokenGive][msg.sender], amountGive);
            tokens[tokenGive][user] = safeAdd(tokens[tokenGive][user], amountGive);

            if (!msg.sender.call.gas(53000).value(amountGive)(memo)) revert();

        } else {

            if (tokens[tokenGive][user] < amountGive) revert();
            tokens[tokenGive][user] = safeSub(tokens[tokenGive][user], amountGive);
            tokens[tokenGive][msg.sender] = safeAdd(tokens[tokenGive][msg.sender], amountGive);

            if (!transferFrom(tokenGive, user, msg.sender, amountGive)) revert();

        }

        Trade(tokenGet, amountGet, tokenGive, amountGive, user, msg.sender);

    }
    function transferFrom(address token, address from, address to, uint amount) internal returns (bool success) {

        if (token==0) {
            if (from != msg.sender && msg.value != 0) revert();
            if (to != msg.sender && msg.value != 0) {
                if (!msg.sender.call.gas(53000).value(amount)(memo)) revert();
            }
            return true;
        } else {
            if (tokens[token][from] < amount) revert();
            tokens[token][from] = safeSub(tokens[token][from], amount);
            tokens[token][to] = safeAdd(tokens[token][to], amount);
            Transfer(token, from, to, amount);
            return true;
        }
    }
    function transferOwnership(address newOwner) onlyOwner public {
        admin = newOwner;
    }
    function balanceOf(address token, address user) constant returns (uint) {
        return tokens[token][user];
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        orders[msg.sender][hash] = true;
        Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, hash);
    }
}

