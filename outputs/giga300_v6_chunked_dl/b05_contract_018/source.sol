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
        emit ReceiveEther(msg.sender, msg.value, now);
    }
}

