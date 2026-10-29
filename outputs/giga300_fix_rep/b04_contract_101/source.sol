pragma solidity ^0.4.24;

contract Counter {
    address private _owner;
    uint256 count;
    uint256 public getCount;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == _owner);
      _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(_owner, newOwner);
      _owner = newOwner;
    }
    function withdraw() public onlyOwner {
      _owner.transfer(address(this).balance);
    }
    function toggle() payable public {
        require(msg.value >= getCount);
        getCount += 1;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(_owner);
      _owner = address(0);
    }
    function owner()
      public
      view
      returns (address)
    {
      return _owner;
    }
}

