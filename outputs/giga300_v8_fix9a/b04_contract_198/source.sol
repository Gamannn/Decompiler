pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

    if (a == 0) {
      return 0;
    }

    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract EasyInvest {
    address private owner;
    Info public getInfo;
    Invest public invest;
    Withdraw public withdraw;
    struct Info{
        uint rate;
        uint startBlock;
        uint endBlock;
        uint totalInvest;
        uint totalReward;
    }
    struct Invest{
        uint amount;
        uint blockNumber;
        uint reward;
    }
    struct Withdraw{
        uint amount;
        uint blockNumber;
    }
    mapping(address=>Invest[]) public investments;
    mapping(address=>Withdraw[]) public withdrawals;
    modifier onlyOwner(){
        require(msg.sender==owner);
        _;
    }

    function () payable external{
        invest();
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        owner = newOwner;
    }
}

