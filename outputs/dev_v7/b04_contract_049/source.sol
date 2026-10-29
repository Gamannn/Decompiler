pragma solidity ^0.4.11;

contract BlockBuyer {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Purchase(address indexed buyer, uint blocks);
    modifier onlyOwner { if (msg.sender != owner) throw; _ }

    function withdraw(uint amount) onlyOwner {
        if (!owner.send(amount)) throw;
    }
    function setMinBlockPurchase(uint newMinBlocks) onlyOwner {
    	minBlockPurchase = newMinBlocks;
    }
    function setWeiPerBlock(uint newWeiPerBlock) onlyOwner {
    	weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiAmount) constant returns (uint) {
        return weiAmount / (weiPerBlock * minBlockPurchase);
    }
}

