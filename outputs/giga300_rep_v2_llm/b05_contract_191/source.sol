pragma solidity ^0.4.24;

contract EtherWallet {
    event Transfer(address, uint256);
    address public getBalance;
    event LogDepositReceived(
        address indexed _from,
        uint _value
    );

    function () payable external {
        emit LogDepositReceived(msg.sender, msg.value);
    }
    function send(address _to, uint256 _amount) public {
        require(msg.sender == getBalance);
        _to.transfer(_amount);

        Transfer(_to, _amount);
    }
}
