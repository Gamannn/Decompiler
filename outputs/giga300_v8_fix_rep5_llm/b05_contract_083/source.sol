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
    	if (!admins[msg.sender] && msg.sender != owner) throw;
    	_;
    }

    function () {

    	throw;
    }
    function assert(bool assertion) {
    	if (!assertion) throw;
    }
    function setOwner(address newOwner) onlyOwner {
    	SetOwner(owner, newOwner);
    	owner = newOwner;
    }
    function adminWithdraw(address token, uint256 amount, address user, uint256 nonce, uint8 v, bytes32 r, bytes32 s, uint256 feeWithdrawal) onlyAdmin returns (bool success) {
    	bytes32 hash = sha256(this, token, amount, user, feeAccount, nonce);
    	if (withdrawn[hash]) throw;
    	withdrawn[hash] = true;
    	if (ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) != feeAccount) throw;
    	if (feeWithdrawal > 10 finney) feeWithdrawal = 10 finney;
    	if (tokens[token][user] < amount) throw;
    	tokens[token][user] = safeSub(tokens[token][user], amount);
    	uint256 fee = safeMul(amount, feeWithdrawal / 1 ether);
    	uint256 available = safeSub(tokens[token][user], fee);
    	if (available < 0) throw;
    	tokens[token][feeAccount] = safeAdd(tokens[token][feeAccount], available);
    	lastActiveTransaction[user] = block.number;
    	Withdraw(token, user, available, tokens[token][user]);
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
      tokens[0][msg.sender] = safeAdd(tokens[0][msg.sender], msg.value);
      lastActiveTransaction[msg.sender] = block.number;
      Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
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
    function trade(uint256[8] _order, address[4] _addresses, uint8[2] vs, bytes32[4] rs) onlyAdmin returns (bool success) {

    	bytes32 hash = sha256(this, _order[0], _order[1], _order[2], _order[3], _order[4], _order[5], _order[6]);
    	if (_order[7] > 100 finney) _order[7] = 100 finney;
    	if (tokens[_addresses[0]][_addresses[1]] < _order[7]) throw;
    	if (ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash), vs[0], rs[0], rs[1]) != _addresses[2]) throw;
    	if (ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash), vs[1], rs[2], rs[3]) != _addresses[3]) throw;

    	bytes32 orderHash = keccak256(_order);

    	if (traded[orderHash]) throw;
    	traded[orderHash] = true;

    	uint256 feeMake = 0;
    	uint256 feeTake = 0;
    	if (_order[7] > 1 ether) feeTake = 10 finney;
    	else if (_order[7] > 0.1 ether) feeTake = 5 finney;
    	else if (_order[7] > 0.01 ether) feeTake = 1 finney;
    	else if (_order[7] > 0.001 ether) feeTake = 0.1 finney;
    	feeMake = safeMul(safeSub(_order[7], feeTake), _order[4]) / _order[7];

    	tokens[_addresses[0]][_addresses[2]] = safeAdd(tokens[_addresses[0]][_addresses[2]], safeSub(_order[7], feeTake));
    	tokens[_addresses[0]][feeAccount] = safeAdd(tokens[_addresses[0]][feeAccount], feeTake);

    	tokens[_addresses[1]][_addresses[3]] = safeAdd(tokens[_addresses[1]][_addresses[3]], safeMul(_order[7], _order[5]) / _order[7]);
    	tokens[_addresses[1]][feeAccount] = safeAdd(tokens[_addresses[1]][feeAccount], safeMul(feeMake, _order[5]) / _order[7]);

    	orderFills[orderHash] = safeAdd(orderFills[orderHash], _order[7]);
    	lastActiveTransaction[_addresses[2]] = block.number;
    	lastActiveTransaction[_addresses[3]] = block.number;
    	return true;
    }
    function withdraw(address token, uint256 amount) returns (bool success) {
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
    function balanceOf(address token, address user) constant returns (uint256) {
      return tokens[token][user];
    }
}

