pragma solidity ^0.4.24;

contract Wallet {
    address public owner;
    uint constant private MAX_UINT = 2 ** 256 - 1;
    event Withdrawal(address indexed beneficiary, uint amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdrawAllFunds()
        external
        onlyOwner
        returns(bool success)
    {
        return withdrawFunds(msg.sender, 0);
    }
    function withdrawFunds(address beneficiary, uint amount) external onlyOwner returns(bool) {

        if (this.balance >= amount) {
            uint actualAmount = amount != 0 ? amount : this.balance;
            beneficiary.transfer(actualAmount);
            return true;
        } else {
            return false;
        }
    }
}

