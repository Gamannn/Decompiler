pragma solidity ^0.4.11;

contract BlockBuyer {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Withdrawal(address indexed to, uint amount);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function withdraw(uint amount) onlyOwner {
        if (!owner.send(amount)) throw;
    }
    function setMinBlockPurchase(uint newMinBlockPurchase) onlyOwner {
        minBlockPurchase = newMinBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) onlyOwner {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiAmount) constant returns (uint) {
        return weiAmount / weiPerBlock;
    }
}
