pragma solidity ^0.4.16;

contract Etheraffle {
    address owner;
    address etheraffle;
    address public upgrade;
    bool locked;
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }
    event ReceiveEtherLog(address indexed _from, uint256 _value, uint256 _timestamp);

    function () payable external {

    }
    function selfDestruct(address _recipient) onlyOwner public {
        require(!locked);
        selfdestruct(_recipient);
    }
    function setEtheraffle(address _etheraffle) onlyOwner public {
        etheraffle = _etheraffle;
    }
    function receiveEther() payable public {
        ReceiveEtherLog(msg.sender, msg.value, now);
    }
}

