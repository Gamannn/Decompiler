pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract BlockSale {
    using SafeMath for uint;
    address owner;
    mapping(address => uint) public expirations;
    uint public weiPerBlock;
    uint public minBlockPurchase;
    event Withdrawal(address indexed beneficiary, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) public {
        if (msg.sender == owner && amount > 0) {
            msg.sender.transfer(amount);
        }
    }
    function setMinBlockPurchase(uint newMinBlockPurchase) external onlyOwner {
        minBlockPurchase = newMinBlockPurchase;
    }
    function setWeiPerBlock(uint newWeiPerBlock) external onlyOwner {
        weiPerBlock = newWeiPerBlock;
    }
    function blocksForWei(uint weiAmount) public view returns (uint) {
        require(weiAmount >= weiPerBlock.mul(minBlockPurchase));
        require(weiPerBlock != 0);
        return weiAmount.div(weiPerBlock);
    }
}
