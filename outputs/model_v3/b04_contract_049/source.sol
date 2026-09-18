pragma solidity ^0.4.24;

contract BlockBuy {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Withdrawal(address indexed to, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) public onlyOwner {
        if (amount > 0) {
            owner.transfer(amount);
        }
    }
    function setMinBlockPurchase(uint _minBlockPurchase) public onlyOwner {
        minBlockPurchase = _minBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) public onlyOwner {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint _wei) public view returns (uint) {
        return _wei / weiPerBlock;
    }
}
