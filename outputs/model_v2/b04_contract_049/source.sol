pragma solidity ^0.4.24;

contract BlockBuyer {
    address owner;
    mapping (address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Withdrawal(address indexed _to, uint _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) external onlyOwner {
        if(amount > 0) {
            msg.sender.transfer(amount);
        }
    }
    function setMinBlockPurchase(uint _minBlockPurchase) external onlyOwner {
        minBlockPurchase = _minBlockPurchase;
    }
    function setWeiPerBlock(uint _weiPerBlock) external onlyOwner {
        weiPerBlock = _weiPerBlock;
    }
    function blocksForWei(uint _wei) public view returns (uint) {
        return _wei / weiPerBlock;
    }
}
