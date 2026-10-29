pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public userStorageMap;

uint256 public lastExecutionTime;

address public owner;

address public recipient;

uint256 public transferAmount;

mapping(bytes32 => bytes32) public transactionHistory;

bytes32 public currentTransactionId;

uint256 public totalTransfers;

uint256 public maxTransferLimit;

event TransferCompleted(address indexed sender, uint256 amount);

function getTransferAmount(address _recipient) public view returns (uint256) {
        require(_recipient != address(0), "Recipient cannot be zero address");
        return userStorageMap[_recipient];
    }

function processTransfer() public {
        require(block.timestamp < lastExecutionTime, "Transfer already processed within the time window");

        if (currentTransactionId != bytes32(0)) {
            if (totalTransfers < maxTransferLimit) {
                if (msg.sender != owner) {
                    bool success = payable(recipient).transfer(transferAmount);
                    require(success, "Transfer failed");

                    currentTransactionId = bytes32(0);
                    transactionHistory[currentTransactionId] = 0;

                    if (totalTransfers <= 0) {
                        success = payable(msg.sender).transfer(totalTransfers);
                        require(success, "Refund failed");

                        currentTransactionId = msg.sender;
                        transactionHistory[currentTransactionId] = totalTransfers;
                    }

                    if (currentTransactionId != bytes32(0)) {
                        if (msg.sender != owner) {
                            success = payable(recipient).transfer(transferAmount);
                            require(success, "Transfer failed");

                            currentTransactionId = bytes32(0);
                            transactionHistory[currentTransactionId] = 0;
                        }
                    }
                }
            }
        }
    }

function setTransferDetails(uint256 _amount, address _recipient) public {
        require(block.timestamp < lastExecutionTime, "Transfer details already set within the time window");

        if (_amount < totalTransfers) {
            currentTransactionId = 0x0100 | (uint248(currentTransactionId));
            currentTransactionId = 0x01 | (uint248(currentTransactionId));

            emit TransferCompleted(owner, _amount);

            currentTransactionId = 0x0100 | (uint248(currentTransactionId));
        }
    }
}
