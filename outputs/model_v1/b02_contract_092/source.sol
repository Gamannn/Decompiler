pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract EtherDelta {
    using SafeMath for uint;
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
    modifier onlyOwner {
        require(msg.sender == admin);
        _;
    }

    function () payable public {
        revert();
    }
    function order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        orders[msg.sender][hash] = true;
        emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, uint8 v, bytes32 r, bytes32 s) {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        require((orders[msg.sender][hash] || ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == msg.sender));
        orders[msg.sender][hash] = true;
        emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function withdraw(uint amount) {
        if (tokens[0][msg.sender] < amount) revert();
        tokens[0][msg.sender] = tokens[0][msg.sender].sub(amount);
        if (!msg.sender.call.value(amount)()) revert();
        Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function depositToken(address token, uint amount) {
        require(token != address(0));
        if (!Token(token).transferFrom(msg.sender, this, amount)) throw;
        tokens[token][msg.sender] = tokens[token][msg.sender].add(amount);
        emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s) constant public returns(uint) {
      bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orderFills[user][hash];
    }
    function changeFeeMake(uint feeMake_) public onlyOwner {
        require(feeMake_ <= feeTake);
        feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public onlyOwner {
        require(feeRebate_ >= feeTake && feeRebate_ <= feeMake);
        feeRebate = feeRebate_;
    }
    function changeFeeAccount(address feeAccount_) public onlyOwner {
        feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) onlyOwner {
        require(feeTake_ >= feeRebate && feeTake_ <= feeMake);
        feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public onlyOwner {
        admin = admin_;
    }
    function withdrawToken(address token, uint amount) {
        if (token==0) throw;
        if (tokens[token][msg.sender] < amount) throw;
        tokens[token][msg.sender] = tokens[token][msg.sender].sub(amount);
        if (!Token(token).transfer(msg.sender, amount)) throw;
        Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable {
        tokens[0][msg.sender] = tokens[0][msg.sender].add(msg.value);
        emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public onlyOwner {
        accountLevelsAddr = accountLevelsAddr_;
    }
    function balanceOf(address token, address user) constant public returns (uint) {
        return tokens[token][user];
    }
}

// dropped 3 malformed fragment(s) from the model output
