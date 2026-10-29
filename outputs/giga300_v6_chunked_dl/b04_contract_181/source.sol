pragma solidity ^0.4.18;

contract WishBox {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }

    function makeWish(string message) payable {
        emit LogWishMade(msg.sender, msg.value, message);
    }
    function withdrawAll() external payable {
        require(msg.value == 0);
        withdraw();
    }
    function changeOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function withdraw() internal onlyOwner {
        owner.transfer(this.balance);
    }
}

