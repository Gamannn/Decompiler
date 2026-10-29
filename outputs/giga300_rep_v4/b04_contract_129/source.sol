pragma solidity ^0.4.24;

contract BalanceKeeper {
    event Transfer(address, uint256);
    event Deposit(address, uint256);
    address owner;

    function () payable external {
        emit Deposit(msg.sender, msg.value);
    }
    function getBalance()
    public
    constant
    returns(uint256)
    {
    	return this.balance;
    }
    function send(address _to, uint256 _value) public {
        require(msg.sender == owner);
        _to.transfer(_value);

        Transfer(_to, _value);
    }
}
