pragma solidity ^0.4.18;

contract ERC20Interface {
    function balanceOf(address _owner) public constant returns (uint256 balance);
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenSale {
    using SafeMath for uint256;
    address public owner;
    uint256 public buyPrice;
    uint256 public sellPrice;
    ERC20Interface public tokenAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function setBuyPrice(uint256 _buyPrice) public onlyOwner {
        buyPrice = _buyPrice;
    }
    function changeToken(address _tokenAddress) public onlyOwner {
        tokenAddress = ERC20Interface(_tokenAddress);
    }
    function sellTokens() public payable {
        uint256 amount = msg.value / sellPrice;
        require(tokenAddress.balanceOf(this) >= amount);
        tokenAddress.transfer(msg.sender, amount);
        Transfer(msg.sender, this, amount);
    }
    function killMe() external onlyOwner {
        tokenAddress.transferFrom(this, msg.sender, tokenAddress.balanceOf(this));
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
    function setSellPrice(uint256 _sellPrice) public onlyOwner {
        sellPrice = _sellPrice;
    }
    function () payable public {
        buyTokens();
    }
    function getBalance(uint256 amountInWeis) public onlyOwner {
        msg.sender.transfer(amountInWeis);
    }
    function buyTokens(uint256 amount) public payable {
        require(this.balance >= amount.div(buyPrice));
        tokenAddress.transferFrom(owner, msg.sender, amount);
        owner.transfer(amount);
        Transfer(tokenAddress, this, amount);
    }
}

