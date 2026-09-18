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

contract ERC777Proxy {
    ERC777 private _token;
    mapping (address => bool) private _operators;
    mapping (address => mapping (address => bool)) private _approvals;
    mapping (address => uint256) private _balances;
    mapping (address => uint256) private _allowedSpending;
    mapping (address => bool) private _erc777;
    address public latestSpender;
    address constant public ETH = 0x0;
    address public owner;
    modifier onlyOwner() {
        require(isOwner(msg.sender), "Ownable: caller is not the owner");
        _;
    }
    modifier onlySpender() {
        require(isSpender(msg.sender), "only spender allowed");
        _;
    }
    modifier onlyERC777(address token) {
        require(isERC777(token), "only ERC777 token allowed");
        _;
    }
}

interface ERC20 {
    function transfer(address to, uint256 value);
}

contract ERC777 {
    event Sent(
        address indexed operator,
        address indexed from,
        address indexed to,
        uint amount,
        bytes userData,
        bytes operatorData
    );
    event AuthorizedOperator(address indexed operator, address indexed tokenHolder);
    event RevokedOperator(address indexed operator, address indexed tokenHolder);
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );

    function totalSupply();
    function balanceOf(address owner);
    function send(address to, uint amount);
    function authorizeOperator(address operator);
    function revokeOperatorAuthorization(address operator);
    function isOperatorFor(address operator, address tokenHolder);
    function transferFrom(address from, address to, uint amount);
    function operatorSend(address from, address to, uint amount, bytes userData, bytes operatorData);
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    ) external {

        if (!_operators[msg.sender]) {
            _operators[msg.sender] = true;
        }

        _transfer(from, to, value);
    }
    function _transfer(address from, address to, uint256 value) private {
        _balances[from] = sub(_balances[from], value);
        _balances[to] = add(_balances[to], value);
        emit Transfer(from, to, value);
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
    function setERC777(ERC777 token) external onlyOwner {
        _erc777[address(token)] = true;
    }
    function isOwner(address account) public view returns (bool) {
        return account == owner;
    }
    function withdrawOverflow(address token) external onlyOwner {
        if (token == ETH) {
            msg.sender.transfer(address(this).balance - ERC777(ETH).balanceOf(address(this)));
        } else {
            uint256 amount = ERC777(token).balanceOf(address(this));
            ERC20(token).transfer(msg.sender, amount - ERC777(token).balanceOf(address(this)));
        }
    }
    function deposit(address token, uint256 amount) external payable {

        if (token != ETH && msg.value == 0) revert();

        if (token == ETH) {
            depositTo(msg.sender, amount);
        } else {
            depositTo(ERC777Proxy(token).latestSpender(), amount);
        }
    }
    function depositTo(address to, uint256 amount) private {
        _transferTokens(to, amount);
    }
    function _transferTokens(address to, uint256 amount) private {
        _balances[to] = add(_balances[to], amount);
        _totalSupply = add(_totalSupply, amount);

        emit Transfer(to, amount);
    }
    function removeSpender(address spender) external onlyOwner {
        delete _approvals[spender];
        emit Revoked(spender);
    }
    function unsetERC777(address token) external onlyOwner {
        _operators[token] = false;
    }
    function isSpender(address spender) view public returns(bool) {
        return _approvals[spender];
    }
    function isApproved(address owner, address spender) view public returns(bool) {
        return _approvals[owner][spender];
    }
    function isERC777(address token) external view returns(bool);
    function tokenFallback(address from, uint256 value, bytes data) external;
    function approve(address spender) external {
        require(_erc777[spender], "only ERC777 token allowed");

        _approvals[msg.sender][spender] = true;
        emit Approval(spender, msg.sender);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != address(0));
        _erc777[spender] = true;
        latestSpender = spender;
        emit AddSpender(spender);
    }
    function transfer(
        address token,
        address from,
        address to,
        uint256 amount
    ) external onlyERC777(token) onlySpender {
        require(amount > 0);

        _balances[from] = sub(_balances[from], amount);
        _balances[to] = add(_balances[to], amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function balanceOf(ERC777 token, address holder) external view returns (uint);
    function unapprove(address spender) external;
}

// dropped 1 malformed fragment(s) from the model output
