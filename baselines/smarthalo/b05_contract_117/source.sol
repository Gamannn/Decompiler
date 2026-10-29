pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

mapping(bytes32 => bytes32) public userBalances;

uint256 public lastUpdateTimestamp;

bytes32 public currentHash;

address public owner;

address public recipient;

uint256 public transferAmount;

uint256 public minimumTransfer;

uint256 public maximumTransfer;

uint256 public fee;

mapping(bytes32 => bytes32) public transactionHistory;

uint256 public eventCounter;

event TransferEvent(address indexed sender, address indexed recipient, uint256 amount);

function getRecipientBalance() public view returns (uint256) {
        address recipientAddress = recipient;
        return userBalances[recipientAddress];
    }

function processTransfer(address _recipient, uint256 _amount) public {
        require(block.timestamp < lastUpdateTimestamp, "Transfer too early");
        require(_amount >= minimumTransfer && _amount <= maximumTransfer, "Invalid transfer amount");

        recipient = _recipient;
        transferAmount = _amount;
        fee = calculateFee(transferAmount);

        if (currentHash != 0) {
            revert("Previous transfer not completed");
        }

        currentHash = keccak256(abi.encodePacked(recipient, transferAmount, fee));

        emit TransferEvent(owner, recipient, transferAmount);
        eventCounter++;
    }

function calculateFee(uint256 amount) internal pure returns (uint256) {
        return (amount * 1) / 100;
    }
}
