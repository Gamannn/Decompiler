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
    function totalSupply();
    function balanceOf(address owner);
    function send(address to, uint256 amount);
    function authorizeOperator(address operator);
    function revokeOperatorAuthorization(address operator);
    function isOperatorFor(address operator, address tokenHolder);
    function defaultOperators();
    event AuthorizedOperator(address indexed operator, address indexed tokenHolder);
    event RevokedOperator(address indexed operator, address indexed tokenHolder);
}

contract ERC777Proxy {
    function target();
    function forward(bytes data);
}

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

contract ERC777Token is ERC777, Ownable {
    using SafeMath for uint256;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => bool)) approved;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) deposits;
    mapping (address => bool) isERC777;
    address public latestSpender;
    address constant public ETH = address(0);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlySpender {
        require(isSpender(msg.sender), "not a spender");
        _;
    }
    modifier onlyERC777 {
        require(isERC777[msg.sender], "not ERC777");
        _;
    }
}

contract ERC777ProxyImplementation is ERC777Proxy {
    ERC777 private _target;
    address private _owner;

    constructor(ERC777 target, address owner) public {
        require(owner != address(0));
        _target = target;
        _owner = owner;
    }
    function target() public view returns (ERC777) {
        return _target;
    }
    function forward(bytes data) internal {
        uint256 size;
        assembly {
            size := mload(data)
        }
        assert(size == data.length);

        (bool success,) = _target.call.value(0)(data);
        require(success);
    }
    function () external payable {
        if (msg.sender != address(_target)) {
            forward(msg.data);
        } else {
            revert();
        }
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == _owner);
        require(newOwner != address(0));

        _owner = newOwner;
    }
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    ) public {
        if (!approved[from][operator]) {
            approved[from][operator] = true;
        }
        _transfer(from, to, value);
    }
    function _transfer(address from, address to, uint256 value) internal {
        balances[from] = balances[from].add(value);
        balances[to] = balances[to].sub(value);
        emit Transfer(from, to, value);
    }
    function setERC777(address erc777) public onlyOwner {
        isERC777[erc777] = true;
    }
    function isOwner(address account) public view returns (bool) {
        return msg.sender == owner();
    }
    function withdrawOverflow(address token) public {
        require(isSpender(msg.sender), "only spenders can withdraw overflow");

        uint256 balance = getBalance(token, msg.sender);
        uint256 owed = balance.sub(deposits[token]);

        _withdraw(token, msg.sender, owed);
    }
    function getBalance(address token, address holder) internal view returns (uint256) {
        if (token == ETH) {
            return holder.balance;
        } else {
            return ERC777(token).balanceOf(holder);
        }
    }
    function _withdraw(address token, address from, uint256 amount) internal {
        if (token == ETH) {
            from.transfer(amount);
        } else {
            ERC777(token).send(from, amount, "");
        }
    }
    function deposit(address token, uint256 amount) public payable {
        if (token != ETH && msg.value != 0) revert();

        if (token == ETH) {
            depositTo(msg.sender, amount, msg.sender);
        } else {
            depositTo(token, amount, msg.sender);
        }
    }
    function depositTo(address token, uint256 amount, address holder) internal {
        if (!isERC777[token]) {
            balances[holder] = balances[holder].add(amount);
            deposits[token] = deposits[token].add(amount);
            emit Transfer(ETH, holder, amount);
        } else {
            ERC777Proxy proxy = ERC777Proxy(proxyFor(token));
            proxy.forward(abi.encodeWithSignature("send(address,uint256)", holder, amount));
        }
    }
    function removeSpender(address spender) public onlyOwner {
        delete approved[spender];
        emit Approval(spender, address(0), 0);
    }
    function unsetERC777(address _token) public onlyOwner {
        delete isERC777[_token];
    }
    function isSpender(address spender) public view returns(bool) {
        return approved[spender][msg.sender];
    }
    function isApproved(address owner, address spender) public view returns(bool) {
        return approved[owner][spender];
    }
    function isERC777(address addr) public view returns(bool) {
        return isERC777[addr];
    }
    function tokenFallback(address from, uint256 value, bytes) public {
        approve(from, msg.sender, value);
    }
    function approve(address spender) public {
        require(!isERC777[spender]);
        approved[msg.sender][spender] = true;
        emit Approval(msg.sender, spender, 0);
    }
    function addSpender(address spender) public onlyOwner {
        require(spender != address(0));
        approved[ETH][spender] = true;
        latestSpender = spender;
        emit Approval(ETH, spender, uint256(-1));
    }
    function transfer(
        address erc777,
        address from,
        address to,
        uint256 value
    )
        public
        onlySpender
    {
        require(approved[from][msg.sender], "not approved");

        require(value > 0, "value must be greater than zero");

        balances[from][erc777] = balances[from][erc777].sub(value);
        balances[to][erc777] = balances[to][erc777].add(value);
    }
    function balanceOf(address token, address account) public view returns (uint256) {
        return balances[token][account];
    }
    function unapprove(address spender) public {
        approved[msg.sender][spender] = false;
        emit Approval(msg.sender, spender, 0);
    }
}

// dropped 1 malformed fragment(s) from the model output
