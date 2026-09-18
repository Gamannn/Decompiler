pragma solidity ^0.4.4;

contract Registry {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;

    function withdraw(uint weiValue) {
      if (msg.sender == owner) owner.transfer(weiValue);
    }
    function setMinBlockPurchase(uint newMinBlockPurchase) {
      if (msg.sender == owner) minBlockPurchase = newMinBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) {
      if (msg.sender == owner) weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiValue) returns (uint) {
      assert(weiValue >= weiPerBlock * minBlockPurchase);
      return weiValue / weiPerBlock;
    }
}
