pragma solidity ^0.4.24;

contract Uselesslightbulb {
    address public owner;
    uint weiPrice = 1000000000000000;
    uint count = 0;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function withdraw() onlyOwner public {
      owner.transfer(address(this).balance);
    }
    function toggle() public payable {
      require(msg.value >= weiPrice);
      count++;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function getCount() external view returns (uint) {
      return count;
    }
}

