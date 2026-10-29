pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public userStorageMap;

uint256 public deadline;

uint256 public balanceThreshold;

uint256 public transferLimit;

address public owner;

bool public isActive;

uint256 public lastTransferTime;

bytes32 public storedData;

uint256 public transferAmount;

mapping(address => uint256) public accountBalances;

uint32 public maxTransfers;

uint256 public totalBalance;

address public treasuryAddress;

string public contractName;

mapping(bytes32 => bytes32) public transactionHistory;

event TransferEvent(address indexed sender, address indexed recipient, uint256 amount);

event BalanceUpdate(address indexed account, uint256 newBalance);

function getUserData(address _user) public view returns (bytes32) {
        return userStorageMap[keccak256(abi.encode(_user))];
    }

function setDeadline(uint256 _newDeadline) public {
        deadline = _newDeadline;
    }

function transferFunds(address _recipient, uint256 _amount) public {
        require(isActive, "Contract is inactive");
        require(block.timestamp < deadline, "Transfer deadline exceeded");
        require(accountBalances[msg.sender] >= _amount, "Insufficient balance");

        accountBalances[msg.sender] -= _amount;
        accountBalances[_recipient] += _amount;
        totalBalance += _amount;

        emit TransferEvent(msg.sender, _recipient, _amount);
    }

function updateBalanceThreshold(uint256 _newThreshold) public {
        balanceThreshold = _newThreshold;
    }

function isTransferAllowed(uint256 _amount) public view returns (bool) {
        return _amount <= transferLimit && block.timestamp < deadline;
    }

function setMaxTransfers(uint32 _maxTransfers) public {
        maxTransfers = _maxTransfers;
    }

function withdrawToTreasury() public {
        require(msg.sender == owner, "Only the owner can withdraw");
        require(totalBalance >= transferAmount, "Insufficient funds");

        treasuryAddress.transfer(transferAmount);
        totalBalance -= transferAmount;

        emit BalanceUpdate(treasuryAddress, totalBalance);
    }

function updateContractName(string memory _newName) public {
        contractName = _newName;
    }

function recordTransaction(bytes32 _transactionId, bytes32 _details) public {
        transactionHistory[_transactionId] = _details;
    }
}
