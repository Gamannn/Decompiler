pragma solidity ^0.4.24;

contract CryptloDex {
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
      msg.sender.transfer(amount);
      emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
      assert(b <= a);
      return a - b;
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
      if (token == 0) {
        if (!whitelistedTokens[0]) revert();
      } else {
        if (!whitelistedTokens[token]) revert();
      }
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
      if (admin_ == 0 || admin_ == admin) revert();
      admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) public {
      if (msg.sender != admin) revert();
      if (token == 0 || whitelistedTokens[token]) revert();
      whitelistedTokens[token] = true;
    }
    function removeWhitelistedUserAddr(address user) public {
      if (msg.sender != admin) revert();
      if (user != 0x0 && !whitelistedUsers[user]) revert();
      whitelistedUsers[user] = false;
    }
    function deposit() payable public {
      if (!whitelistedUsers[msg.sender]) revert();
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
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
