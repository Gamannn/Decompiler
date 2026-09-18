pragma solidity ^0.4.24;

contract FundTransfer {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        emit TransferReceived(msg.sender, msg.value);
    }
    function withdrawAllFunds() external onlyOwner returns(bool success) {
        return withdrawFunds(owner, address(this).balance);
    }
    function withdrawFunds(address beneficiary, uint256 amount) external onlyOwner returns(bool success) {
        if (amount < balanceOf()) {
            return beneficiary.send(amount);
        } else {
            return false;
        }
    }
}
