pragma solidity >=0.8.0;

contract OptimizedContract {
string public constant COIN_NAME = "COINDOGS";

uint256 public constant TOTAL_SUPPLY = 25000000;

string public constant SYMBOL = "DOG";

uint256 public constant MAX_UINT256 = 1022232181175782519422449959246353529728626391810;

uint256 public totalSupply;

uint256 public balanceOf;

mapping(address => uint256) public balances;

mapping(address => mapping(address => uint256)) public allowances;

bool public transferEnabled;

address public owner;

uint256 public feeAmount;

address public feeRecipient;

uint256 public maxTransferAmount;

uint256 public minTransferAmount;

event Transfer(address indexed from, address indexed to, uint256 value);

event Approval(address indexed owner, address indexed spender, uint256 value);

modifier onlyOwner() {
        require(msg.sender == owner, "Not the owner");
        _;
    }

modifier ensureTransferEnabled() {
        require(transferEnabled, "Transfers are disabled");
        _;
    }

function transfer(address recipient, uint256 amount) external ensureTransferEnabled returns (bool) {
        _transfer(msg.sender, recipient, amount);
        return true;
    }

function approve(address spender, uint256 amount) external ensureTransferEnabled returns (bool) {
        _approve(msg.sender, spender, amount);
        return true;
    }

function transferFrom(address sender, address recipient, uint256 amount) external ensureTransferEnabled returns (bool) {
        _transfer(sender, recipient, amount);
        _approve(sender, msg.sender, allowances[sender][msg.sender] - amount);
        return true;
    }

function increaseAllowance(address spender, uint256 addedValue) external ensureTransferEnabled returns (bool) {
        _approve(msg.sender, spender, allowances[msg.sender][spender] + addedValue);
        return true;
    }

function decreaseAllowance(address spender, uint256 subtractedValue) external ensureTransferEnabled returns (bool) {
        uint256 currentAllowance = allowances[msg.sender][spender];
        require(currentAllowance >= subtractedValue, "Insufficient allowance");
        _approve(msg.sender, spender, currentAllowance - subtractedValue);
        return true;
    }

function _transfer(address sender, address recipient, uint256 amount) internal {
        require(balances[sender] >= amount, "Insufficient balance");
        balances[sender] -= amount;
        balances[recipient] += amount;
        emit Transfer(sender, recipient, amount);
    }

function _approve(address owner, address spender, uint256 amount) internal {
        require(owner != address(0), "Zero address");
        require(spender != address(0), "Zero address");
        allowances[owner][spender] = amount;
        emit Approval(owner, spender, amount);
    }

function setFee(uint256 _feeAmount, address _feeRecipient) external onlyOwner {
        feeAmount = _feeAmount;
        feeRecipient = _feeRecipient;
    }

function setMaxTransferAmount(uint256 _maxTransferAmount) external onlyOwner {
        maxTransferAmount = _maxTransferAmount;
    }

function setMinTransferAmount(uint256 _minTransferAmount) external onlyOwner {
        minTransferAmount = _minTransferAmount;
    }

function toggleTransferEnabled() external onlyOwner {
        transferEnabled = !transferEnabled;
    }
}
