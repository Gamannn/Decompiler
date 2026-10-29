pragma solidity ^0.4.11;

contract BlockStore {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    uint constant MAX_UINT = 2 ** 256 - 1;
    event Store(address indexed addr, uint weiAmount);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function withdraw(uint weiAmount) onlyOwner {
        if (!owner.send(weiAmount)) throw;
    }
    function setMinBlockPurchase(uint newMinBlockPurchase) onlyOwner {
        minBlockPurchase = newMinBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) onlyOwner {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiValue) returns (uint) {
        assert(weiValue >= weiPerBlock * minBlockPurchase);

        return weiValue / weiPerBlock;
    }
}

