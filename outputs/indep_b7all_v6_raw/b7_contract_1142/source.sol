pragma solidity ^0.4.18;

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

contract ERC721 {
    event Transfer(address indexed _from, address indexed _to, uint256 _tokenId);
    event Approval(address indexed _owner, address indexed _approved, uint256 _tokenId);

    function totalSupply() public view returns (uint256);
    function balanceOf(address _owner) public view returns (uint256);
    function ownerOf(uint256 _tokenId) external view returns (address);
    function approve(address _to, uint256 _tokenId) external;
    function transfer(address _to, uint256 _tokenId) external;
    function transferFrom(address _from, address _to, uint256 _tokenId) external;
}

contract LandMarket {
    using SafeMath for uint256;
    address public owner;
    address public beneficiary;
    mapping(address => uint256) public balances;
    mapping(uint256 => address) public ownerOf;
    mapping(uint256 => mapping(address => uint256)) public approved;
    mapping(uint256 => ZoneReverse) public zone_reverse;
    mapping(uint16 => Region) public regions;
    mapping(uint16 => Bid) public region_bids;
    bool public isActive = true;
    uint256 public basePrice = 1 finney;
    uint256 public minMargin = 10000;
    uint32 public divider = 10000;
    uint8 public defaultRegionTax = 10;
    ERC721 public mapMaster;
    uint256 public totalSupply = 0;
    struct ZoneReverse {
      int32 x;
      int32 y;
    }
    struct Region {
      string name;
      uint256 price;
      uint8 tax;
      bool on_sale;
      bool allow_sell_lands;
    }
    struct Bid {
      address bidder;
      uint256 amount;
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event RegionSold(string name, uint16 id);
    event AllowSellLands(uint16 region_id);
    event RegionNameSet(uint16 indexed id, string name);
    event RegionAdded(uint16 indexed id);

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function withdrawalAll() external onlyOwner {
      beneficiary.transfer(this.balance);
    }
    function setSaleEnd() external onlyOwner {
      isActive = false;
      emit SaleActive(false);
    }
    function approve(address _to, uint256 _tokenId) external payable {
      require(_tokenId < mapMaster.totalSupply());
      require(ownerOf[_tokenId] != msg.sender);
      if (msg.value > 0) {
        msg.sender.transfer(msg.value);
      }
    }
    function implementsERC721() public pure returns (bool) {
      return true;
    }
    function setBeneficiary(address _beneficiary) public onlyOwner {
      beneficiary = _beneficiary;
    }
    function transferFrom(address _from, address _to, uint256 _tokenId) external payable {
      require(_to != address(0));
      require(ownerOf[_tokenId] == msg.sender || approved[_tokenId][msg.sender] > 0);
      if (msg.value > 0) {
        msg.sender.transfer(msg.value);
      }
      clearApproved(_from, _tokenId);
      ownerOf[_tokenId] = _to;
      Transfer(_from, _to, _tokenId);
    }
    function clearApproved(address _owner, uint256 _tokenId) internal {
      if (approved[_tokenId][_owner] > 0) {
        delete approved[_tokenId][_owner];
      }
    }
    function setMinMargin(uint256 margin) public onlyOwner {
      minMargin = margin;
    }
    function completeRegionAuction(uint16 _region_id) public {
      require(msg.sender == mapMaster);
      if(region_bids[_region_id].bidder == address(0)) return;
      if(region_bids[_region_id].amount > now || region_bids[_region_id].amount == 0) return;
      finalizeRegion(_region_id);
    }
    function finalizeRegion(uint16 _region_id) internal {
      Region storage r = regions[_region_id];
      r.on_sale = false;
      emit RegionSold(r.name, _region_id);
    }
    function getRegionPrice(uint16 id) public constant returns (uint256) {
      if (regions[id].on_sale == false) {
        return regions[id].price;
      } else {
        if (region_bids[id].amount == 0) {
          return regions[id].price + 0.001 ether;
        } else {
          return region_bids[id].amount;
        }
      }
    }
    function getPayouts(int32 x, int32 y) public view returns (string[1000] payout_names, uint256[1000] payout_values, uint8[1000] payout_taxes, address[1000] payout_addresses) {
      uint256 i = 0;
      uint256 j = 0;
      while(i < 3 && j < 3) {
        if(x != i || y != j) {
          ZoneReverse memory zr = zone_reverse[(i*3)+j];
          if(zr.x == x && zr.y == y) {
            continue;
          }
          Bid memory bid = region_bids[(i*3)+j];
          if(bid.amount > 0) {
            uint8 tax = bid.amount/divider;
            require(tax < 50);
            payout_names[j] = regions[(i*3)+j].name;
            payout_values[j] = bid.amount;
            payout_taxes[j] = tax;
            payout_addresses[j] = bid.bidder;
            j++;
          }
        }
        i++;
        if(i == 3) {
          i = 0;
          j++;
        }
      }
    }
    function buyLand(int32 x, int32 y) payable public {
      require(SaleActive());
      require(mapMaster.ownerOf(zone(x,y)) != msg.sender);
      require(msg.value >= getLandPrice(x,y));

      uint256 land_price = getLandPrice(x,y);
      uint256 payout = land_price.mul(divider.sub(regions[zone(x,y)].tax)).div(divider);
      uint256 tax = land_price.sub(payout);

      if (regions[zone(x,y)].allow_sell_lands) {
        mapMaster.transferFrom(ownerOf[zone(x,y)], msg.sender, zone(x,y));
      } else {
        mapMaster.transferFrom(ownerOf[zone(x,y)], this, zone(x,y));
        mapMaster.transferFrom(this, msg.sender, zone(x,y));
      }

      balances[msg.sender] = balances[msg.sender].add(payout);
      balances[beneficiary] = balances[beneficiary].add(tax);

      ownerOf[zone(x,y)] = msg.sender;
    }
    function tokens(uint256 index) public view returns (uint8, uint16, uint32, uint32, address) {
      return (
        uint8(zone_reverse[index].x),
        uint16(zone_reverse[index].y),
        uint32(mapMaster.tokenX(index)),
        uint32(mapMaster.tokenY(index)),
        mapMaster.ownerOf(index)
      );
    }
    function makeBid(uint16 _region_id) payable public {
      require(isActive && regionExists(_region_id));
      Region storage r = regions[_region_id];
      require(r.on_sale);
      require(msg.value > r.price.mul(100).div(divider));

      Bid storage bid = region_bids[_region_id];

      if (bid.amount < msg.value) {
        if (bid.bidder != address(0)) {
          bid.bidder.transfer(bid.amount);
        }
        bid.amount = msg.value;
        bid.bidder = msg.sender;
      } else {
        revert();
      }
    }
    function setAllowSellLands(uint16 region_id) public {
      require(mapMaster == msg.sender);
      regions[region_id].allow_sell_lands = true;
      emit AllowSellLands(region_id);
    }
    function setRegionName(uint16 id, string name) public onlyOwner {
      emit RegionNameSet(id, name);
    }
    function activateZone(int32[] xs, int32[] ys, uint8[] txs, uint8[] tys) public onlyOwner {
      for (uint i=0; i<xs.length; i++) {
        activate(xs[i], ys[i], txs[i], tys[i]);
      }
    }
    function activate(int32 x, int32 y, uint8 tx, uint8 ty) private {
      uint index = totalSupply;
      totalSupply += 1;
      zone_reverse[index].x = x;
      zone_reverse[index].y = y;
      regions[tx][ty] = Region("", 0, 0, false, false);
      ownerOf[index] = msg.sender;
      approved[index][msg.sender] = index;
      emit Transfer(0x0, msg.sender, index);
    }
    function balanceOf(address _owner) public view returns (uint256) {
      return balances[_owner];
    }
    function addRegion(uint16 id, uint256 price, string name) public onlyOwner {
      require(isActive);
      if (regions[id].on_sale) return;
      regions[id] = Region(name, price, defaultRegionTax, false, false);
      regions[id].tax = defaultRegionTax;
      region_bids[id] = Bid(0x0, 0);
      emit RegionAdded(id);
    }
    function withdrawal(uint256 value) external onlyOwner {
      require(value <= this.balance);
      beneficiary.transfer(value);
    }
    function zone(int32 x, int32 y) public view returns (uint256) {
      return approved[zone_reverse[x][y]][msg.sender];
    }
    function setRegionOnSale(uint16 id) external {
      require(msg.sender == mapMaster);
      regions[id].on_sale = true;
      emit RegionOnSale(id);
    }
    function regions(uint16 id) public view returns (
      string name,
      uint256 price,
      uint8 tax,
      bool on_sale,
      bool allow_sell_lands
    ) {
      Region storage r = regions[id];
      name = r.name;
      price = r.price;
      tax = r.tax;
      on_sale = r.on_sale;
      allow_sell_lands = r.allow_sell_lands;
    }
    function transfer(address _to, uint256 _tokenId) external payable {
      require(_to != address(0));
      require(ownerOf[_tokenId] == msg.sender);
      if (msg.value > 0) {
        msg.sender.transfer(msg.value);
      }
      _transfer(msg.sender, _to, _tokenId);
    }
    function _transfer(address _from, address _to, uint256 _tokenId) internal {
        ownerOf[_tokenId] = _to;
        balances[_from]--;
        balances[_to]++;
        Transfer(_from, _to, _tokenId);
    }
    function setMapMaster(ERC721 _mapMaster) public onlyOwner {
      mapMaster = _mapMaster;
    }
    function takeRegion(uint16 _region_id) external {
      require(regions[_region_id].on_sale);
      require(region_bids[_region_id].bidder == msg.sender);
      require(region_bids[_region_id].amount >= regions[_region_id].price);
      _transfer(region_bids[_region_id].bidder, _region_id);
    }
    function _transfer(address _from, uint16 _region_id) internal {
      ownerOf[totalSupply] = _from;
      regions[_region_id].allow_sell_lands = false;
      emit Transfer(_from, this, totalSupply++);
    }
    function setRegionOwner(uint16 region_id, address new_owner, uint256 value) public onlyOwner {
      require(regions[region_id].on_sale && !regions[region_id].allow_sell_lands);
      regions[region_id].owner = new_owner;
      region_bids[region_id].bidder = new_owner;
      region_bids[region_id].amount = value;
      emit Transfer(0x0, new_owner, region_id);
    }
    function regionExists(uint16 id) public view returns(bool) {
      return regions[id].on_sale;
    }
    function setBasePrice(uint256 _basePrice) public onlyOwner {
      basePrice = _basePrice;
    }
    function setRegionTax(uint16 region_id, uint8 tax) public payable {
      if (msg.sender != regions[region_id].on_sale_by && msg.value > 0) {
        msg.sender.transfer(msg.value);
      } else {
        if (!isActive) revert();
        if (!(tax <= 100 && tax >= 0)) revert();

        regions[region_id].tax = tax;
        emit RegionTaxChanged(region_id, tax);
      }
    }
    function RegionTaxChanged(uint16 indexed region_id, uint8 tax) public;
    function setRegionPrice(uint16 _region_id, uint256 _price) public onlyOwner {
      if (regions[_region_id].on_sale && regions[_region_id].allow_sell_lands) {
        regions[_region_id].price = _price;
        emit RegionPriceChanged(_region_id, _price);
      }
    }
    function RegionPriceChanged(uint16 indexed _region_id, uint256 _new_price) public;
    function SaleActive() public view returns(bool) {
      return isActive;
    }
}


// dropped 1 malformed fragment(s) from the model output
