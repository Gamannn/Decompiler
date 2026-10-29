pragma solidity ^0.4.16;

contract EtheraffleInterface {
  function receiveEther(address user, uint amount, uint time);
  function selfDestruct(address beneficiary);
}

contract Etheraffle {
    address owner;
    bool locked;
    address constant etheraffle_1_0_0 = 0x0eE0FbB0C6A13664526005066150000000000000;
    modifier onlyOwner { if (msg.sender != owner) throw; _ }
    modifier notLocked { if (locked) throw; _ }

    function () payable {}
    function upgrade(address newContract) onlyOwner {
      locked = true;
      EtheraffleInterface(newContract).receiveEther.value(this.balance)(this, this.balance, block.timestamp);
      EtheraffleInterface(newContract).selfDestruct(msg.sender);
    }
    function selfDestruct(address beneficiary) onlyOwner notLocked {
      selfdestruct(beneficiary);
    }
    function setEtheraffle(address etheraffle) onlyOwner {
      owner = etheraffle;
    }
    function receiveEther() payable {
      EtheraffleInterface(etheraffle_1_0_0).receiveEther.value(this.balance)(msg.sender, msg.value, block.timestamp);
    }
}

