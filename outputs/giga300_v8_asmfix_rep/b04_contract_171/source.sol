pragma solidity ^0.5.16;

contract ERC721Interface {

    event Transfer(address indexed _from, address indexed _to, uint256 indexed _tokenId);
    event Approval(address indexed _owner, address indexed _approved, uint256 indexed _tokenId);

    function totalSupply() external view returns (uint256);
    function balanceOf(address _owner) external view returns (uint256);
    function ownerOf(uint256 _tokenId) external view returns (address);
    function approve(address _to, uint256 _tokenId) external;
    function transferFrom(address _from, address _to, uint256 _tokenId) external;
    function safeTransferFrom(address _from, address _to, uint256 _tokenId) external;
}

interface KittySiresInterface {
    function getAuctionData(uint256 _kittenId) external view returns (
        uint256 startingPrice,
        uint256 endingPrice,
        uint256 duration,
        uint256 startedAt
    );
    function cancelAuction(uint256 _kittenId) external;
    function withdrawAuctionProceeds(uint256 _kittenId) external;
}

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a, "SafeMath: subtraction overflow");
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0, "SafeMath: division by zero");
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0, "SafeMath: modulo by zero");
        return a % b;
    }
}

contract AuctionHouse {
    address public owner;
    uint256 public auctionCreationReward = 0.001 ether;
    uint256 public constant MIN_AUCTION_DURATION = 1 hours;
    uint256 public constant MAX_AUCTION_DURATION = 7 days;
    uint256 public globalAuctionDuration = 3 days;
    uint256 public globalEndingSiringPrice = 0.001 ether;
    mapping(uint256 => bool) public kittyIsWhitelisted;
    uint256 public numberOfWhitelistedKitties = 0;
    mapping(uint256 => uint256) public startingSiringPriceForKitty;
    uint256[numberOfWhitelistedKitties] private dummyArrayToFixStorageIssue;
    ERC721Interface public kittyCoreAddress;
    KittySiresInterface public kittySiresAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    function () external payable {}
    function ownerWithdrawKitty(address _receiver, uint256 _kittenId) public onlyOwner {
        kittyCoreAddress.transferFrom(address(this), _receiver, _kittenId);
    }
    function ownerChangeGlobalAuctionDuration(uint256 _newDuration) public onlyOwner {
        globalAuctionDuration = _newDuration;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function ownerWithdrawAllEarnings() public onlyOwner {
        if (address(this).balance > sub(mul(numberOfWhitelistedKitties, auctionCreationReward), address(this).balance)) {
            msg.sender.transfer(sub(mul(numberOfWhitelistedKitties, auctionCreationReward), address(this).balance));
        }
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }

        c = a * b;
        assert(c / a == b);
        return c;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function ownerChangeAuctionCreationReward(uint256 _newReward) public onlyOwner {
        auctionCreationReward = _newReward;
    }
    function isOwner() public view returns (bool) {
      return msg.sender == owner;
    }
    function ownerChangeGlobalEndingSiringPrice(uint256 _endingPriceInWei) public onlyOwner {
        globalEndingSiringPrice = _endingPriceInWei;
    }
    function ownerChangeStartingSiringPrice(
        uint256 _kittenId,
        uint256 _startingPriceInWei
    ) public onlyOwner {
        startingSiringPriceForKitty[_kittenId] = _startingPriceInWei;
    }
    function createAuction(uint256 _kittenId) public payable {
        require(kittyIsWhitelisted[_kittenId] == true, "kitty is not whitelisted");

        kittySiresAddress.createSaleAuction.value(msg.value)(
            _kittenId,
            startingSiringPriceForKitty[_kittenId],
            globalEndingSiringPrice,
            globalAuctionDuration
        );

        if (address(this).balance >= auctionCreationReward) {
            msg.sender.transfer(auctionCreationReward);
        }
    }
    function emergencyWithdraw() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function ownerWhitelistKitty(
        uint256 _kittenId,
        bool _isWhitelisted
    )
        external
        onlyOwner
    {
        require(kittyIsWhitelisted[_kittenId] != _isWhitelisted, "Cannot set the same value twice");
        kittyIsWhitelisted[_kittenId] = _isWhitelisted;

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
        require(newOwner != address(0), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function ownerCancelSiringAuction(uint256 _kittenId) public onlyOwner {
        kittySiresAddress.cancelAuction(_kittenId);
    }
}

