pragma solidity ^0.4.18;

contract MessageStore {
    event MessageSet(uint256, uint256, address);
    event OwnershipTransferred(address, address);
    address public owner;
    string public message;
    uint public priceInWei;
    uint public maxLength;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function withdraw(address beneficiary, uint amount) external onlyOwner {

        require(this.balance >= amount);

        require(beneficiary != address(0));

        beneficiary.transfer(amount);
    }
    function set(string m) payable public {
        require(msg.value >= priceInWei);
        require(bytes(m).length <= maxLength);

        uint maxPrice = priceInWei * 2;
        priceInWei = maxPrice;

        setMessage(m, true);
    }
    function setMessage(string m, bool logIt) internal {
        if(logIt) {
            MessageSet(uint256(keccak256(m)), priceInWei, msg.sender);
        }

        message = m;
    }
}

