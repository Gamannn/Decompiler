pragma solidity ^0.4.24;

contract Exchange {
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

    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) public {
      if (!whitelistedTokens[tokenGet] || !whitelistedTokens[tokenGive]) revert();
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      orders[msg.sender][hash] = true;
      emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function addWhitelistedUserAddr(address user) public {
      if (msg.sender != admin) revert();
      if (user == 0x0 || whitelistedUsers[user]) revert();
      whitelistedUsers[user] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant public returns(uint) {
      bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function withdraw(uint amount) public {
      if (tokens[0][msg.sender] < amount) revert();
      tokens[0][msg.sender] = safeSub(tokens[0][msg.sender], amount);
      if (!msg.sender.call.value(amount)()) revert();
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
      uint c = a + b;
      require(c >= a && c >= b); // Changed assert to require
      return c;
    }
    function assert(bool assertion) internal {
      if (!assertion) throw;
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
      if (token != 0x0 && !whitelistedTokens[token]) revert();
      whitelistedTokens[token] = false;
    }
    function changeFeeAccount(address feeAccount_) public {
      if (msg.sender != admin) revert();
      if (feeAccount_ == 0) revert();
      feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) {
      if (msg.sender != admin) throw;
      if (feeTake_ < feeRebate) throw;
      feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public {
      if (msg.sender != admin) revert();
      if (admin_ == 0x0 || admin_ == admin) revert();
      admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) public {
      if (msg.sender != admin) revert();
      if (token == 0x0 || whitelistedTokens[token]) revert();
      whitelistedTokens[token] = true;
    }
    function removeWhitelistedUserAddr(address user) public {
      if (msg.sender != admin) revert();
      if (user == 0x0 || whitelistedUsers[user]) revert();
      whitelistedUsers[user] = false;
    }
    function deposit() payable public {
      if (!whitelistedUsers[msg.sender]) throw;
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public {
      if (msg.sender != admin) revert();
      accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) constant public returns (uint) {
      return tokens[token][user];
    }
}

// dropped 7 malformed fragment(s) from the model output