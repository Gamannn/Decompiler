pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Exch {
    using SafeMath for uint256;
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

    function orderFills(address tokenGet, bytes32 hash) constant public returns(uint) {
      return orderFills[tokenGet][hash];
    }
    function addWhitelistedUserAddr(address user) public {
        require(msg.sender == admin);
        require(user != 0x0 && !whitelistedUsers[user]);
        whitelistedUsers[user] = true;
    }
    function amountFilled(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant public returns(uint) {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        return orderFills[user][hash];
    }
    function withdraw(uint amount) public {
        require(tokens[0][msg.sender] >= amount);
        tokens[0][msg.sender] = tokens[0][msg.sender].sub(amount);
        msg.sender.transfer(amount);
        emit Withdraw(0, msg.sender, amount, tokens[0][msg.sender]);
    }
    function tokens(address token, address user) constant public returns (uint) {
        return tokens[token][user];
    }
    function changeFeeMake(uint feeMake_) public {
      require(msg.sender == admin);
      feeMake = feeMake_;
    }
    function changeFeeRebate(uint feeRebate_) public {
      require(msg.sender == admin);
      require(feeRebate_ < feeTake);
      feeRebate = feeRebate_;
    }
    function removeWhitelistedTokenAddr(address token) public {
        require(msg.sender == admin);
        require(token != 0x0 && !whitelistedTokens[token]);
        whitelistedTokens[token] = false;
    }
    function changeFeeAccount(address feeAccount_) public {
        require(msg.sender == admin);
        require(feeAccount_ != 0x0);
        feeAccount = feeAccount_;
    }
    function changeFeeTake(uint feeTake_) public {
        require(msg.sender == admin);
        require(feeTake_ < feeRebate);
        feeTake = feeTake_;
    }
    function changeAdmin(address admin_) public {
      require(msg.sender == admin);
      require(admin_ != 0x0 && admin_ != admin);
      admin = admin_;
    }
    function addWhitelistedTokenAddr(address token) public {
        require(msg.sender == admin);
        require(token != 0x0 && !whitelistedTokens[token]);
        whitelistedTokens[token] = true;
    }
    function removeWhitelistedUserAddr(address user) public {
        require(msg.sender == admin);
        require(user != 0x0 && !whitelistedUsers[user]);
        delete whitelistedUsers[user];
    }
    function orders(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user) constant public returns(bool) {
      bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
      return orders[user][hash];
    }
    function deposit() payable public {
        require(whitelistedUsers[msg.sender]);
        tokens[0][msg.sender] = tokens[0][msg.sender].add(msg.value);
        emit Deposit(0, msg.sender, msg.value, tokens[0][msg.sender]);
    }
    function whitelistedTokens(address token) constant public returns(bool) {
      return whitelistedTokens[token];
    }
    function changeAccountLevelsAddr(address accountLevelsAddr_) public {
      require(msg.sender == admin);
      accountLevelsAddr = accountLevelsAddr_;
    }
    function whitelistedUsers(address user) constant public returns(bool) {
      return whitelistedUsers[user];
    }
    function balanceOf(address token, address user) constant public returns (uint) {
        return tokens[token][user];
    }
}

// dropped 7 malformed fragment(s) from the model output
