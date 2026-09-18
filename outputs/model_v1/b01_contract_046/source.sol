pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Ethex {
    using SafeMath for uint;
    address public admin;
    address public feeAccount;
    AccountLevels public accountLevelsAddr;
    uint public feeMake;
    uint public feeTake;
    uint public feeRebate;
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => uint) public balanceOf;
    mapping (address => bool) public whitelistedTokens;
    mapping (address => bool) public whitelistedUsers;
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
    modifier onlyWhitelistedToken {
        require(whitelistedTokens[msg.sender]);
        _;
    }
    modifier onlyWhitelistedUser {
        require(whitelistedUsers[msg.sender]);
        _;
    }

    function addWhitelistedUserAddr(address user) onlyOwner public {
        require(user != 0 && !whitelistedUsers[user]);
        whitelistedUsers[user] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant returns(uint) {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        return orderFills[user][hash];
    }
    function withdraw(uint amount) {
        if (tokens[0][msg.sender] < amount) throw;
        tokens[0][msg.sender] = tokens[0][msg.sender].sub(amount);
        if (!msg.sender.call.value(amount)()) throw;
        Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function changeFeeMake(uint feeMake_) onlyOwner {
        feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public onlyOwner {
        require(feeRebate_ <= feeTake);
        feeRebate = feeRebate_;
    }
    function removeWhitelistedTokenAddr(address token) onlyOwner {
        require(token != 0x0 && whitelistedTokens[token] == true);
        whitelistedTokens[token] = false;
    }
    function changeFeeAccount(address feeAccount_) public onlyOwner {
        require(feeAccount_ != address(0));
        feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) onlyOwner {
        require(feeTake_ < feeTake);
        feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public onlyOwner {
        if (admin_ != address(0) && admin_ == admin) revert();
        admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) onlyOwner {
        require(token != 0 && !whitelistedTokens[token]);
        whitelistedTokens[token] = true;
    }
    function removeWhitelistedUserAddr(address user) public onlyOwner {
        require(user != 0x0 && whitelistedUsers[user]);
        whitelistedUsers[user] = false;
    }
    function deposit() payable public {
        require(whitelistedUsers[msg.sender]);
        tokens[0][msg.sender] = tokens[0][msg.sender].add(msg.value);
        Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function changeAccountLevelsAddr(AccountLevels _accountLevelsAddr) onlyOwner {
        accountLevelsAddr = _accountLevelsAddr;
    }
}

// dropped 6 malformed fragment(s) from the model output
