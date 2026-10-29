pragma solidity ^0.4.18;

contract MessageContract {
    address public owner;
    string public message;
    uint public priceInWei;
    uint public constant maxLength = 100;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw(address beneficiary, uint amount) external onlyOwner {
        require(this.balance >= amount);
        require(beneficiary != address(0));
        beneficiary.transfer(amount);
    }
    function set(string _message) payable public {
        require(msg.value >= priceInWei);

        require(bytes(_message).length <= maxLength);

        uint newPriceInWei = priceInWei * 2;

        PriceIncreased(newPriceInWei, msg.value, msg.sender, _message);

        priceInWei = newPriceInWei;

        setMessage(_message);
    }
    function setMessage(string _message) internal {
        bytes memory b = bytes(_message);
        delete message;
        assembly {
            let length := mload(b)
            let dest := add(message_slot, 1)
            let src := add(b, 32)
            let count := length
            while gt(count, 0) {
                stow(dest, mload(src))
                dest := add(dest, 32)
                src := add(src, 32)
                count := sub(count, 1)
            }
            mstore(message_slot, length)
        }
    }
    function stow(uint256 dest, uint256 value) pure internal {
        sstore(dest, value);
    }
}

