pragma solidity >=0.8.0;

contract OptimizedContract {
string public constant TOKEN_NAME = "Automobilecoin";

uint256 public constant TOTAL_SUPPLY = 18;

string public constant SYMBOL = "AUB";

bytes public constant DECIMALS = 0xBytes([49, 46, 48]);

uint256 public totalSupply;

mapping(address => uint256) public balances;

uint256 public transferFee;

address public owner;

uint256 public maxTransferAmount;

uint256 public minTransferAmount;

event Transfer(address indexed from, address indexed to, uint256 value);

function transfer(address recipient) external view returns (uint256) {
        address sender = msg.sender;
        return balances[recipient];
    }

function initialize() external {
        require(msg.sender == owner);
        balances[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply);
    }

function transferTokens(address recipient, uint256 amount) external returns (bool) {
        require(balances[msg.sender] >= amount);
        require(amount <= maxTransferAmount);
        require(amount >= minTransferAmount);

        balances[msg.sender] -= amount;
        balances[recipient] += amount;
        emit Transfer(msg.sender, recipient, amount);
        return true;
    }

function setTransferFee(uint256 fee) external {
        require(msg.sender == owner);
        transferFee = fee;
    }

function setMaxTransferAmount(uint256 amount) external {
        require(msg.sender == owner);
        maxTransferAmount = amount;
    }

function setMinTransferAmount(uint256 amount) external {
        require(msg.sender == owner);
        minTransferAmount = amount;
    }
}
