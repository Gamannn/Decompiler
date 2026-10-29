pragma solidity ^0.4.23;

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

interface TokenContract {
  function transfer(address _recipient, uint256 _amount) external returns (bool);
  function balanceOf(address _holder) external view returns (uint256);
  function transferFrom(address _from, address _to, uint256 _value) external returns (bool);
}

contract VfSE_Token_Exchange {
    using SafeMath for uint256;
    address public owner;
    uint256 public buyPrice;
    uint256 public sellPrice;
    address public tokenAddress;
    uint256 private fullEther = 1 ether;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event SellTransaction(uint256 ethAmount, uint256 tokenAmount);
    event BuyTransaction(uint256 ethAmount, uint256 tokenAmount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function setBuyPrice(uint256 _price) onlyOwner public {
      buyPrice = _price;
    }
    function changeToken(address _address) onlyOwner public {
      tokenAddress = _address;
    }
    function sellTokens() payable public {
      TokenContract tkn = TokenContract(tokenAddress);
      uint256 tokensToSell = msg.value.mul(sellPrice);
      tokensToSell = tokensToSell.div(100);
      require(tkn.balanceOf(address(this)) >= tokensToSell);
      tkn.transfer(msg.sender, tokensToSell);
      emit SellTransaction(msg.value, tokensToSell);
    }
    function killMe() onlyOwner public {
      TokenContract tkn = TokenContract(tokenAddress);
      uint256 tokensLeft = tkn.balanceOf(address(this));
      tkn.transfer(msg.sender, tokensLeft);
      msg.sender.transfer(address(this).balance);
      selfdestruct(owner);
    }
    function getTokens(uint256 _amount) onlyOwner public {
      TokenContract tkn = TokenContract(tokenAddress);
      tkn.transfer(msg.sender, _amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function setSellPrice(uint256 _price) onlyOwner public {
      sellPrice = _price;
    }
    function() payable public {
      sellTokens();
    }
    function getBalance(uint256 _amount) onlyOwner public {
      msg.sender.transfer(_amount);
    }
    function buyTokens(uint256 _amount) public {
      address seller = msg.sender;
      TokenContract tkn = TokenContract(tokenAddress);
      uint256 transactionPrice = _amount.div(buyPrice);
      transactionPrice = transactionPrice.mul(100);
      require (address(this).balance >= transactionPrice);
      require (tkn.transferFrom(msg.sender, address(this), _amount));
      seller.transfer(transactionPrice);
      emit BuyTransaction(transactionPrice, _amount);
    }
}

