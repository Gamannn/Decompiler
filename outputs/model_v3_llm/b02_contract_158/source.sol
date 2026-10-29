pragma solidity ^0.4.24;

interface SacFarmerInterface {
    function harvestAllFarms() external;
}

contract SacFarmerVault {
    address public owner;
    address public newOwner;
    mapping (address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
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

contract SacFarmer {
    address public owner;
    address public newOwner;
    mapping (address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function fetchvault() public {
        SacFarmerInterface(SacContract).harvestAllFarms();
    }
    function unfetchedVault() public view returns(uint256){
      return SacFarmerVault(0x31CF8B6E8BB6CB16F23889F902BE86775BB1D0B3).sacUpto(owner);
    }
    function toSnipe() public view returns(uint256){
        return unfetchedVault();
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      owner = _newOwner;
    }
    function () payable public {}
    function fetchBalance() external onlyOwner {
        uint256 balance = sub(address(this).balance, sacUpto);
        msg.sender.transfer(balance);
    }
    function sub(uint256 x, uint256 y) internal pure returns (uint256 z) {
      assert((z = x - y) <= x);
    }
    function harvestableBalance() public view returns(uint256){
      return SafeMath.sub(this.balance,sacUpto[owner]);
    }
    function sacUp() payable public{
    	sacUpto[msg.sender] = safeAdd(sacUpto[msg.sender], msg.value);
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
    	c = a + b;
    	assert(c >= a);
    	return c;
    }
}
