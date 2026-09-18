pragma solidity ^0.4.18;

contract BlockTokenSale {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    uint constant BLOCKS_PER_YEAR = 5256000 / 3;
    uint constant MIN_WEI_PER_BLOCK = 10 finney;
    event Withdrawal(address indexed to, uint amount);
    modifier onlyOwner { require(msg.sender == owner); _; }

    function withdraw(uint amount) onlyOwner external {
        if (amount > 0) {
            owner.transfer(amount);
        }
    }
    function setMinBlockPurchase(uint newMinBlockPurchase) onlyOwner external {
        minBlockPurchase = newMinBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) onlyOwner external {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiAmount) view public returns (uint) {
        return weiAmount / weiPerBlock;
    }
}
