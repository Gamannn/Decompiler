pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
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
}

contract ERC777TokenReceiver {
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    )
        public
    {
        (void)operator;
        (void)from;
        (void)to;
        (void)amount;
        (void)userData;
        (void)operatorData;
    }
}

interface ERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender)
        external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value)
        external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );

    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
}

contract ERC777 {
    using SafeMath for uint256;
    bytes private _name;
    bytes private _symbol;
    uint256 private _totalSupply;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => bool)) private _allowed;
    mapping (address => bool) private _whitelist;
    mapping (address => mapping (address => bool)) private _approved;
    mapping (address => uint256) private _depositBalance;
    mapping (address => bool) private _erc777;
    address public owner;
    address constant public ETH = 0x0;
    address public latestSpender;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address indexed account, address indexed token, uint256 value);
    event Withdrawal(address indexed account, address indexed token, uint256 value);
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    modifier onlyOwner() {
        require(isOwner(msg.sender));
        _;
    }
    modifier onlySpender() {
        require(_approved[msg.sender][latestSpender]);
        _;
    }

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    ) external {
        if (!_whitelist[msg.sender]) {
            _whitelist[msg.sender] = true;
        }
        _transfer(operator, from, to, amount);
    }
    function _transfer(address operator, address from, address to, uint256 amount) internal {
        require(to != address(0));

        _balances[from] = _balances[from].sub(amount);
        _balances[to] = _balances[to].add(amount);

        emit Transfer(from, to, amount);
    }
    function setERC777(address _token) external onlyOwner {
        _erc777[_token] = true;
    }
    function isOwner(address addr) public view returns (bool) {
        return owner == addr;
    }
    function withdrawOverflow(address token) external onlyOwner {
        uint256 overflow = getOverflow(token, msg.sender);
        doWithdraw(token, msg.sender, overflow);
    }
    function getOverflow(address token, address holder) private view returns (uint256) {
        if (token == ETH) {
            return holder.balance.sub(getDepositBalance(token, holder));
        } else {
            return ERC20(token).balanceOf(holder).sub(getDepositBalance(token, holder));
        }
    }
    function doWithdraw(address token, address holder, uint256 amount) private {
        require(amount > 0);
        _depositBalance[holder][token] = getDepositBalance(token, holder).sub(amount);
        emit Withdrawal(holder, token, amount);
        if (token == ETH) {
            holder.transfer(amount);
        } else {
            ERC20(token).transfer(holder, amount);
        }
    }
    function deposit(address token, uint256 amount) external payable {
        require(token == ETH || msg.value == 0);

        if (token == ETH) {
            _depositFor(msg.sender, msg.value);
        } else {
            require(ERC777(token).operatorSend.value(amount)(msg.sender, this, amount, "", ""));
            _depositFor(msg.sender, amount);
        }
    }
    function _depositFor(address account, uint256 amount) private {
        _balances[account] = _balances[account].add(amount);
        _depositBalance[account] = _depositBalance[account].add(amount);
        emit Deposit(account, ETH, amount);
    }
    function removeSpender(address spender) external onlyOwner {
        delete _approved[spender];
        emit ERC777Unapprover(owner, spender);
    }
    function unsetERC777(address _token) external onlyOwner {
        delete _erc777[_token];
    }
    function isSpender(address spender) external view returns (bool) {
        return _erc777[spender];
    }
    function isApproved(address owner, address spender) external view returns (bool) {
        return _approved[owner][spender];
    }
    function isERC777(address token) external view returns (bool) {
        return _erc777[token];
    }
    function tokenFallback(address from, uint256 value, bytes data) external {
        transferFrom(ETH, msg.sender, from, value);
    }
    function transferFrom(
        address token,
        address from,
        address to,
        uint256 value
    )
        public
    {
        _transfer(token, from, to, value);
    }
    function approve(address spender) external {
        require(_erc777[spender]);

        _approved[msg.sender][spender] = true;
        emit Approval(msg.sender, spender, 1);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != 0x0);
        _erc777[spender] = true;
        latestSpender = spender;
        emit Approval(owner, spender, uint(-1));
    }
    function transfer(
        address token,
        address from,
        address to,
        uint256 value
    )
        public
        onlyERC777(token)
        onlyApproved(from, msg.sender)
        nonZero(value)
    {
        _transfer(token, from, to, value);
    }
    function onlyERC777(address token) view internal {
        require(_erc777[token]);
    }
    function onlyApproved(address owner, address spender) view internal {
        require(_approved[owner][spender]);
    }
    function nonZero(uint256 value) view internal {
        require(value > 0);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function withdraw(address token, uint256 amount) public {
        require(balanceOf(token, msg.sender) >= amount);
        _balances[token][msg.sender] = _balances[token][msg.sender].sub(amount);
        _depositBalance[token] = _depositBalance[token].sub(amount);
        _withdraw(token, msg.sender, amount);
        emit Withdrawal(msg.sender, token, amount);
    }
    function _withdraw(address token, address payable to, uint256 amount) private {
        if (token == ETH) {
            to.transfer(amount);
        } else {
            require(ERC20(token).transfer(to, amount));
        }
    }
    function balanceOf(address token, address account) public view returns (uint256) {
        return _balances[token][account];
    }
    function unapprove(address spender) external {
        _approved[msg.sender][spender] = false;
        emit Approval(msg.sender, spender, 0);
    }
}
