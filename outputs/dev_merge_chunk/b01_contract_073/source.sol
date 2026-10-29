pragma solidity ^0.4.18;

contract EtherWallet {
    address public owner;
    event Withdrawal(address indexed _to, uint256 _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdrawAllFunds()
        external
        onlyOwner
        returns (bool success)
    {
        return withdrawFunds(msg.sender, this.balance);
    }
    function withdrawFunds(address _to, uint256 _amount)
        external
        onlyOwner
        returns (bool success)
    {

        if (this.balance >= _amount) {

            _to.transfer(_amount != 0 ? _amount : this.balance);

            return true;
        } else {
            return false;
        }
    }
}

