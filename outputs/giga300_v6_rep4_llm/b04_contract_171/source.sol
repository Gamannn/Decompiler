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

    function () external payable {}
    function ownerWithdrawKitty(address payable _kittyOwner, uint256 _kittyId) public onlyOwner {
        kittyCoreAddress.transferFrom(kittySiresAddress, _kittyOwner, _kittyId);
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
        uint256 maxEarnings = numberOfWhitelistedKitties * auctionCreationReward;

        if (earnings > maxEarnings) {
            msg.sender.transfer(SafeMath.sub(earnings, maxEarnings));
        }
    }
    function ownerChangeAuctionCreationReward(uint256 _newAuctionCreationReward) public onlyOwner {
        auctionCreationReward = _newAuctionCreationReward;
    }
    function isOwner() public view returns(bool) {
      return msg.sender == owner;
    }
    function ownerChangeGlobalEndingSiringPrice(uint256 _newEndingSiringPrice) public onlyOwner {
        globalEndingSiringPrice = _newEndingSiringPrice;
    }
    function ownerChangeStartingSiringPrice(uint256 _kittenId, uint256 _startingSiringPrice) public onlyOwner {
        startingSiringPriceForKitty[_kittenId] = _startingSiringPrice;
    }
    function createAuction(uint256 _kittyId) public {
        require(kittyIsWhitelisted[_kittyId] == true, "kitty is not whitelisted");
        kittyCoreAddress.approve(kittySiresAddress, _kittyId);
        if (address(this).balance >= auctionCreationReward) {
            msg.sender.transfer(auctionCreationReward);
        }
    }
    function emergencyWithdraw() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function ownerWhitelistKitty(uint256 _kittyId, bool _isWhitelisted) public onlyOwner {
        require(kittyIsWhitelisted[_kittyId] != _isWhitelisted, "Cannot set the same value twice");
        kittyIsWhitelisted[_kittyId] = _isWhitelisted;
        if (_isWhitelisted) {
            numberOfWhitelistedKitties = SafeMath.add(numberOfWhitelistedKitties, 1);
        } else {
            numberOfWhitelistedKitties = SafeMath.sub(numberOfWhitelistedKitties, 1);
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function ownerCancelSiringAuction(uint256 _kittenId) public onlyOwner {
        kittyCoreAddress.transfer(kittySiresAddress, _kittenId);
    }
}

