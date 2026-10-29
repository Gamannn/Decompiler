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
    using SafeMath for uint256;
    address public owner;
    uint256 public price;
    ERC20 public token;
    uint256 public totalRise;
    uint256 public constant tokensToSale = 1000000000;
    uint256 public constant priceWithBonus = 0.001 ether;
    bool public burnUnsold = true;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function sendTokens(address _to, uint256 _value) external onlyOwner {
        require(token.balanceOf(this) > _value);

        token.transfer(_to, _value);

        totalRise = totalRise.add(price.mul(_value));
    }
    function withdraw() onlyOwner public returns(bool){
        return token.transfer(owner, this.balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () external payable {
        buyTokens(msg.sender);
    }
    function buyTokens(address beneficiary) internal {
        uint256 weiAmount = msg.value;

        uint256 bonus = weiAmount.mul(1000).div(priceWithBonus);

        require(token.balanceOf(this) > bonus);

        token.transfer(beneficiary, bonus);

        totalRise = totalRise.add(weiAmount);
    }
}

