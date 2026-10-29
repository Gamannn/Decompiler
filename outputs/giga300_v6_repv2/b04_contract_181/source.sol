pragma solidity ^0.4.18;

contract WishBox {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }
    event LogMadeWish(address indexed sender, uint value, string wish);

    function makeWish(string wish) payable {
        emit LogMadeWish(msg.sender, msg.value, wish);
    }
    function withdrawAll() external onlyOwner {
        owner.transfer(this.balance);
    }
    function changeOwner(address newOwner) onlyOwner {
        owner = newOwner;
    }
}

