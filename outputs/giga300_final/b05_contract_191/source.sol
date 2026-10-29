pragma solidity ^0.4.24;

contract EtherWallet {
    address public getBalance;
    event LogDepositReceived(
        address indexed _from,
        uint _value
    );
    event Transfer(
        address indexed _to,
        uint256 _amount
    );

    function () payable external {
        emit LogDepositReceived(msg.sender, msg.value);
    }

    function send(address _to, uint256 _amount) public {
        require(msg.sender == getBalance);
        _to.transfer(_amount);
        emit Transfer(_to, _amount);
    }
}