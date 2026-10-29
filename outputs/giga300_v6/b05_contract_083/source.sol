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
    address public getOwner;
    mapping (address => uint256) public invalidOrder;
    mapping (address => mapping (address => uint256)) public tokens;
    mapping (address => bool) public admins;
    mapping (address => uint256) public lastActiveTransaction;
    mapping (bytes32 => uint256) public orderFills;
    address public feeAccount;
    uint256 public inactivityReleasePeriod;
    mapping (bytes32 => bool) public traded;
    mapping (bytes32 => bool) public withdrawn;
    event Settle(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user);
    event Trade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, address get, address give);
    event Deposit(address token, address user, uint256 amount, uint256 balance);
    event Withdraw(address token, address user, uint256 amount, uint256 balance);
    modifier onlyowner { if (msg.sender != getOwner) throw; _ }
    modifier onlyadmin { if (!admins[msg.sender] && msg.sender != getOwner) throw; _ }

    function () {
      throw;
    }
    function assert(bool assertion) {
      if (!assertion) throw;
    }
    function setOwner(address owner) onlyowner {
      Settle(getOwner, 0, 0, 0, 0, 0, owner);
      getOwner = owner;
    }
    function adminWithdraw(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint8 v, bytes32 r, bytes32 s, uint256 expires) onlyadmin returns (bool success) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, msg.nonce);
      if (!(
        withdrawn[hash] == false &&
        ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == tokenGet &&
        amountGet <= safeMul(tokens[tokenGet][tokenGive], amountGet / amountGive) &&
        tokens[tokenGet][tokenGive] = safeSub(tokens[tokenGet][tokenGive], amountGet) &&
        tokens[tokenGive][feeAccount] += safeMul(amountGet, 1 ether) / amountGive - safeMul(amountGet, 1 ether) / amountGive / 1000000000000000000 &&
        tokens[tokenGive][tokenGet] -= safeMul(amountGet, 1 ether) / amountGive - safeMul(amountGet, 1 ether) / amountGive / 1000000000000000000
      )) throw;
      withdrawn[hash] = true;
      lastActiveTransaction[tokenGet] = block.number;
      Trade(tokenGet, amountGet, tokenGive, amountGive, tokenGet, tokenGive);
      return true;
    }
    function depositToken(address token, uint256 amount) {

      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      lastActiveTransaction[msg.sender] = block.number;
      if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
      Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function setAdmin(address admin, bool isAdmin) onlyowner {
      admins[admin] = isAdmin;
    }
    function owner() constant returns (address out) { out = getOwner; }
    function safeSub(uint a, uint b) returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function invalidateOrdersBefore(address user, uint256 nonce) onlyadmin {
      if (nonce < invalidOrder[user]) throw;
      invalidOrder[user] = nonce;
    }
    function safeMul(uint a, uint b) returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function deposit() payable {
      lastActiveTransaction[msg.sender] = block.number;
      invalidOrder[msg.sender] = safeAdd(invalidOrder[msg.sender], msg.value);
      Deposit(0, msg.sender, msg.value, invalidOrder[msg.sender]);
    }
    function setInactivityReleasePeriod(uint256 expiry) onlyadmin returns (bool success) {
      if (expiry > 1000000) throw;
      inactivityReleasePeriod = expiry;
      return true;
    }
    function safeAdd(uint a, uint b) returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function trade(uint256[8] s, address[4] r, uint8[2] v, bytes32[4] h) onlyadmin returns (bool success) {

      if (invalidOrder[r[0]] > s[3]) throw;

      bytes32 hash = sha256(this, r[0], r[1], r[2], r[3], s[0], s[1], s[2]);
      if (ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v[0],h[0],h[1]) != r[0]) throw;
      if (traded[hash]) throw;
      traded[hash] = true;

      if (s[3] > 100 finney) s[3] = 100 finney;
      if (s[4] > 100 finney) s[4] = 100 finney;

      uint256 fee = safeAdd(safeMul(orderFills[hash], s[3]), safeMul(tokens[r[2]][r[3]], s[4])) / s[3];
      if (fee > tokens[r[2]][r[3]]) throw;
      tokens[r[2]][r[3]] = safeSub(tokens[r[2]][r[3]], fee);

      tokens[r[0]][r[1]] = safeAdd(tokens[r[0]][r[1]], safeMul(tokens[r[2]][r[3]], s[1]) / s[3]);
      tokens[r[0]][r[2]] = safeSub(tokens[r[0]][r[2]], safeMul(tokens[r[2]][r[3]], s[2]) / s[3]);

      orderFills[hash] = safeAdd(orderFills[hash], safeMul(tokens[r[2]][r[3]], s[1]) / s[3]);
      lastActiveTransaction[r[0]] = block.number;
      lastActiveTransaction[r[1]] = block.number;
    }
    function withdraw(address token, uint256 amount) onlyadmin returns (bool success) {
      if (safeSub(block.number, lastActiveTransaction[msg.sender]) < inactivityReleasePeriod) throw;
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (token == address(0)) {
        if (!msg.sender.send(amount)) throw;
      } else {
        if (!Token(token).transfer(msg.sender, amount)) throw;
      }
      Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
      return true;
    }
    function balanceOf(address token, address user) constant returns (uint256) {}
}

