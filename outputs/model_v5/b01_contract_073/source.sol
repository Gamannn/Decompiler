pragma solidity ^0.4.24;

contract FundWallet {
    address public owner;
    bool public withdrawAllFunds;
    event Withdrawal(address indexed _to, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdrawFunds(address _toAddress, uint256 _amount) public onlyOwner returns(bool success){
        if (address(this).balance >= _amount) {

            if (_amount != 0) {
                _toAddress.transfer(_amount);
            } else {
                _toAddress.transfer(address(this).balance);
            }

            return true;
        } else {
            return false;
        }
    }
}
