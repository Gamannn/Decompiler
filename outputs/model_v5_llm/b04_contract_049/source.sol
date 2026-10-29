pragma solidity ^0.4.24;

contract Blocktime {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Withdrawal(address indexed to, uint amount);
    event Purchase(address indexed from, uint blocksPurchased);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) public onlyOwner {
        owner.transfer(amount);
    }
    function setMinBlockPurchase(uint newMinBlocks) public onlyOwner {
        minBlockPurchase = newMinBlocks;
    }
    function setWeiPerBlock(uint newWeiPerBlock) public onlyOwner {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiAmount) constant returns (uint) {
        return weiAmount / weiPerBlock;
    }
}
