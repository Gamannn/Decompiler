pragma solidity ^0.4.18;

contract TokenSale {
    address public owner;
    uint256 public buyPrice;
    uint256 public sellPrice;
    ERC20BasicInterface public tokenAddress;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20BasicInterface is TokenSale {
    event OwnershipTransferred(address, address);
    uint256 public totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event SellEvent(uint256 ethValue, uint256 tokenAmount);

    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    function setBuyPrice(uint256 price) public onlyOwner{
        buyPrice = price;
    }
    function changeToken(address newTokenAddress) public onlyOwner {
        tokenAddress = ERC20BasicInterface(newTokenAddress);
    }
    function sellTokens() payable public {
        require(tokenAddress.balanceOf(this) >= SafeMath.div(SafeMath.mul(msg.value, sellPrice), 100));
        tokenAddress.transfer(msg.sender, SafeMath.div(SafeMath.mul(msg.value, sellPrice), 100));
        SellEvent(msg.value, SafeMath.div(SafeMath.mul(msg.value, sellPrice), 100));
    }
    function killMe() public onlyOwner {
        tokenAddress.transfer(owner, tokenAddress.balanceOf(this));
        msg.sender.transfer(this.balance);
        selfdestruct(owner);
    }
    function getTokens(uint256 amount) public onlyOwner {
        tokenAddress.transfer(msg.sender, amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setSellPrice(uint256 priceInWei) public onlyOwner{
        sellPrice = priceInWei;
    }
    function () payable public {
        buyTokens(msg.value);
    }
    function getBalance(uint256 amount) public onlyOwner{
        msg.sender.transfer(amount);
    }
    function buyTokens(uint256 numTokens) public {
        address buyer = msg.sender;
        uint256 weiAmount = numTokens.div(buyPrice);

        require(this.balance >= SafeMath.mul(weiAmount, 100));

        require(tokenAddress.transferFrom(owner, this, numTokens));
        buyer.transfer(weiAmount);
        emit Transfer(this, buyer, numTokens);
    }
}

