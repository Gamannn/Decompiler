pragma solidity ^0.4.18;

contract WishBox {
    address owner;
    event LogMakeWish(
        address indexed _sender,
        uint _value,
        string _wish
    );

    function makeWish(string _wish) payable public {
        emit LogMakeWish(msg.sender, msg.value, _wish);
    }
    function withdrawAll() external {
        require(msg.sender == owner);
        owner.transfer(this.balance);
    }
    function changeOwner(address newOwner) external {
        require(msg.sender == owner);
        owner = newOwner;
    }
}

