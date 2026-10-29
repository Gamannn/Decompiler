pragma solidity ^0.4.18;

contract ERC721 {

    function totalSupply() public view returns (uint256 total);
    function balanceOf(address _owner) public view returns (uint256 balance);
    function ownerOf(uint256 _tokenId) external view returns (address owner);
    function approve(address _to, uint256 _tokenId) external;
    function transfer(address _to, uint256 _tokenId) external;
    function transferFrom(address _from, address _to, uint256 _tokenId) external;

    event Transfer(address from, address to, uint256 tokenId);
    event Approval(address owner, address approved, uint256 tokenId);

    function supportsInterface(bytes4 _interfaceID) external view returns (bool);
}

contract LandRegistry {
    address public owner;
    bool public SaleActive = false;
    uint256 public basePrice = 1 finney;
    address public beneficiary;
    mapping(address => uint256) public balances;
    mapping(uint256 => address) public ownerOf;
    mapping(uint256 => mapping(address => uint256)) public approved;
    mapping(uint256 => Token) private tokens;
    mapping(uint256 => Region) private regions;
    mapping(uint256 => Zone) private zone_reverse;
    mapping(int32 => mapping(int32 => uint256)) public zone;
    bool public implementsERC721 = true;
    uint256[] public ownerTokens;
    uint256 public minMargin = 1 ether / 10;
    uint32 public divider = 10000;
    uint8 public defaultRegionTax = 10;
    ERC721 public mapMaster;
    event RegionAdded(uint16 indexed id, string name);

    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function withdrawalAll() public {
        require(msg.sender == owner);
        beneficiary.transfer(this.balance);
    }
    function setSaleEnd() external {
        require(msg.sender == owner);
        SaleActive = false;
        emit SaleEnded();
    }
    function SaleEnded() private;
    function zone_reverse(uint256 _id) external view returns (int32, int32) {
        return (tokens[_id].x, tokens[_id].y);
    }
    function approve(address _to, uint256 _tokenId) external {
        require(_tokenId < ownerTokens.length);
        if(tokens[_tokenId].lastOwner != msg.sender) {
            if(msg.value > 0) {
                msg.sender.transfer(msg.value);
            }
            return;
        }

        require(_to != address(0));
        tokens[_tokenId].approved = _to;
        Approval(msg.sender, _to, _tokenId);
    }
    function totalSupply() public view returns (uint256 supply) {
        return ownerTokens.length;
    }
    function setBeneficiary(address _beneficiary) external {
        require(msg.sender == owner);
        beneficiary = _beneficiary;
    }
    function isActive() constant public returns(bool active){
        return SaleActive;
    }
    function transferFrom(address _from, address _to, uint256 _tokenId) external {
        require(_from == tokens[_tokenId].lastBuyer);
        if(msg.value > 0){
            msg.sender.transfer(msg.value);
        }
        super.transferFrom(_from,_to,_tokenId);
    }
    function balances(address who) public constant returns (uint256) { return balances[who]; }
    function setMinMargin(uint256 newMinMargin) public {
         require(msg.sender == owner);
         minMargin = newMinMargin;
    }
    function completeRegionAuction(uint16 _regionId) external {
        require(msg.sender == mapMaster);
        if (regions[_regionId].reserved == 0) return;
        if (regions[_regionId].lastBidTime <= now && regions[_regionId].lastBidder == 0) return;
        takeRegion(_regionId);
    }
    function getRegionPrice(uint16 id) public view returns (uint256 price) {
        if (regions[id].reserved == 0) return regions[id].price + 0.05 ether;
        else if (zone_reverse[regions[id].reserved].lastTakePrice == 0) return regions[id].price + 0.05 ether;
        else return regions[id].price;
    }
    function getPayouts(int32 x, int32 y) public view returns (uint32[49] payouts, uint32[49] payoutOwners, uint8 numPayouts) {
        numPayouts = 0;
        uint32[49] memory p;
        uint32[49] memory o;
        for (int32 i = -3; i <= 3; i++) {
            for (int32 j = -3; j <= 3; j++) {
                if (i == 0 && j == 0) continue;
                if (zone[x + i][y + j] >= ownerTokens.length) throw;
                Zone storage z = zone_reverse[zone[x + i][y + j]];
                if (z.lastTakePrice > 0) {
                    p[numPayouts] = z.lastTakePrice / divider;
                    o[numPayouts] = z.owner;
                    numPayouts++;
                }
            }
        }
        return (p, o, numPayouts);
    }
    function setAllowSellLands(uint16 _regionId) external {
        require(msg.sender == mapMaster);
        regions[_regionId].allowSellLands = true;
        AllowSellLands(_regionId);
    }
    function ownerOf(uint256 _tokenId) external view returns (address owner) {
        return ownerTokens[_tokenId];
    }
    function setRegionName(uint16 _id, string name) external {
        require(msg.sender == owner);
        regions[_id].name = name;
        EventLog.SetRegionName(_id, name);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function addRegion(uint16 id, uint256 price, string name) external {
        require(msg.sender == owner);
        require(SaleActive);
        if(regions[id].exists) return;
        regions[id] = Region(price, defaultRegionTax, false);
        Region storage r = regions[id];
        r.name = name;
        r.exists = true;
        emit RegionAdded(id, name);
    }
    function approved(uint256 _tokenId) public view returns (address) { return approved[_tokenId]; }
    function withdrawal(uint amount) public {
        require(msg.sender == owner);
        require(amount <= this.balance);
        beneficiary.transfer(amount);
    }
    function zone(int32 x, int32 y) public view returns (uint256) { return zone[x][y]; }
    function setRegionOnSale(uint16 _id) external {
        require(msg.sender == mapMaster);
        regions[_id].onSale = true;
        emit SetRegionOnSale(_id);
    }
    function regions(uint16 id) public view returns (
        address owner,
        uint8 onSale,
        uint8 allowSellLands,
        uint8 allowTakeLands,
        string name
    ) {
        return (
            regions[id].owner,
            regions[id].onSale,
            regions[id].allowSellLands,
            regions[id].allowTakeLands,
            regions[id].name
        );
    }
    function region_bids(uint16 id) public view returns (address bidder, uint256 amount, uint256 time) {
        return (regions[id].lastBidder, regions[id].lastBidAmount, regions[id].lastBidTime);
    }
    function transfer(address _to, uint256 _tokenId) external payable {
        require(_tokenId < ownerTokens.length);
        if(ownerTokens[_tokenId] != msg.sender){
            if(msg.value > 0){
                msg.sender.transfer(msg.value);
            }
            return;
        }

        require(_to != address(0));
        require(ownerOf[_tokenId] == _to);
        ownerTokens[_tokenId] = _to;
        balances[msg.sender]--;
        balances[_to]++;
        Transfer(msg.sender, _to, _tokenId);
    }
    function getLandPrice(int32 x, int32 y) constant public returns (uint256 price) {
        if (zone[x][y] == 0 || !regionExists(regions[zone[x][y]].parent)) return 0;
        uint256 landPrice = getPrice(x, y);
        uint256 regionPrice = getRegionPrice(regions[zone[x][y]].parent);
        uint256 priceDifference = regionPrice - landPrice;
        uint256 margin = priceDifference * regions[zone[x][y]].tax / divider + priceDifference;
        return landPrice + margin;
    }
    function getPrice(int32 x, int32 y) internal constant returns (uint256 price) {
        if (tokens[zone[x][y]].size > 0) return tokens[zone[x][y]].price;
        else return 0;
    }
    function setMapMaster(address newMapMaster) external {
         require(msg.sender == owner);
         mapMaster = ERC721(newMapMaster);
    }
    function takeRegion(uint16 _id) external {
        require(regions[_id].reserved == 0);
        require(regions[_id].lastTakeBidder == msg.sender);
        require(regions[_id].lastTakeLastTakeTime < now);
        transfer(_id, regions[_id].lastTakeBidder);
    }
    function setRegionOwner(uint16 _id, address _newOwner, uint256 _price) public {
        require(msg.sender == owner);
        require(regions[_id].reserved == 0 && regions[_id].tax == 0);
        regions[_id].reserved = uint32(_newOwner);
        regions[_id].lastReservedTime = uint32(now + 2 days);
        zone_reverse[regions[_id].x][regions[_id].y] = _id;
        regions[_id].lastTakePrice = uint32(_price);
        emit RegionOwnerSet(_id, _newOwner);
    }
    function RegionOwnerSet(uint16 id, address newOwner) public pure returns (string) {}
    function regionExists(uint16 id) public constant returns(bool) { return regions[id].exists; }
    function setBasePrice(uint256 newBasePrice) public {
         require(msg.sender == owner);
         basePrice = newBasePrice;
    }
    function setRegionTax(uint16 _regionId, uint8 _tax) payable public {
        if (regions[_regionId].owner != msg.sender) {
            if (msg.value > 0) {
                msg.sender.transfer(msg.value);
            }
            return;
        }

        require(SaleActive);
        require(_tax <= 100 && _tax >= 0);

        regions[_regionId].tax = _tax;
        emit RegionTaxChanged(_regionId, regions[_regionId].tax);
    }
    function setRegionPrice(uint16 _id, uint256 _price) public {
        require(msg.sender == owner);
        if ((regions[_id].reserved == 0) && (regions[_id].tax == 0)) {
            regions[_id].price = uint32(_price);
            RegionSetPrice(_id, _price);
        }
    }
    function RegionSetPrice(uint16 id, uint256 price) internal;
}


// dropped 4 malformed fragment(s) from the model output
