pragma solidity ^0.4.24;

contract ERC777TokenReceiver {
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    );
}

contract ERC777 {
    function name() public view returns (string);
    function symbol() public view returns (string);
    function totalSupply() public view returns (uint256);
    function granularity() public view returns (uint256);

    function balanceOf(address owner) public view returns (uint256);
    function send(address to, uint256 amount) public;
    function authorizeOperator(address operator) public;
    function revokeOperatorAuthorization(address operator) public;
    function isOperatorFor(address operator, address tokenHolder) public view returns (bool);
    function defaultOperators() public view returns (address[]);
    function operatorSend(
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    ) public;
}

contract ERC777Sender {
    function operatorBurn(
        address holder,
        uint256 amount,
        bytes userData,
        bytes operatorData
    );
}

interface ERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract ERC777Proxy {
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event SpenderAdded(address spender);
    event SpenderRemoved(address spender);
    event OwnerChanged(address oldOwner, address newOwner);
    event Deposit(address token, address user, uint256 amount, uint256 balance);
    event Withdraw(address token, address user, uint256 amount, uint256 balance);
    event ERC777Set(address erc777);
    event ERC777Unset(address erc777);
    event TokenFallbackCalled(address from, address to, uint256 value, bytes data);
    event TokensReceivedCalled(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    );
    address constant public ETH = 0x0;
    address public owner;
    mapping (address => bool) private _owners;
    mapping (address => mapping (address => bool)) private _approvals;
    mapping (address => mapping (address => uint256)) private _balances;
    mapping (address => uint256) private _erc777Balances;
    mapping (address => bool) public isERC777;
    address public latestSpender;
    ERC777TokenReceiver private _tokenFallback;
    ERC777 private _erc777;
    modifier onlyOwner() {
        require(isOwner(msg.sender), "only owner");
        _;
    }
    modifier onlySpender() {
        require(isSpender(msg.sender), "only spender");
        _;
    }
    modifier onlyERC777() {
        require(_erc777 != address(0), "no ERC777 set");
        _;
    }
    modifier onlyERC777Sender() {
        require(
            msg.sender == _erc777.defaultOperators()[0] ||
            _erc777.isOperatorFor(msg.sender, address(this)),
            "only ERC777 sender"
        );
        _;
    }
    modifier onlyERC777Holder() {
        require(
            msg.sender == _erc777.defaultOperators()[0] ||
            _erc777.isOperatorFor(address(this), msg.sender),
            "only ERC777 holder"
        );
        _;
    }

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    ) external {
        if (!_owners[msg.sender]) {
            _owners[msg.sender] = true;
        }

        _transfer(operator, from, to, value);
    }
    function _transfer(
        address operator,
        address from,
        address to,
        uint256 value
    ) private {
        _balances[from][to] = safeAdd(_balances[from][to], value);
        _erc777Balances[to] = safeAdd(_erc777Balances[to], value);
        emit Transfer(from, to, value);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function setERC777(ERC777 erc777) external onlyOwner {
        isERC777[address(erc777)] = true;
    }
    function isOwner(address account) public view returns (bool) {
        return owner == account;
    }
    function withdrawOverflow(address token) external onlyOwner {
        _withdraw(token, msg.sender, overflowBalance(token));
    }
    function overflowBalance(address token) private view returns (uint256) {
        if (token == ETH) {
            return address(this).balance - _erc777Balances[ETH];
        } else {
            uint256 balance = ERC777(token).balanceOf(address(this));
            assert(balance >= _erc777Balances[token]);
            return balance - _erc777Balances[token];
        }
    }
    function _withdraw(address token, address to, uint256 amount) private {
        if (token == ETH) {
            to.transfer(amount);
        } else {
            ERC777Sender(token).operatorBurn(to, amount, "", "");
        }

        emit Withdraw(token, to, amount, balanceOf(token, to));
    }
    function deposit(address token, uint256 amount) external payable {
        if (token == ETH && msg.value == 0) revert();
        if (token == ETH) {
            amount = msg.value;
        } else {
            require(ERC20(token).transferFrom(msg.sender, address(this), amount));
        }

        _balanceAdd(token, msg.sender, amount);
    }
    function _balanceAdd(address token, address user, uint256 amount) private {
        _balances[token][user] = safeAdd(_balances[token][user], amount);
        _erc777Balances[token] = safeAdd(_erc777Balances[token], amount);
        emit BalanceAdd(token, user, amount);
    }
    function removeSpender(address spender) external onlyOwner {
        delete _approvals[spender];
        emit SpenderRemoved(spender);
    }
    function unsetERC777(address erc777) external onlyOwner {
        delete isERC777[erc777];
    }
    function isSpender(address spender) public view returns (bool) {
        return _approvals[latestSpender][spender];
    }
    function isApproved(address owner, address spender) public view returns (bool) {
        return _approvals[owner][spender];
    }
    function tokenFallback(address from, uint256 value, bytes data) external {
        _transferFrom(from, msg.sender, value);
    }
    function _transferFrom(address from, address to, uint256 value) private {
        _balances[from][to] = safeAdd(_balances[from][to], value);
        _erc777Balances[to] = safeAdd(_erc777Balances[to], value);
        emit Transfer(from, to, value);
    }
    function approve(address spender) external {
        require(isERC777[spender], "not ERC777");

        _approvals[msg.sender][spender] = true;
        emit Approval(msg.sender, spender, 1);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != address(0));
        _approvals[spender][latestSpender] = true;
        latestSpender = spender;
        emit SpenderAdded(spender);
    }
    function transfer(
        address token,
        address from,
        address to,
        uint256 amount
    ) external onlyERC777Holder {
        require(amount > 0);
        _balances[token][from] = sub(_balances[token][from], amount);
        _balances[token][to] = add(_balances[token][to], amount);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function transferOwnership(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function withdraw(address token, uint256 amount) external {
        require(balanceOf(token, msg.sender) >= amount, "insufficient balance");

        _balances[token][msg.sender] = sub(_balances[token][msg.sender], amount);
        _erc777Balances[token] = sub(_erc777Balances[token], amount);

        _withdraw(token, msg.sender, amount);

        emit Withdraw(token, msg.sender, amount, _balanceOf(token));
    }
    function _balanceOf(address token) internal view returns (uint256) {
        return token == ETH ? address(this).balance : _erc777Balances[token];
    }
    function balanceOf(address token, address user) public view returns (uint256) {
        return _balances[token][user];
    }
    function unapprove(address spender) external {
        _approvals[msg.sender][spender] = false;
        emit Approval(msg.sender, spender, 0);
    }
}

