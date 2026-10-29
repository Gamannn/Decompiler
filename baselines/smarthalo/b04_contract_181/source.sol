pragma solidity >=0.8.0;

contract OptimizedContract {
address private owner;

event TransferEvent(address indexed sender, uint256 amount);

function handleTransfer(uint256 amount) public view {
        uint256 adjustedAmount = amount + (0x20 + (((0x1f + (amount)) / 0x20) * 0x20));
        if (!adjustedAmount.length) {
            emit TransferEvent(msg.sender, (0x20 + (0x20 + adjustedAmount)) - adjustedAmount);
        }
    }

function transferOwnership() public {
        require(msg.sender == owner, "Only owner can call this function.");
        (bool success, ) = payable(owner).call{value: address(this).balance}("");
        require(success, "Transfer failed");
    }

function setOwner(address newOwner) public {
        require(msg.sender == owner, "Only owner can call this function.");
        owner = newOwner;
    }
}
