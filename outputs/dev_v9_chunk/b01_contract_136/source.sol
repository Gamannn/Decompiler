pragma solidity ^0.4.24;

contract ERC20BasicInterface {

    string public constant name = "";
    string public constant symbol = "";
    uint8 public constant decimals = 0;
    uint256 public totalSupply = 0;

    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

}

contract ERC20ExtendedInterface is ERC20BasicInterface {

    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);

    event Approval(address indexed owner, address indexed spender, uint256 value);

}

contract ERC777SenderReceiverContractInterface {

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

    }

}

contract ERC777ProxyInterface {

    function initialize(
        ERC777ImplementationInterface erc777token_,
        address owner_,
        address controller_,
        address[] calldata defaultOperators_,
        address[] calldata defaultSpenders_,
        address[] calldata defaultHolders_
    )
    external;

    function getERC777TokenAddress() external view returns(ERC777ImplementationInterface);

    function getController() external view returns(address);

    function getOwner() external view returns(address);

    function getDefaultOperators() external view returns(address[] memory);

    function getDefaultSpenders() external view returns(address[] memory);

    function getDefaultHolders() external view returns(address[] memory);

    function setController(address newController_) external;

    function setOwner(address newOwner_) external;

    function setDefaultOperators(address[] calldata defaultOperators_) external;

    function setDefaultSpenders(address[] calldata defaultSpenders_) external;

    function setDefaultHolders(address[] calldata defaultHolders_) external;

}

contract ERC777PaymentGateway {
    address public owner;
    mapping (address => bool) public isERC777;
    mapping (address => mapping (address => bool)) public isApproved;
    mapping (address => mapping (address => uint256)) public balanceOf;
    mapping (address => uint256) public depositBalanceOf;
    mapping (address => bool) public isSpender;
    ERC777PaymentGatewayInterface public latestSpender;
    ERC20BasicInterface constant public ETH = ERC20BasicInterface(0);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event SpenderAdded(address spender);
    event SpenderRemoved(address spender);
    event ERC777Set(address erc777);
    event ERC777Unset(address erc777);
    event Deposit(address token, address user, uint256 amount);
    event Withdraw(address token, address user, uint256 amount);
    modifier onlyOwner() {
        require(isOwner(msg.sender), "only Owner");
        _;
    }
    modifier onlySpender() {
        require(isSpender[msg.sender], "only Spender");
        _;
    }
    modifier onlyApproved(address user) {
        require(isApproved[user][msg.sender], "only Approved");
        _;
    }
}

interface ERC777PaymentGatewayInterface {

    function deposit(address token, uint256 amount) external payable;

    function withdraw(address token, uint256 amount) external;

}

contract ERC777ImplementationInterface {


    function granularity() external view returns(uint256);
    function defaultOperators() external view returns(address[] memory);
    function initialize(
        address sender,
        string calldata name_,
        string calldata symbol_,
        uint8 decimals_,
        uint256 initialSupply,
        address[] calldata defaultOperators_
    ) external;
    function authorizeOperator(address operator) external;
    function revokeOperatorStatus(address operator) external;
    function isOperatorFor(
        address operator,
        address tokenHolder
    )
    external
    view
    returns(bool);
    function addAuthorizationOperator(address operator) external;
    function removeAuthorizationOperator(address operator) external;
    function defaultOperatorsLength() external view returns(uint256);
    function operatorsLength(address tokenHolder) external view returns(uint256);
    function authorizeSpender(address spender) external;
    function revokeSpenderStatus(address spender) external;
    function isSpender(address spender, address tokenHolder) external view returns(bool);
    function addAuthorizationSpender(address spender) external;
    function removeAuthorizationSpender(address spender) external;
    function spendersLength(address tokenHolder) external view returns(uint256);
    function send(address to, uint256 amount, bytes calldata userData) external;
    function operatorSend(
        address from,
        address to,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
    external;
    function mint(
        address to,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
    external
    returns(bool);
    function burn(uint256 amount, bytes calldata userData, bytes calldata operatorData) external;
    function changeGranularity(uint256 newGranularity) external;
    function setName(string calldata newName) external;
    function setSymbol(string calldata newSymbol) external;
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
    external
    {

        if (!isERC777[msg.sender]) {
            isERC777[msg.sender] = true;
        }

        updateBalance(operator, from, amount);
    }
    function updateBalance(address token, address user, uint256 amount) internal {
        balanceOf[token][user] = safeAdd(balanceOf[token][user], amount);
        depositBalanceOf[token] = safeAdd(depositBalanceOf[token], amount);
        emit Deposit(token, user, amount);
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert(z >= x);
        return z;
    }
    function setERC777(address erc777) external onlyOwner {
        isERC777[erc777] = true;
    }
    function isOwner(address user) public pure returns(bool) {
        return msg.sender == owner;
    }
    function withdrawOverflow(address token) external onlyOwner {
        uint256 overflow = safeSub(balance(), depositBalanceOf[token]);
        withdrawInternal(token, msg.sender, overflow);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns(uint256) {
        assert(x >= y);
        return x - y;
    }
    function withdrawInternal(address token, address user, uint256 amount) internal {
        if (isERC777[token]) {
            ERC777PaymentGatewayInterface erc777 = ERC777PaymentGatewayInterface(token);
            erc777.burn(amount, "", "");
        } else {
            require(ERC20ExtendedInterface(token).transfer(user, amount));
        }
        emit Withdraw(token, user, amount);
    }
    function removeSpender(address spender) external onlyOwner {
        delete isSpender[spender];
        emit SpenderRemoved(spender);
    }
    function unsetERC777(address erc777) external onlyOwner {
        delete isERC777[erc777];
    }
    function tokenFallback(address from_, uint256 value_, bytes calldata data_) external {

        onTransfer(from_, msg.sender, value_);
    }
    function onTransfer(address from, address to, uint256 value) internal {
        updateBalanceOf(to, from, value);
        updateDepositBalanceOf(to, from, value);
        emit Transfer(value, from, to);
    }
    function updateBalanceOf(address user, address token, uint256 value) internal {
        balanceOf[token][user] = safeAdd(balanceOf[token][user], value);
        emit BalanceUpdate(token, user, balanceOf[token][user]);
    }
    function updateDepositBalanceOf(address user, address token, uint256 value) internal {
        depositBalanceOf[token] = safeAdd(depositBalanceOf[token], value);
        emit DepositBalanceUpdate(token, user, depositBalanceOf[token]);
    }
    function emit BalanceUpdate(address token, address user, uint256 balance) internal {

    }
    function approve(address spender) external {
        require(isSpender[spender]);

        isApproved[spender][msg.sender] = true;
        emit Approval(spender, msg.sender);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != address(0));
        isSpender[spender] = true;
        latestSpender = ERC777PaymentGatewayInterface(spender);
        emit SpenderAdded(spender);
    }
    function transfer(
        ERC20BasicInterface token,
        address from,
        address to,
        uint256 amount
    )
    public
    onlySpender
    onlyApproved(from)
    {
        require(amount > 0);
        balanceOf[token][from] = safeSub(balanceOf[token][from], amount);
        balanceOf[token][to] = safeAdd(balanceOf[token][to], amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function withdraw(ERC20BasicInterface token, uint256 amount) public
    {
        require(balanceOf[token][msg.sender] >= amount);
        balanceOf[token][msg.sender] = safeSub(balanceOf[token][msg.sender], amount);
        depositBalanceOf[token] = safeSub(depositBalanceOf[token], amount);
        withdrawInternal(token, msg.sender, amount);
        emit Withdraw(address(token), msg.sender, amount);
    }
    function unapprove(address user) external {
        isApproved[user][msg.sender] = false;
        emit OwnershipTransferred(msg.sender, user);
    }
}


// dropped 2 malformed fragment(s) from the model output
