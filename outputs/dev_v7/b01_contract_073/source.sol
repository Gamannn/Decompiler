pragma solidity ^0.4.18;

contract EtherWallet {
    address public owner;
    event Deposit(address indexed _from, uint256 _value);
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function () payable {
    	Deposit(msg.sender, msg.value);
    }
    function withdrawAllFunds() onlyOwner returns(bool success) {
        return withdrawFunds(msg.sender, 0);
    }
    function withdrawFunds(address _to, uint256 _amount) onlyOwner returns (bool success) {
        if (this.balance >= _amount) {

            if (_amount == 0) {
                _amount = this.balance;
            }

            if (!_to.send(_amount)) revert();
            return true;
        } else {
            return false;
        }
    }
}

