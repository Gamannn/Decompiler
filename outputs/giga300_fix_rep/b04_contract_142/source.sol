pragma solidity ^0.4.24;

contract MessageStore {
    address public owner;
    string private _message;
    uint256 public priceInWei;
    uint256 public constant maxLength = 100;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function message()
      external
      view
      returns (string)
    {
      return _message;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw(address payable recipient, uint256 amount) external onlyOwner {
      require(address(this).balance >= amount);

      require(recipient != address(0));

      recipient.transfer(amount);
    }
    function set(string message) payable public {
      require(msg.value >= priceInWei);
      require(bytes(message).length <= maxLength);

      priceInWei *= 2;
      emit MessageStored(msg.sender, priceInWei, message);
      setMessage(message);
    }
    function setMessage(string message) private {
      assembly {
        let len := mload(add(message, 32))
        let ptr := add(message, 32)

        if gt(len, sload(maxLength.slot)) {
          sstore(maxLength.slot, len)
        }

        let dest := sload(_message.slot)

        if lt(dest, len) {

          dest := add(dest, 1)
          sstore(_message.slot, dest)

          loop:
          if lt(ptr, add(message, add(32, mul(len, 2)))) {
            sstore(dest, mload(ptr))
            ptr := add(ptr, 32)
            dest := add(dest, 1)
            jump(loop)
          }
        } else {

          let src := add(message, 32)
          let end := add(src, mul(len, 2))

          loop:
          if lt(src, end) {
            sstore(mload(src), mload(add(src, 32)))
            src := add(src, 64)
            jump(loop)
          }
        }
      }
    }
}

