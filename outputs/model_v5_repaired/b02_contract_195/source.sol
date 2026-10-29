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

contract BitarabiaDEX {
    address public admin;
    address public feeAccount;
    uint public feeTake;
    address constant etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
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

      if (!(
        orders[user][sha3(abi.encodePacked(tokenGet, amountGet, tokenGive, amountGive, expires, nonce))] &&
        block.number <= expires &&
        safeSub(amountGet, orderFills[user][sha3(abi.encodePacked(tokenGet, amountGet, tokenGive, amountGive, expires, nonce))]) >= amount / ((safeMul(amountGive, 1 ether) / amountGet)) &&
        tokens[tokenGet][sender] >= safeDiv(safeMul(amount, 1 ether), amountGet) &&
        tokens[tokenGive][msg.sender] >= safeMul(amount, amountGive) / amountGet
      )) throw;
      tokens[tokenGet][sender] = safeSub(tokens[tokenGet][sender], safeMul(amount, 1 ether) / amountGet);
      tokens[tokenGet][msg.sender] = safeAdd(tokens[tokenGet][msg.sender], safeMul(amount, 1 ether) / amountGet);
      tokens[tokenGive][sender] = safeAdd(tokens[tokenGive][sender], safeMul(amount, amountGive) / amountGet);
      tokens[tokenGive][msg.sender] = safeSub(tokens[tokenGive][msg.sender], safeMul(amount, amountGive) / amountGet);

      emit Trade(tokenGet, safeMul(amount, 1 ether) / amountGet, tokenGive, safeMul(amount, amountGive) / amountGet, sender, msg.sender);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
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
    function assert(bool assertion) internal {
      if (!assertion) throw;
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) public {
      bytes32 hash = sha256(abi.encodePacked(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce));
      if (!(orders[msg.sender][hash] || ecrecover(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)),v,r,s) == msg.sender)) revert();
      orderFills[msg.sender][hash] = amountGet;
      emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function withdraw(uint amount) public{
      if (tokens[etherAddress][msg.sender] < amount) revert();
      tokens[etherAddress][msg.sender] = safeSub(tokens[etherAddress][msg.sender], amount);
      msg.sender.transfer(amount);
      emit Withdraw(etherAddress, msg.sender, amount, tokens[etherAddress][msg.sender]);
    }
    function depositToken(address token, uint amount) public {

      if (token==0) revert();
      if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant returns(uint) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant returns(bool) {
      if (!(
        tokens[tokenGet][sender] >= amount &&
        availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s) >= amount
      )) return false;
      else return true;
    }
    function changeFeeAccount(address feeAccount_) public {
      if (msg.sender != admin) revert();
      emit FeeAccount(feeAccount_);
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) {
      if (msg.sender != admin) throw;
      if (feeTake_ > 10 finney) throw;
      FeeTakeLog(feeTake, feeTake_);
      feeTake = feeTake_;
    }
    function FeeTakeLog(uint oldFeeTake, uint newFeeTake) private;
    function changeAdmin(address admin_) {
      require(msg.sender == admin);
      emit ChangeAdmin(admin, admin_);
      admin = admin_;
    }
    function withdrawToken(address token, uint amount) public {
      if (token==0) revert();
      if (tokens[token][msg.sender] < amount) throw;
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      if (!Token(token).transfer(msg.sender, amount)) throw;
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable public {
      tokens[etherAddress][msg.sender] = safeAdd(tokens[etherAddress][msg.sender], msg.value);
      emit Deposit(etherAddress, msg.sender, msg.value, tokens[etherAddress][msg.sender]);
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
