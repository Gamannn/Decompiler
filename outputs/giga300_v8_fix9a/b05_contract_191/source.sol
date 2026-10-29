pragma solidity ^0.4.24;

contract Wallet {
    address owner;
    uint constant private MAX_UINT = 2**256 - 1;
    mapping(address => uint) balances;
    uint public getBalance;
    event Sent(address indexed to, uint amount);

    function () external payable {
        emit Sent(msg.sender, msg.value);
    }
    function send(address _to, uint _amount) public {
        require(msg.sender == owner);

        _to.transfer(_amount);

        emit Sent(_to, _amount);
    }
}

