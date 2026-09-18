pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract DekzCoinCrowdsale {
    using SafeMath for uint256;
    MintableToken public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] messages;
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function getMessageCount() public returns (uint) {
      return messages.length;
    }
    function leaveMessage(string message) public returns (bool) {
      messages.push(message);
      return true;
    }
    function changeDekzAddress(address _newAddress) public returns (bool) {
      require(msg.sender == wallet || msg.sender == owner);
      wallet = _newAddress;
    }
    function takeAllTheMoney(address beneficiary) public returns (bool) {
      require(msg.sender == wallet);
      require(hasEnded());
      beneficiary.transfer(this.balance);
      uint256 tokens = rate.mul(1000000 ether);
      token.mint(beneficiary, tokens);
      TokenPurchase(msg.sender, beneficiary, 0, tokens);
      return true;
    }
    function getMessage(uint index) public returns (string) {
      require(index <= (messages.length - 1));
      return messages[index];
    }
    function buyTokens(address beneficiary) public payable {
      require(beneficiary != 0x0);
      require(validPurchase());

      uint256 weiAmount = msg.value;

      uint256 tokens = weiAmount.mul(rate);

      weiRaised = weiRaised.add(weiAmount);

      token.mint(beneficiary, tokens);
      TokenPurchase(msg.sender, beneficiary, weiAmount, tokens);

      forwardFunds();
    }
    function hasEnded() public constant returns (bool) {
      return now > endTime;
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable {
      buyTokens(msg.sender);
    }
}
