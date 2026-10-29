pragma solidity ^0.4.16;

contract EtheraffleInterface {
    event Upgrade(uint256, uint256, uint256);
  function receiveEther(address sender, uint value, uint timestamp);
  function upgrade(address newContract);
}

contract Etheraffle is EtheraffleInterface {
    address owner;
    bool locked;
    address constant etheraffle_1_0_0 = 0x0eE0FbB0C6A13664526005066150000000000000;
    modifier onlyOwner { if (msg.sender != owner) throw; _; }
    modifier notLocked { if (locked) throw; _; }

    function () payable {}
    function upgrade(address newContract) onlyOwner {
      locked = true;
      EtheraffleInterface(newContract).upgrade(this);
      emit Upgrade(newContract, this.balance, now);
    }
    function selfDestruct(address beneficiary) onlyOwner notLocked {
      selfdestruct(beneficiary);
    }
    function setEtheraffle(address etheraffle) onlyOwner {
      owner = etheraffle;
    }
    function receiveEther() payable {
      emit Receive(msg.sender, msg.value, now);
    }
}