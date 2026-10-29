pragma solidity ^0.5.16;

contract KittyInterface {
    function siringAllowedForAddress(address _owner) external view returns(bool);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract SiringAuctionHouse {
    address public owner;
    uint256 public auctionCreationReward;
    mapping (uint256 => bool) public kittyIsWhitelisted;
    uint256 public numberOfWhitelistedKitties;
    mapping (uint256 => uint256) public startingSiringPriceForKitty;
    uint256 public globalEndingSiringPrice;
    uint256 public globalAuctionDuration;
    KittyInterface public kittyCoreAddress;
    address public kittySiresAddress;
    event AuctionCreated(
        uint256 indexed _kittyId,
        uint256 indexed _startingPrice,
        uint256 indexed _endingPrice,
        uint256 indexed _duration,
        address indexed _seller
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function ownerWithdrawKitty(address payable _to, uint256 _kittyId) public onlyOwner {
        kittyCoreAddress.transferKitty(_to, _kittyId);
    }
    function ownerChangeGlobalAuctionDuration(uint256 _newDuration) public onlyOwner {
        globalAuctionDuration = _newDuration;
    }
    function renounceOwnership() public {
        require(isOwner());
        emit OwnershipTransferred(owner, address(0));
        owner = address(0);
    }
    function ownerWithdrawAllEarnings() public {
        require(isOwner());
        uint256 earnings = address(this).balance;
        uint256 reward = calculateReward(numberOfWhitelistedKitties, auctionCreationReward);
        if (earnings > reward) {
            msg.sender.transfer(SafeMath.sub(earnings, reward));
        }
    }
    function calculateReward(uint256 _numberOfWhitelistedKitties, uint256 _reward) internal pure returns (uint256) {
        if (_reward == 0) {
            return 0;
        } else {
            return SafeMath.mul(_numberOfWhitelistedKitties, _reward);
        }
    }
    function ownerChangeAuctionCreationReward(uint256 _newReward) public onlyOwner {
        auctionCreationReward = _newReward;
    }
    function isOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function ownerChangeGlobalEndingSiringPrice(uint256 _newEndingPrice) public onlyOwner {
        globalEndingSiringPrice = _newEndingPrice;
    }
    function ownerChangeStartingSiringPrice(uint256 _kittyId, uint256 _newStartPrice) public onlyOwner {
        startingSiringPriceForKitty[_kittyId] = _newStartPrice;
    }
    function createAuction(uint256 _kittyId) public {

        require(kittyIsWhitelisted[_kittyId] == true, "kitty is not whitelisted");
        if (msg.value >= auctionCreationReward) {
            msg.sender.transfer(auctionCreationReward);
        }
    }
    function emergencyWithdraw() public {
        require(isOwner());
        msg.sender.transfer(address(this).balance);
    }
    function ownerWhitelistKitty(uint256 _kittyId, bool _isWhitelisted) public onlyOwner {
        if (_isWhitelisted != kittyIsWhitelisted[_kittyId]) {

            kittyIsWhitelisted[_kittyId] = _isWhitelisted;

            if (_isWhitelisted) {
                numberOfWhitelistedKitties = safeAdd(numberOfWhitelistedKitties, 1);
            } else {
                numberOfWhitelistedKitties = safeSub(numberOfWhitelistedKitties, 1);
            }
        }
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function ownerCancelSiringAuction(uint256 _kittyId) public onlyOwner {
        KittyInterface(kittyCoreAddress).siringAllowedForAddress(_kittyId);
    }
}

