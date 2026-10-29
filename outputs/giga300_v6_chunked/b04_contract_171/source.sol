pragma solidity ^0.5.16;

contract ERC721Interface {

    function totalSupply() external view returns (uint256);
    function balanceOf(address _owner) external view returns (uint256);
    function ownerOf(uint256 _tokenId) external view returns (address);
    function approve(address _to, uint256 _tokenId) external;
    function transferFrom(address _from, address _to, uint256 _tokenId) external;
}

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

contract KittySires {
    address public owner;
    uint256 public auctionCreationReward = 0.001 ether;
    mapping (uint256 => bool) public kittyIsWhitelisted;
    uint256 public numberOfWhitelistedKitties = 0;
    mapping (uint256 => uint256) public startingSiringPriceForKitty;
    uint256 public globalEndingSiringPrice = 0.0001 ether;
    uint256 public globalAuctionDuration = 1 days;
    ERC721Interface public kittyCoreAddress;
    address public kittySiresAddress;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    function () external payable { }
    function ownerWithdrawKitty(address _kittyAddress, uint256 _kittyId) public onlyOwner {
        kittyCoreAddress.transfer(_kittyAddress, _kittyId);
    }
    function ownerChangeGlobalAuctionDuration(uint256 _newDuration) public onlyOwner {
        globalAuctionDuration = _newDuration;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function ownerWithdrawAllEarnings() public onlyOwner {
        uint256 earnings = address(this).balance;
        uint256 reward = SafeMath.mul(numberOfWhitelistedKitties, auctionCreationReward);

        if (earnings > reward) {
            msg.sender.transfer(SafeMath.sub(earnings, reward));
        }
    }
    function ownerChangeAuctionCreationReward(uint256 _newAuctionCreationReward) public onlyOwner {
        auctionCreationReward = _newAuctionCreationReward;
    }
    function ownerChangeGlobalEndingSiringPrice(uint256 _newGlobalEndingSiringPrice) public onlyOwner {
        globalEndingSiringPrice = _newGlobalEndingSiringPrice;
    }
    function ownerChangeStartingSiringPrice(uint256 _kittyId, uint256 _startingSiringPrice) public onlyOwner {
        startingSiringPriceForKitty[_kittyId] = _startingSiringPrice;
    }
    function emergencyWithdraw() public onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function ownerCancelSiringAuction(uint256 _kittenId) public onlyOwner {
        _cancelSiringAuction(_kittenId);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function _cancelSiringAuction(uint256 _kittenId) internal {
        kittyCoreAddress.transferFrom(kittySiresAddress, owner, _kittenId);
    }
}

