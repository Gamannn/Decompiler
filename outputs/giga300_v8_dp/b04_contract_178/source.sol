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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenSale {
    event OwnershipTransferred(address owner, address newOwner);
    using SafeMath for uint256;
    address public owner;
    uint256 constant BONUS_TOKENS = 1000000000;
    uint256 constant TOTAL_SUPPLY = 100000000000;
    uint256 constant MIN_ETH = 0.001 ether;
    uint256 constant MAX_ETH = 100 ether;
    uint256 constant TOKEN_RATIO = 1000;
    uint256 constant DECIMALS = 10 ** 18;
    uint256 constant INITIAL_PRICE = 1000;
    uint256 constant PRICE_RISE = 100;
    uint256 constant BURN_PERCENT = 10;
    ERC20 public token;
    uint256 public price = INITIAL_PRICE;
    uint256 public priceWithBonus = INITIAL_PRICE.mul(TOKEN_RATIO).add(BONUS_TOKENS.mul(DECIMALS));
    uint256 public totalRise = 0;
    uint256 public tokensToSale = TOTAL_SUPPLY.sub(BONUS_TOKENS);
    bool public burnUnsold = true;
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function sendTokens(address beneficiary, uint256 amount) external onlyOwner {
        require(token.balanceOf(this) > amount);

        token.transfer(beneficiary, amount);

        priceWithBonus = price.mul(TOKEN_RATIO).add(amount.mul(DECIMALS));

        totalRise = totalRise.add(priceWithBonus.sub(INITIAL_PRICE.mul(TOKEN_RATIO)).mul(amount).div(DECIMALS));
    }
    function withdraw() external onlyOwner returns(bool){
        return token.transfer(owner, this.balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () external payable {
        uint256 amount = msg.value.mul(DECIMALS).div(price);
        assert(amount > 0);

        assert(token.balanceOf(this) >= amount);
        token.transfer(msg.sender, amount);

        totalRise = totalRise.add(msg.value);
    }
}

