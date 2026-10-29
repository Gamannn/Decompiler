pragma solidity ^0.4.24;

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
      bytes32 hash = keccak256(abi.encodePacked(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce));
      if (!(
        (orders[user][hash] || ecrecover(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)),v,r,s) == user) &&
        amount <= availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user)
      )) revert();
      uint feeTakeXfer = SafeMath.div(SafeMath.mul(amount,feeTake), 1 ether);
      uint feeRebateXfer = 0;
      if (msg.sender==accountLevelsAddr){
        feeRebateXfer = SafeMath.div(SafeMath.mul(amount,feeRebate), 1 ether);
      }
      tokens[tokenGet][msg.sender] = SafeMath.sub(tokens[tokenGet][msg.sender],SafeMath.add(amount,SafeMath.add(feeTakeXfer,feeRebateXfer)));
      tokens[tokenGet][user] = SafeMath.add(tokens[tokenGet][user],amount);
      tokens[tokenGive][user] = SafeMath.sub(tokens[tokenGive][user],SafeMath.div(SafeMath.mul(amountGive,amount),amountGet));
      tokens[tokenGive][msg.sender] = SafeMath.add(tokens[tokenGive][msg.sender],SafeMath.div(SafeMath.mul(SafeMath.add(amount,feeTakeXfer),amountGive),amountGet));

      emit Trade(tokenGet, amount, tokenGive, SafeMath.div(SafeMath.mul(amountGive,amount),amountGet), msg.sender, user);

    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
      if (!whitelistedUsers[msg.sender]) revert();
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) revert();
      bytes32 hash = keccak256(abi.encodePacked(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce));
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) public {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      if (!(orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender)) revert();
      orderFills[msg.sender][hash] = amountGet;
      emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function addWhitelistedUserAddr(address user) public {
      require(msg.sender == admin);
      require(user != 0x0 && !whitelistedUsers[user]);
      whitelistedUsers[user] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant public returns(uint) {
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) revert();
      if (!whitelistedUsers[user] && !whitelistedUsers[this]) revert();
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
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
    function depositToken(address token, uint amount) public {

      if (token==0 || (!whitelistedTokens[token] && !whitelistedUsers[msg.sender])) revert();
      if (!whitelistedUsers[msg.sender]) revert();
      tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);
      if (!Token(token).transferFrom(msg.sender, this, amount)) revert();
      emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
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
    function removeWhitelistedTokenAddr(address token) public {
      if (msg.sender != admin) revert();
      if (token!=0 && !whitelistedTokens[token]) revert();
      whitelistedTokens[token] = false;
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
    function addWhitelistedTokenAddr(address token) public {
      require(msg.sender == admin);
      require(token != 0 && !whitelistedTokens[token]);
      whitelistedTokens[token] = true;
    }
    function withdrawToken(address token, uint amount) public {
      if (token==0) revert();
      if (tokens[token][msg.sender] < amount) revert();
      tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
      require(Token(token).transfer(msg.sender, amount));
      emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function removeWhitelistedUserAddr(address user) public {
      if (msg.sender != admin) revert();
      if (!(user == 0x0 || whitelistedUsers[user])) revert();
      whitelistedUsers[user] = false;
    }
    function deposit() payable public {
      require(whitelistedUsers[msg.sender]);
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
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) revert();
      if (!whitelistedUsers[user] && !(whitelistedUsers[tokenGet] && whitelistedUsers[tokenGive])) revert();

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

// dropped 1 malformed fragment(s) from the model output
