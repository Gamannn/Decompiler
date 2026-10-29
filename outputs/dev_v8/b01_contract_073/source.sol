pragma solidity ^0.4.18;

contract EtherWallet {
    address public owner;
    event Withdrawal(address indexed _to, uint _amount);
    modifier onlyOwner {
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
    function withdrawFunds(address _to, uint _amount)
    public
    onlyOwner
    returns (bool success)
    {
        if (this.balance >= _amount) {

            if (_amount == 0) {
                _amount = this.balance;
            }

            if (!_to.send(_amount)) revert();
            else return true;
        } else {
            return false;
        }
    }
}

