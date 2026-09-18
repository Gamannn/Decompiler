pragma solidity ^0.4.18;

contract WithdrawalContract {
    using SafeMath for uint;
    address public owner;
    event FundsWithdrawn(address indexed beneficiary, uint amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        emit FundsWithdrawn(msg.sender, msg.value);
    }
    function withdrawAllFunds() external onlyOwner returns(bool success) {
        return withdrawFunds(this, this.balance);
    }
    function withdrawFunds(address beneficiary, uint amount) onlyOwner public returns(bool success) {
        if (amount <= this.balance) {
            if (amount == 0) {
                amount = this.balance;
            }

            require(beneficiary.send(amount));
            return true;
        } else {
            return false;
        }
    }
}
