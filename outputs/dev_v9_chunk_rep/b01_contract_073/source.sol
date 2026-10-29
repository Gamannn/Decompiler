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
        public
        onlyOwner
        returns (bool success)
    {
        return withdrawFunds(msg.sender, this.balance);
    }
    function withdrawFunds(address beneficiary, uint amount)
        public
        onlyOwner
        returns (bool success)
    {

        if (this.balance >= amount) {

            if (amount == 0) {
                amount = this.balance;
            }

            beneficiary.transfer(amount);

            return true;
        } else {
            return false;
        }
    }
}

