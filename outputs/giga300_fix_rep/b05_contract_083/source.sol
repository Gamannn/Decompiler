pragma solidity ^0.4.18;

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
    address public owner;
    mapping (address => uint256) public invalidOrder;
    mapping (address => mapping (address => uint256)) public tokens;
    mapping (address => bool) public admins;
    mapping (address => uint256) public lastActiveTransaction;
    mapping (bytes32 => uint256) public orderFills;
    address public feeAccount;
    uint256 public inactivityReleasePeriod;
    mapping (bytes32 => bool) public traded;
    mapping (bytes32 => bool) public withdrawn;
    event SetOwner(address indexed previousOwner, address indexed newOwner);
    event Order(address tokenBuy, uint256 amountBuy, address tokenSell, uint256 amountSell, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Cancel(address tokenBuy, uint256 amountBuy, address tokenSell, uint256 amountSell, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenBuy, uint256 amountBuy, address tokenSell, uint256 amountSell, address get, address give);
    event Deposit(address token, address user, uint256 amount, uint256 balance);
    event Withdraw(address token, address user, uint256 amount, uint256 balance);
    modifier onlyOwner {
      assert(msg.sender == owner);
      _;
    }
    modifier onlyAdmin {
      if (msg.sender != owner && !admins[msg.sender]) throw;
      _;
    }

    function() {
      throw;
    }
    function assert(bool assertion) {
      if (!assertion) throw;
    }
    function setOwner(address newOwner) public onlyOwner {
      SetOwner(owner, newOwner);
      owner = newOwner;
    }
    function adminWithdraw(address token, uint256 amount, address user, uint256 feeAmount, uint8 v, bytes32 r, bytes32 s, uint256 nonce) onlyAdmin returns (bool success) {
      bytes32 hash = sha256(this, token, user, amount, feeAmount, nonce);
      if (withdrawn[hash]) throw;
      withdrawn[hash] = true;
      if (!(
        feeAmount <= 0.1 ether &&
        tokens[token][user] >= amount &&
        tokens[token][user] >= safeAdd(amount, feeAmount)
      )) throw;
      tokens[token][user] = safeSub(tokens[token][user], safeAdd(amount, feeAmount));
      var fee = safeMul(amount, 0.001 ether);
      if (fee < 0.001 ether) fee = 0.001 ether;
      var remaining = safeSub(feeAmount, fee);
      if (remaining < fee) remaining = fee;
      tokens[token][feeAccount] = safeAdd(tokens[token][feeAccount], remaining);
      tokens[token][user] = safeAdd(tokens[token][user], safeSub(amount, fee));

      lastActiveTransaction[user] = block.number;
      Withdraw(token, user, amount, tokens[token][user]);
      return true;
    }
    function depositToken(address token, uint256 amount) {
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      lastActiveTransaction[msg.sender] = block.number;
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function setAdmin(address admin, bool isAdmin) onlyOwner {
      admins[admin] = isAdmin;
    }
    function getOwner() constant returns (address out) {
      return owner;
    }
    function safeSub(uint a, uint b) returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function invalidateOrdersBefore(address user, uint256 nonce) onlyAdmin {
      if (nonce < invalidOrder[user]) throw;
      invalidOrder[user] = nonce;
    }
    function safeMul(uint a, uint b) returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function deposit() payable {
      tokens[address(0)][msg.sender] = safeAdd(tokens[address(0)][msg.sender], msg.value);
      lastActiveTransaction[msg.sender] = block.number;
      Deposit(address(0), msg.sender, msg.value, tokens[address(0)][msg.sender]);
    }
    function setInactivityReleasePeriod(uint256 expiry) onlyAdmin returns (bool success) {
      if (expiry > 1000000) throw;
      inactivityReleasePeriod = expiry;
      return true;
    }
    function safeAdd(uint a, uint b) returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function trade(uint256[8] values, address[4] addresses, uint8[2] vs, bytes32[4] rs, bytes32 ss) onlyAdmin returns (bool success) {

      if (tokens[addresses[0]][msg.sender] < values[0]) throw;
      tokens[addresses[0]][msg.sender] = safeSub(tokens[addresses[0]][msg.sender], values[0]);
      tokens[addresses[0]][addresses[2]] = safeAdd(tokens[addresses[0]][addresses[2]], values[0]);

      tokens[addresses[1]][msg.sender] = safeAdd(tokens[addresses[1]][msg.sender], safeMul(values[1], safeSub(100 finney, fees)/100 finney));
      tokens[addresses[1]][addresses[3]] = safeSub(tokens[addresses[1]][addresses[3]], safeMul(values[1], safeSub(100 finney, fees)/100 finney));

      var fee = safeMul(values[1], fees)/100 finney;
      tokens[addresses[1]][feeAccount] = safeAdd(tokens[addresses[1]][feeAccount], fee);

      orderFills[rs[0]] = safeAdd(orderFills[rs[0]], values[0]);
      orderFills[rs[2]] = safeAdd(orderFills[rs[2]], values[0]);

      lastActiveTransaction[msg.sender] = block.number;
      lastActiveTransaction[addresses[2]] = block.number;

      return true;
    }
    function withdraw(address token, uint256 amount) {
      if (block.number < invalidOrder[feeAccount] + inactivityReleasePeriod) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!token) {
        if (!msg.sender.send(amount)) throw;
      } else {
        if (!Token(token).transfer(msg.sender, amount)) throw;
      }
      Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function balanceOf(address token, address user) constant returns (uint256) {
      return tokens[token][user];
    }
}

