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
    event Payment();
    address public owner;
    address public feeAccount;
    uint public inactivityReleasePeriod;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => uint) public lastActiveTransaction;
    mapping (address => bool) public hardWithdrawRequested;
    mapping (address => bool) public admins;
    mapping (bytes32 => bool) public withdrawn;
    mapping (bytes32 => uint) public orderFills;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyAdmin() {
        require(msg.sender == owner || admins[msg.sender]);
        _;
    }

    function adminWithdraw(address token, uint amount, address user, uint nonce, uint8 v, bytes32 r, bytes32 s, uint fee) onlyAdmin returns (bool success) {
      bytes32 hash = keccak256(this, token, amount, user, nonce);
      if (!withdrawn[hash]) {
        withdrawn[hash] = true;
        require(ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user);
        if (token == address(0)) {
          tokens[token][user] = safeSub(tokens[token][user], amount);
          tokens[feeAccount][user] = safeAdd(tokens[feeAccount][user], fee);
          msg.sender.transfer(amount);
        } else {
          tokens[token][user] = safeSub(tokens[token][user], amount);
          tokens[feeAccount][user] = safeAdd(tokens[feeAccount][user], safeMul(fee, amount)/(1 ether));
          require(Token(token).transfer(user, amount));
        }
        lastActiveTransaction[user] = block.number;
        emit Withdraw(token, user, amount, tokens[token][user]);
        return true;
      }
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
      uint c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function sendPayment(
        uint[4] _v,
        address[3] _r,
        uint8 _fee,
        bytes32[2] _paymentHash
    ) public returns(bool success) {
        require(tx.origin == msg.sender && admins[msg.sender]);

        require(block.number >= _v[0]);
        require(_v[0] > 0);

        bytes32 paymentHash = keccak256(abi.encodePacked(this, _v[1], _v[2], _v[3]));
        require(ecrecover(paymentHash, _v[2], _r[0], _r[1]) == _r[2]);

        require(tokens[_r[0]][_r[2]] >= _v[1]);
        require(tokens[_r[0]][_r[2]] <= _v[3]);

        tokens[_r[0]][_r[2]] = safeSub(tokens[_r[0]][_r[2]], _v[1]);
        tokens[_r[0]][feeAccount] = safeAdd(tokens[_r[0]][feeAccount], _v[1]*_fee/100);
        tokens[_r[0]][owner] = safeAdd(tokens[_r[0]][owner], _v[1]*(100-_fee)/100);

        emit Payment(
            _v[1],
            _v[2],
            _v[3],
            _r[0],
            _r[1],
            _r[2],
            feeAccount,
            owner
        );

        lastActiveTransaction[this] = block.number;
        lastActiveTransaction[_r[0]] = block.number;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
      uint c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function depositToken(address token, uint amount) public {
      depositTokenFor(token, msg.sender, amount);
    }
    function depositTokenFor(address token, address user, uint amount) private {
      tokens[token][user] = safeAdd(tokens[token][user], amount);
      lastActiveTransaction[user] = block.number;
      require(Token(token).transferFrom(msg.sender, this, amount));
      emit Deposit(token, user, amount, tokens[token][user]);
    }
    function setFeeAccount(address feeAccount_) public onlyOwner {
      feeAccount = feeAccount_;
    }
    function setAdmin(address admin, bool isAdmin) public onlyOwner {
        admins[admin] = isAdmin;
    }
    function receiveTokenDeposit(address token, address user, uint amount) public {
      tokens[token][user] = safeAdd(tokens[token][user], amount);
      lastActiveTransaction[user] = block.number;
      require(Token(token).transferFrom(msg.sender, this, amount));
      emit Deposit(token, user, amount, tokens[token][user]);
    }
    function requestHardWithdraw(bool _hardWithdraw) public {
        require(safeSub(block.number, lastActiveTransaction[msg.sender]) >= inactivityReleasePeriod);
        hardWithdrawRequested[msg.sender] = _hardWithdraw;
        lastActiveTransaction[msg.sender] = block.number;
        emit RequestHardWithdraw(msg.sender, _hardWithdraw);
    }
    function deposit() payable public {
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      lastActiveTransaction[msg.sender] = block.number;
      emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function setInactivityReleasePeriod(uint expiry) onlyAdmin public returns (bool success) {
        require(expiry <= 100000);
        require(expiry >= 6000);
        inactivityReleasePeriod = expiry;
        return true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw(address token, uint amount) public returns (bool) {
        require(safeSub(block.number, lastActiveTransaction[msg.sender]) >= inactivityReleasePeriod);
        require(tokens[token][msg.sender] >= amount);
        require(hardWithdrawRequested[msg.sender] == false);

        tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);

        if (token == address(0)) {
            msg.sender.transfer(amount);
        } else {
            require(Token(token).transfer(msg.sender, amount));
        }

        emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
        return true;
    }
    function balanceOf(address token, address user) constant returns (uint) {
      return tokens[token][user];
    }
}

