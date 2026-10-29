pragma solidity ^0.4.18;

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

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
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
    event SellEvent(uint amountInWei, uint amountOfTokens);

    function setBuyPrice(uint256 price) external onlyOwner{
        buyPrice = price;
    }
    function changeToken(address newTokenAddress) external onlyOwner{
        tokenAddress = ERC20Interface(newTokenAddress);
    }
    function sellTokens() public payable {
        require(tokenAddress.balanceOf(this) >= msg.value.div(sellPrice).mul(100));
        tokenAddress.transfer(msg.sender, msg.value.div(sellPrice).mul(100));
        SellEvent(msg.value, msg.value.div(sellPrice).mul(100));
    }
    function killMe() external onlyOwner{
        tokenAddress.transfer(this.balance);
        selfdestruct(owner);
    }
    function getTokens(uint256 amount) external onlyOwner {
        tokenAddress.transfer(msg.sender, amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function setSellPrice(uint256 _sellPrice) external onlyOwner{
        sellPrice = _sellPrice;
    }
    function () payable public {
        buyTokens();
    }
    function getBalance(uint amountInWei) external onlyOwner payable{
        msg.sender.transfer(amountInWei);
    }
    function buyTokens(uint256 amount) public payable{
        address customerAddress = msg.sender;
        uint256 weiAmount = amount.div(buyPrice);
        uint256 minimalFund = 100;
        require(this.balance >= minimalFund.mul(weiAmount));
        require(tokenAddress.transferFrom(owner, this, amount));
        customerAddress.transfer(minimalFund.mul(weiAmount));
        emit Transfer(owner, customerAddress, amount);
    }
}

