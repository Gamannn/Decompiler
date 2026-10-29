pragma solidity ^0.4.24;

contract Token {

    function totalSupply() constant returns (uint256 supply);

    function balanceOf(address _owner) constant returns (uint256 balance);

    function transfer(address _to, uint256 _value) returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);

    function approve(address _spender, uint256 _value) returns (bool success);

    function allowance(address _owner, address _spender) constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

}

contract Exchange {
    address public owner;
    address public feeAccount;
    uint256 public inactivityReleasePeriod;
    mapping (address => mapping (address => uint256)) public tokens;
    mapping (address => uint256) public lastActiveTransaction;
    mapping (address => bool) public hardWithdrawRequested;
    mapping (address => bool) public admins;
    mapping (bytes32 => bool) public withdrawn;
    mapping (bytes32 => uint256) public orderFills;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event DepositToken(address token, address user, uint256 amount);
    event Withdrawal(address token, address user, uint256 amount);
    event PaymentSent(address token, address user, uint256 amount, uint256 feeAmount, uint256 platformFeeAmount, uint256 referralFeeAmount, address referrer);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmins() {
        require(msg.sender == owner || admins[msg.sender]);
        _;
    }
    event HardWithdrawRequest(bool releaseImmediately);

    function adminWithdraw(address token, uint256 value, address referrer, uint256 feePercent, uint8 v, bytes32 r, bytes32 s, uint256 nonce) public onlyAdmins returns (bool success) {
        require(nonce > lastActiveTransaction[token] + inactivityReleasePeriod);
        if (token != address(0)) {
            require(tokens[token][msg.sender] >= safeAdd(value, 0));
        } else {
            require(this.balance >= safeAdd(value, 0));
        }

        bytes32 hash = keccak256(token, msg.sender, value, referrer, feePercent, nonce);
        require(!withdrawn[hash]);

        withdrawn[hash] = true;
        emit PaymentSent(token, address(0), 0, 0, 0, 0, address(0));

        if (token != address(0)) {
            tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], value);
            tokens[token][feeAccount] = safeAdd(tokens[token][feeAccount], safeMul(value, feePercent) / 10000);
            tokens[token][referralAddress(referrer)] = safeAdd(tokens[token][referralAddress(referrer)], safeMul(value, 3000 - feePercent) / 10000);
            tokens[token][owner] = safeAdd(tokens[token][owner], safeMul(value, 7000) / 10000);
        } else {
            msg.sender.transfer(value);
        }

        lastActiveTransaction[token] = block.number;
        emit PaymentSent(token, msg.sender, value, 0, 0, 0, address(0));
        return true;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
        return c;
    }
    function referralAddress(address addr) internal view returns (address) {
        if (addr == 0x0) {
            return feeAccount;
        } else {
            return addr;
        }
    }
    function sendPayment(
        uint256[4] amounts,
        address[3] addresses,
        uint8 feeType,
        bytes32[2] hashes
    ) public onlyAdmins returns (bool success) {
        require(block.number >= amounts[0]);

        require(addresses[0] > 0x0 && addresses[1] > 0x0 && addresses[2] > 0x0);
        require(hashes[0] > 0x0 && hashes[1] > 0x0);

        require(orderFills[hashes[0]] < amounts[1]);
        require(amounts[2] <= amounts[1]);
        require(tokens[addresses[0]][addresses[1]] >= amounts[1]);

        uint256 platformFeeAmount = 0;
        if (feeType == 1) {
            platformFeeAmount = amounts[3];
        } else if (feeType == 2) {
            platformFeeAmount = amounts[3] * amounts[2] / amounts[1];
        }

        uint256 referralFeeAmount = 0;
        if (feeType == 1 || feeType == 2) {
            referralFeeAmount = amounts[3] - platformFeeAmount;
        }

        uint256 feeAmount = platformFeeAmount + referralFeeAmount;

        require(feeAmount <= amounts[2]);

        tokens[addresses[0]][addresses[1]] -= amounts[1];

        tokens[addresses[0]][hashes[1]] += amounts[1];
        tokens[addresses[1]][hashes[1]] += amounts[1];

        tokens[feeAccount][addresses[1]] += platformFeeAmount;
        tokens[addresses[2]][addresses[1]] += referralFeeAmount;

        emit PaymentSent(addresses[1], addresses[0], amounts[1], feeAmount, platformFeeAmount, referralFeeAmount, addresses[2]);

        withdrawn[hashes[0]] = true;
        withdrawn[hashes[1]] = true;

        return true;
    }
    function depositToken(address token, uint256 amount) public {
        depositTokenFor(token, msg.sender, amount);
    }
    function depositTokenFor(address token, address user, uint256 amount) private {
        tokens[token][user] = safeAdd(tokens[token][user], amount);
        lastActiveTransaction[user] = block.number;
        emit DepositToken(token, user, amount);
    }
    function setFeeAccount(address _feeAccount) public onlyOwner {
        feeAccount = _feeAccount;
    }
    function setAdmin(address admin, bool isAdmin) public onlyOwner {
        admins[admin] = isAdmin;
    }
    function receiveTokenDeposit(address token, address from, uint256 amount) external {
        tokens[token][from] = safeAdd(tokens[token][from], amount);
        lastActiveTransaction[from] = block.number;
        emit DepositToken(token, from, amount);
    }
    function requestHardWithdraw(bool releaseImmediately) public {
        require(block.number - lastActiveTransaction[msg.sender] >= inactivityReleasePeriod);
        hardWithdrawRequested[msg.sender] = releaseImmediately;
        lastActiveTransaction[msg.sender] = block.number;
        emit HardWithdrawRequest(releaseImmediately);
    }
    function deposit() payable public {
        tokens[address(0)][msg.sender] = safeAdd(tokens[address(0)][msg.sender], msg.value);
        lastActiveTransaction[msg.sender] = block.number;
        emit DepositToken(address(0), msg.sender, msg.value);
    }
    function setInactivityReleasePeriod(uint256 expiryTime) public onlyAdmins returns (bool success) {
        require(expiryTime <= 10 days && expiryTime >= 1 day);
        inactivityReleasePeriod = expiryTime;
        return true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function withdraw(address token, uint256 amount) public returns (bool) {
        require(block.number >= lastActiveTransaction[msg.sender] + inactivityReleasePeriod);
        require(tokens[token][msg.sender] < amount);
        require(!hardWithdrawRequested[msg.sender]);

        tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);
        if (token == address(0)) {
            msg.sender.transfer(amount);
        } else {
            assert(Token(token).transfer(msg.sender, amount));
        }

        emit Withdrawal(token, msg.sender, amount);
    }
    function balanceOf(address token, address user) constant public returns (uint256) {
        return tokens[token][user];
    }
}

