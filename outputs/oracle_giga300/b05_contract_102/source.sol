pragma solidity ^0.4.21;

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

interface token {
  function transfer(address receiver, uint amount) external;
}

contract KeplerTokenCrowdsale {
    using SafeMath for uint256;
    address public owner;
    uint256 public TokensPerETH;
    token public tokenReward;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event FundTransfer(address backer, uint256 amount, bool isContribution);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function withdrawTokens(address otherTokenAddress, uint256 amount) onlyOwner public {
        token otherToken = token(otherTokenAddress);
        otherToken.transfer(owner, amount);
    }
    function withdraw(uint256 value) onlyOwner public {
        uint256 amount = value * 10**16;
        owner.transfer(amount);
        emit FundTransfer(owner, amount, false);
    }
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function changeEtherPrice(uint256 newEtherPrice) onlyOwner public {
        TokensPerETH = newEtherPrice * 150 / 125;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable public {
    	require(msg.value != 0);
        uint256 amount = msg.value;
        tokenReward.transfer(msg.sender, amount * TokensPerETH);
        emit FundTransfer(msg.sender, amount, true);
    }
}

