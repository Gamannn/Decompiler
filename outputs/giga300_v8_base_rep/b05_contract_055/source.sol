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

contract Exchange {
    function eei_call(uint256 a0, uint256 a1, uint256 a2, uint256 a3, uint256 a4, uint256 a5, uint256 a6) internal { }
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
    function tradeBalances(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) internal {

      var feeMakeXfer = safeMul(safeDiv(amount, amountGive) * feeMake, amountGet);
      var feeRebateXfer = 0;
      if (feeAccount != 0x0 && eei_call(accountLevelsAddr, feeAccount, this, 0, 0, 0, 0)) {
        var feeRebateParam = eei_returndatacopy(0, 0, 32);
        if (feeRebateParam == 1) {
          feeRebateXfer = safeMul(safeDiv(amount, amountGive) * feeRebate, amountGet);
        } else if (feeRebateParam == 2) {
          feeRebateXfer = safeMul(safeDiv(amount, amountGive) * feeTake, amountGet);
        }
      }

      var takerFee = 0;
      if (feeRebateXfer == 0) {
        takerFee = safeMul(safeDiv(amount, amountGive) * feeTake, amountGet);
      }

      tokens[tokenGet][sender] = safeAdd(tokens[tokenGet][sender], safeSub(safeMul(amount, safeDiv(tokens[tokenGive][msg.sender], amountGive)), feeRebateXfer));
      tokens[tokenGet][feeAccount] = safeAdd(tokens[tokenGet][feeAccount], feeRebateXfer);
      tokens[tokenGive][msg.sender] = safeSub(tokens[tokenGive][msg.sender], safeSub(safeMul(amount, safeDiv(tokens[tokenGive][msg.sender], amountGive)), takerFee));
      tokens[tokenGive][this] = safeAdd(tokens[tokenGive][this], safeSub(safeMul(amount, safeDiv(tokens[tokenGive][msg.sender], amountGive)), takerFee));

      Trade(tokenGet, amount, tokenGive, safeMul(amount, safeDiv(tokens[tokenGive][msg.sender], amountGive)), msg.sender, sender);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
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
      if (!msg.sender.call.value(amount)()) revert();
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
      require(b <= a);
      return a - b;
    }
    function depositToken(address token, uint amount) public {

      if (token==0) revert();
      if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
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
    function testTrade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s, uint amount, address sender) constant public returns(bool) {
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


// dropped 2 malformed fragment(s) from the model output
