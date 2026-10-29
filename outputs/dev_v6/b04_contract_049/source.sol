pragma solidity ^0.4.11;

contract BlockBuyer {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;

    function withdraw(uint amount) {
      if (msg.sender == owner) {
        owner.transfer(amount);
      }
    }
    function setMinBlockPurchase(uint _minBlockPurchase) {
      if (msg.sender == owner) {
        minBlockPurchase = _minBlockPurchase;
      }
    }
    function setWeiPerBlock(uint _weiPerBlock) {
      if (msg.sender == owner) weiPerBlock = _weiPerBlock;
    }
    function blocksForWei(uint weiAmount) constant returns (uint) {
    	return weiAmount / weiPerBlock;
    }
}

