pragma solidity ^0.4.24;

contract EtherWallet {
    address public owner;
    bool public withdrawAllFunds;
    event Deposit(address indexed _from, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () payable external {
        emit Deposit(msg.sender, msg.value);
    }
    function withdrawFunds(address _toAddress, uint256 _amount) onlyOwner public returns(bool success) {
        if (address(this).balance >= _amount) {
            _toAddress.transfer(_amount);
            return true;
        } else {
            return false;
        }
    }
}
