pragma solidity ^0.4.24;

interface SacFarmerInterface {
  function harvest() external;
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

contract SacFarmer {
    address public owner;
    address public newOwner;
    uint public toSlaughter;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function fetchvault() public {
      SacFarmerInterface(SacFarmer).harvest();
    }
    function sacUpto(address farmer) public {

        require(toSlaughter >= 1000000000000000000);

        toSlaughter = sub(toSlaughter, 1000000000000000000);

        SacFarmerInterface(farmer).harvest.value(1000000000000000000)();
    }
    function sub(uint a, uint b) internal pure returns (uint) {
      assert(b <= a);
      return a - b;
    }
    function unfetchedVault() public view returns(uint){
      return SacFarmerInterface(0xB172BB8BaAE74F27AdE3211E0C145388D3B4F8D8).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      owner = _newOwner;
    }
    function fetchBalance() external onlyOwner {
        msg.sender.transfer(subtract(address(this).balance, toSlaughter));
    }
    function subtract(uint x, uint y) internal pure returns (uint z) {
      assert((z = x - y) <= x);
    }
    function () external payable {}
    function harvestableBalance() public view returns(uint){
      return SafeMath.sub(this.balance, toSlaughter);
    }
    function sacUp() payable public {
        toSlaughter = safeAdd(toSlaughter, msg.value);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
    }
    function validate() public {
        SacFarmerInterface(owner).harvest();
    }
}
