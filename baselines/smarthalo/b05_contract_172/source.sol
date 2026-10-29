pragma solidity >=0.8.0;

contract OptimizedContract {
string public constant TOKEN_SYMBOL = "AUSCOIN";

uint256 public constant TOTAL_SUPPLY = 63000000000000000000000000;

uint256 public constant DECIMALS = 18;

bytes public constant VERSION = 0xBytes([49, 46, 48]);

mapping(address => uint256) public balances;

mapping(address => mapping(address => uint256)) public allowances;

uint256 public totalSupply;

string public tokenName;

address public owner;

event Transfer(address indexed from, address indexed to, uint256 value);

event Approval(address indexed owner, address indexed spender, uint256 value);

function transfer(address recipient, uint256 amount) public returns (bool) {
        require(balances[msg.sender] >= amount, "Insufficient balance");
        balances[msg.sender] -= amount;
        balances[recipient] += amount;
        emit Transfer(msg.sender, recipient, amount);
        return true;
    }

function approve(address spender, uint256 amount) public returns (bool) {
        allowances[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

function transferFrom(address sender, address recipient, uint256 amount) public returns (bool) {
        require(balances[sender] >= amount, "Insufficient balance");
        require(allowances[sender][msg.sender] >= amount, "Allowance exceeded");

        balances[sender] -= amount;
        balances[recipient] += amount;
        allowances[sender][msg.sender] -= amount;
        emit Transfer(sender, recipient, amount);
        return true;
    }
}
