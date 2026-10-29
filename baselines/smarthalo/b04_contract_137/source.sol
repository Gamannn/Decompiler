pragma solidity >=0.8.0;

contract OptimizedContract {
bytes public constant unresolved_d0e30db0;

bytes32 store_a;

event TransferEvent(address indexed recipient, uint256 amount);

event BalanceCheckEvent();

function CheckBalance() public view returns (uint256) {
        return address(this).balance;
    }

function SendTokens(address recipient, uint256 amount) public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        (bool success, bytes memory ret0) = recipient.transfer(amount);
        emit TransferEvent(recipient, amount);
    }
}
