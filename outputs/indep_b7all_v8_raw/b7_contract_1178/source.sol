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

contract SiringAuction {

  function() external payable { }

  function createSiringAuction(
    uint256 _pandaId,
    uint256 _startPrice,
    uint256 _endPrice,
    uint256 _duration
  )
    external
    returns (uint256)
  ;

  function cancelSiringAuction(uint256 _pandaId) external;
}

contract ERC20 {

  function totalSupply() public view returns (uint256);

  function balanceOf(address _who) public view returns (uint256);

  function allowance(address _owner, address _spender)
    public view returns (uint256);

  function transfer(address _to, uint256 _value) public returns (bool);

  function approve(address _spender, uint256 _value)
    public returns (bool);

  function transferFrom(address _from, address _to, uint256 _value)
    public returns (bool);

  event Transfer(
    address indexed from,
    address indexed to,
    uint256 value
  );

  event Approval(
    address indexed owner,
    address indexed spender,
    uint256 value
  );
}

library Math {

  function max64(uint64 _a, uint64 _b) internal pure returns (uint64) {
    return _a >= _b ? _a : _b;
  }

  function min64(uint64 _a, uint64 _b) internal pure returns (uint64) {
    return _a < _b ? _a : _b;
  }

  function max256(uint256 _a, uint256 _b) internal pure returns (uint256) {
    return _a >= _b ? _a : _b;
  }

  function min256(uint256 _a, uint256 _b) internal pure returns (uint256) {
    return _a < _b ? _a : _b;
  }
}

interface IERC20 {
  function transfer(address _to, uint256 _value) external returns (bool success);
  function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);
  function balanceOf(address _owner) external view returns (uint256 balance);
}

contract PandaEartHub {
    string public constant NAME = "PandaEther";
    string public constant SYMBOL = "PE";
    uint256 public constant GEN0_TOTAL_COUNT = 10000;
    uint256 public constant GEN0_CREATION_LIMIT = 2750;
    uint256 public constant GEN0_STARTING_PRICE = 1 finney;
    uint256 public constant GEN0_AUCTION_DURATION = 1 days;
    uint256 public constant GENSIS_TOTAL_COUNT = 100;
    uint256 public constant OPEN_PACKAGE_PRICE = 1 ether / 10;
    bool public paused = false;
    address public ceoAddress;
    address public cfoAddress;
    address public cooAddress;
    address private newCeoCandidate;
    address private newCfoCandidate;
    address private newCooCandidate;
    uint256 public gen0CreatedCount;
    uint32[9] private GEN0_COOLDOWNS = [
        1 hours,
        1 hours,
        1 hours,
        1 hours,
        1 hours,
        1 hours,
        1 hours,
        1 hours,
        1 hours
    ];
    uint256 public secondsPerBlock;
    Panda[] pandas;
    mapping (uint256 => address) public pandaIndexToOwner;
    mapping (address => uint256) ownershipTokenCount;
    mapping (uint256 => address) public pandaIndexToApproved;
    mapping (address => address) public sireAllowedToAddress;
    SaleAuction public saleAuction;
    SiringAuction public siringAuction;
    address public geneScience;
    mapping (uint256 => uint256) public wizzPandaQuota;
    mapping (uint256 => uint256) public wizzPandaCount;
    uint256 public pregnantPandas;
    uint256 public autoBirthFee;
    mapping (address => uint256) pendingWithdrawals;
    address public newContractAddress;
    event Birth(
        uint256 indexed _puppyId,
        uint256 indexed _momId,
        uint256 indexed _dadId,
        address _owner
    );
    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );
    event Approval(
      address indexed owner,
      address indexed approved,
      uint256 indexed tokenId
    );
    event Pause();
    event Unpause();
    modifier onlyCEO() {
      require(msg.sender == ceoAddress);
      _;
    }
    modifier onlyCFO() {
      require(msg.sender == cfoAddress);
      _;
    }
    modifier onlyCOO() {
      require(msg.sender == cooAddress);
      _;
    }
    modifier onlyCLevel() {
      require(
        msg.sender == ceoAddress ||
        msg.sender == cfoAddress ||
        msg.sender == cooAddress
      );
      _;
    }
    modifier onlyCEOorCFO() {
      require(msg.sender == ceoAddress || msg.sender == cfoAddress);
      _;
    }
    modifier onlyNonZero(uint256 _value) {
      require(_value != 0);
      _;
    }
    modifier onlyNotPaused() {
      require(!paused);
      _;
    }
    modifier onlyBreedingAllowed(uint256 _pandaId) {
      require(isReadyToBreed(_pandaId));
      _;
    }
    modifier onlyCooldownExpired(uint256 _pandaId) {
      require(isReadyToBreed(_pandaId));
      _;
    }
    modifier onlyOwnerOf(uint256 _pandaId) {
      address owner = ownerOf(_pandaId);
      require(owner == msg.sender);
      _;
    }
    modifier onlyAllowedToPregnate(uint256 _pandaId) {
      require(sireAllowedToAddress[_pandaId] == msg.sender);
      _;
    }
    modifier onlyValidWizzPanda(uint256 _wizzPandaId) {
      require(wizzPandaQuota[_wizzPandaId] > 0 && wizzPandaCount[_wizzPandaId] < wizzPandaQuota[_wizzPandaId]);
      _;
    }
    modifier onlyValidWizzPandaCount(uint256 _wizzPandaId, uint256 _count) {
      require(wizzPandaQuota[_wizzPandaId] >= _count + wizzPandaCount[_wizzPandaId]);
      _;
    }
    modifier onlyValidWizzPandaQuota(uint256 _wizzPandaId, uint256 _quota) {
      require(wizzPandaQuota[_wizzPandaId] <= _quota);
      _;
    }
    modifier onlyValidWizzPandaCountAndQuota(uint256 _wizzPandaId, uint256 _count, uint256 _quota) {
      require(wizzPandaQuota[_wizzPandaId] >= _count + wizzPandaCount[_wizzPandaId] && wizzPandaQuota[_wizzPandaId] <= _quota);
      _;
    }
    modifier onlyValidWizzPandaCountAndQuotaAndPrice(uint256 _wizzPandaId, uint256 _count, uint256 _quota, uint256 _price) {
      require(wizzPandaQuota[_wizzPandaId] >= _count + wizzPandaCount[_wizzPandaId] && wizzPandaQuota[_wizzPandaId] <= _quota && _price % 1 wei == 0);
      _;
    }
    modifier onlyValidWizzPandaCountAndQuotaAndPriceAndDuration(uint256 _wizzPandaId, uint256 _count, uint256 _quota, uint256 _price, uint256 _duration) {
      require(wizzPandaQuota[_wizzPandaId] >= _count + wizzPandaCount[_wizzPandaId] && wizzPandaQuota[_wizzPandaId] <= _quota && _price % 1 wei == 0 && _duration % 1 seconds == 0);
      _;
    }

    function () external payable {

    }
    function supportsInterface(bytes4 _interfaceID) external view returns (bool) {
      return (
        _interfaceID == InterfaceIds.supportsInterface.selector ||
        _interfaceID == InterfaceIds.tokenableMetadataUint256.selector ||
        _interfaceID == InterfaceIds.tokenableOwnership.selector ||
        _interfaceID == InterfaceIds.tokenableEnumerable.selector ||
        _interfaceID == InterfaceIds.tokenablePausable.selector ||
        _interfaceID == InterfaceIds.tokenableBasic.selector ||
        _interfaceID == this.name.selector
      );
    }
    function name() external pure returns (string) {
      return NAME;
    }
    function approve(address _to, uint256 _tokenId) external onlyNotPaused {
      require(_owns(msg.sender, _tokenId));
      _approve(_to, _tokenId);

      Approval(msg.sender, _to, _tokenId);
    }
    function _owns(address claimant, uint256 _tokenId) private view returns (bool) {
      return pandaIndexToOwner[_tokenId] == claimant;
    }
    function _approve(address _to, uint256 _tokenId) private {
      pandaIndexToApproved[_tokenId] = _to;
    }
    function getPanda(uint256 _id) external view returns (
        uint256 genes,
        uint256 wizzPandaId,
        uint256 birthTime,
        uint256 cooldownEndTime,
        uint256 momId,
        uint256 dadId,
        uint256 generation,
        uint256 matronId,
        uint256 sireId,
        bool isGrownup
    ) {
        Panda storage _panda = pandas[_id];
        genes = _panda.genes;
        wizzPandaId = _panda.wizzPandaId;
        birthTime = _panda.birthTime;
        cooldownEndTime = _panda.cooldownEndTime;
        momId = _panda.momId;
        dadId = _panda.dadId;
        generation = _panda.generation;
        matronId = _panda.matronId;
        sireId = _panda.sireId;
        isGrownup = (_panda.cooldownEndTime <= block.number);
    }
    function setSiringAuctionAddress(address _newSiringAuctionAddress) external onlyCEO {
      require(SiringAuction(_newSiringAuctionAddress).isSiringAuction());
      siringAuction = SiringAuction(_newSiringAuctionAddress);
    }
    function totalSupply() external view returns (uint256);
    function isPregnant(uint256 _pandaId)
      external
      view
      onlyValidPanda(_pandaId)
      returns (bool)
    {
      return (pandas[_pandaId].sireId != 0);
    }
    function withdrawERC20Balance(ERC20 _tokenAddr, address _to) external onlyCLevel {
      require(newContractAddress != address(0));
      ERC20(_tokenAddr).withdrawERC20Balance(_to, this);
    }
    function transferFrom(address _from, address _to, uint256 _tokenId)
      external
      onlyNotPaused
      onlyNonZero(_to)
      onlyOwnerOf(_tokenId)
    {
      require(super.transferFrom(_from, _to, _tokenId));
    }
    function setCEO(address _newCEO) external onlyCEO {
      require(_newCEO != address(0));

      ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) external onlyCEO {
      require(_newCOO != address(0));

      cooAddress = _newCOO;
    }
    function createSaleAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _durationInBlocks
    )
        external
        onlyNotPaused
        onlyOwnerOf(_pandaId)
        onlyValidPanda(_pandaId)
    {
        address seller = ownerOf(_pandaId);

        clearPregnancy(_pandaId);

        saleAuction.createSaleAuction(
            _pandaId,
            _startPrice,
            _endPrice,
            _durationInBlocks,
            seller
        );
    }
    function onlyValidPanda(uint256 _pandaId) private view returns (bool) {
        return _pandaId > 0 && _pandaId < pandas.length;
    }
    function clearPregnancy(uint256 _pandaId) private {
        sireAllowedToAddress[_pandaId] = address(0);
    }
    function unpause() external onlyCEO onlyNotPaused {

      require(geneScience != address(0));
      require(saleAuction != address(0));
      require(siringAuction != address(0));

      super.unpause();
    }
    function sireAllowedToAddress(uint256 _pandaId) external view returns (address) {
      return sireAllowedToAddress[_pandaId];
    }
    function canBreedWith(uint256 _pandaId1, uint256 _pandaId2)
      external
      view
      onlyValidPanda(_pandaId1)
      onlyValidPanda(_pandaId2)
      returns (bool)
    {
      return _canBreedWith(_pandaId1, _pandaId2);
    }
    function _canBreedWith(uint256 _pandaId1, uint256 _pandaId2) internal view returns (bool) {
      return (
        _pandasAreDifferent(_pandaId1, _pandaId2) &&
        !_isPregnant(_pandaId1) &&
        !_isPregnant(_pandaId2) &&
        !isParentOfChild(_pandaId1, _pandaId2) &&
        !isParentOfChild(_pandaId2, _pandaId1)
      );
    }
    function _pandasAreDifferent(uint256 _pandaId1, uint256 _pandaId2) internal pure returns (bool) {
      return _pandaId1 != _pandaId2;
    }
    function _isPregnant(uint256 _pandaId) internal view returns (bool) {
      return isPregnant(_pandaId);
    }
    function isParentOfChild(uint256 _pandaId1, uint256 _pandaId2) public view returns (bool) {
      return _pandaId1 == parentOf(_pandaId2) || _pandaId2 == parentOf(_pandaId1);
    }
    function parentOf(uint256 _pandaId) public view returns (uint256) {
      return getPanda(_pandaId).parentPandaId;
    }
    function createSiringAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _durationInBlocks
    )
        external
        onlyNotPaused
        onlyOwnerOf(_pandaId)
        onlyCooldownExpired(_pandaId)
    {
        address seller = ownerOf(_pandaId);

        _transfer(pandaIndexToOwner[_pandaId], this, _pandaId);

        siringAuction.createSaleAuction(
            _pandaId,
            _startPrice,
            _endPrice,
            _durationInBlocks,
            msg.sender
        );
    }
    function setAutoBirthFee(uint256 _autoBirthFee) external onlyCOO {
      autoBirthFee = _autoBirthFee;
    }
    function approveSiring(address _address, uint256 _pandaId) external onlyNotPaused {
      require(_owns(msg.sender, _pandaId));

      sireAllowedToAddress[_pandaId] = _address;
    }
    function setCFO(address _newCFO) external onlyCEO {
      require(_newCFO != address(0));

      cfoAddress = _newCFO;
    }
    function createWizzPanda(uint256[2] _genes, uint256 _wizzPandaId, address _owner) external onlyCOO {
      createPanda(_genes, _wizzPandaId, _owner);
    }
    function setSecondsPerBlock(uint256 _secondsPerBlock) external onlyCLevel {
      require(_secondsPerBlock < GEN0_COOLDOWNS[0]);
      secondsPerBlock = _secondsPerBlock;
    }
    function withdrawBalance()
      external
      onlyCFO
    {
      uint256 balance = this.balance;

      if (balance > pendingWithdrawals[cfoAddress] + autoBirthFee) {
        cfoAddress.transfer(balance - pendingWithdrawals[cfoAddress] - autoBirthFee);
      }
    }
    function ownerOf(uint256 _tokenId)
      external
      view
      returns (address owner)
    {
      owner = pandaIndexToOwner[_tokenId];
      require(owner != address(0));
    }
    function setSaleAuctionAddress(address _saleAuctionAddress) external onlyCEO {
      require(SaleAuction(_saleAuctionAddress).isSaleAuction());
      saleAuction = SaleAuction(_saleAuctionAddress);
    }
    function balanceOf(address _owner) external view returns (uint256 balance);
    function setNewAddress(address _newAddress) external onlyCEO onlyNotPaused {
      newContractAddress = _newAddress;
      NewContractAddress(newContractAddress);
    }
    function wizzPandaQuota(uint256 _wizzPandaId) external view returns (uint256) {
      return wizzPandaQuota[_wizzPandaId];
    }
    function wizzPandaCount(uint256 _wizzPandaId) external view returns (uint256) {
      return wizzPandaCount[_wizzPandaId];
    }
    function pandaIndexToOwner(uint256 _tokenId) external view returns (
      address owner
    ) {
      return pandaIndexToOwner[_tokenId];
    }
    function createSaleAuctionERC20(
        uint256 _pandaId,
        address _erc20Address,
        uint256 _startPrice,
        uint256 _increment,
        uint256 _durationInBlocks
    )
        external
        onlyCLevel
        onlyOwnerOf(_pandaId)
        onlyValidPanda(_pandaId)
    {
        address seller = ownerOf(_pandaId);

        _transfer(pandaIndexToApproved[_pandaId], this, _pandaId);

        saleAuction.createSaleAuctionERC20(
            _pandaId,
            _erc20Address,
            _startPrice,
            _increment,
            _durationInBlocks,
            msg.sender
        );
    }
    function getWizzPandaQuotaOf(uint256 _wizzPandaId) external view returns (uint256) {
      return wizzPandaQuota[_wizzPandaId];
    }
    function pause() external onlyCLevel onlyNotPaused {
      paused = true;
      Pause();
    }
    function tokensOfOwner(address _owner) external view returns (uint256[]) {
      uint256 tokenCount = balanceOf(_owner);

      if (tokenCount == 0) {
        return new uint256[](0);
      } else {
        uint256[] memory result = new uint256[](tokenCount);
        uint256 totalPandas = totalSupply();
        uint256 resultIndex = 0;

        uint256 pandaId = 0;

        while(pandaId <= totalPandas) {
          if (pandaIndexToOwner[pandaId] == _owner) {
            result[resultIndex] = pandaId;
            resultIndex++;
          }

          pandaId++;
        }

        return result;
      }
    }
    function saleAuctionERC20() external view returns (SaleAuctionERC20) {
      return saleAuction;
    }
    function withdrawAuctionBalances()
      external
      onlyCLevel
    {
      saleAuction.withdraw();
      siringAuction.withdraw();
    }
    function createPanda(uint256[2] _genes, uint256 _wizzPandaId, uint256 _price) external payable onlyCOO onlyNotPaused {
      require(msg.value >= OPEN_PACKAGE_PRICE);

      uint256 newPandaId = createPandabyGenes(_genes, _wizzPandaId, msg.sender);

      saleAuction.createSaleAuction(newPandaId, _price, _price, now + 1 weeks);
    }
    function createPandabyGenes(uint256[2] _genes, uint256 _wizzPandaId, address _owner) private onlyValidWizzPanda(_wizzPandaId) returns (uint256) {
      uint256 newPandaId = _createPanda(_genes, _wizzPandaId, _owner);
      wizzPandaCount[_wizzPandaId]++;
      return newPandaId;
    }
    function _createPanda(uint256[2] _genes, uint256 _wizzPandaId, address _owner) private onlyValidWizzPanda(_wizzPandaId) returns (uint256) {
      uint256 newPandaId = _getNextPandaId();

      Panda storage newPanda = pandas[newPandaId];

      newPanda.wizzPandaId = _wizzPandaId;
      newPanda.genes = _genes;
      newPanda.cooldownEndTime = now + _getCooldownInBlocks(GEN0_COOLDOWNS[wizzPandaQuota[_wizzPandaId]]);

      _transfer(0, _owner, newPandaId);

      return newPandaId;
    }
    function _getNextPandaId() internal view returns (uint256) {
      return pandas.length;
    }
    function _getCooldownInBlocks(uint256 _cooldown) internal view returns (uint256) {
      return SafeMath.div(_cooldown, secondsPerBlock);
    }
    function _transfer(address _from, address _to, uint256 _tokenId) internal {

      ownershipTokenCount[_to]++;

      ownershipTokenCount[_from]--;

      pandaIndexToOwner[_tokenId] = _to;

      pandaIndexToApproved[_tokenId] = 0;

      Transfer(_from, _to, _tokenId);
    }
    function symbol() external view returns (string) {
      return SYMBOL;
    }
    function setSaleAuctionERC20Address(address _newSaleAuctionERC20Address) external onlyCEO {
      require(ERC20(_newSaleAuctionERC20Address).totalSupply() > 0);
      saleAuction = SaleAuction(_newSaleAuctionERC20Address);
    }
    function switchSaleAuctionERC20For(address _newAddress, uint256 _newAuctionLengthInBlocks) external onlyCFO {
      saleAuction.switchToAnotherAuction(_newAddress, _newAuctionLengthInBlocks);
    }
    function cooldowns(uint256 _pandaId) external view returns (uint256) {
      return GEN0_COOLDOWNS[_pandaId / 8] >> ((_pandaId % 8) * 4);
    }
    function transfer(address _to, uint256 _tokenId) external onlyNotPaused onlyNonZero(_tokenId) {

      require(_to != address(0));

      require(_to != address(this));

      require(_to != newContractAddress);

      require(_to != cooAddress);

      require(ownerOf(_tokenId) == msg.sender);

      clearApprovalAndTransfer(msg.sender, _to, _tokenId);
    }
    function clearApprovalAndTransfer(address _from, address _to, uint256 _tokenId) private {

      ownershipTokenCount[_to]++;
      pandaIndexToOwner[_tokenId] = _to;

      if (_from != address(0)) {
        ownershipTokenCount[_from]--;
        delete sireAllowedToAddress[_tokenId];
        delete pandaIndexToApproved[_tokenId];
      }

      Transfer(_from, _to, _tokenId);
    }
    function setTotalWizzPandaOf(uint256 _wizzPandaId, uint256 _totalCount) external onlyCLevel onlyValidWizzPanda(_wizzPandaId) {
      wizzPandaQuota[_wizzPandaId] = _totalCount;
    }
    function pandaIndexToApproved(uint256 _pandaId)
      external
      view
      returns (address)
    {
      return sireAllowedToAddress[_pandaId];
    }
    function createGen0Auction(uint256 _pandaId) external onlyCFO {
      require(_owns(msg.sender, _pandaId));

      _transfer(geneScience, _pandaId);

      saleAuction.createAuction(
        _pandaId,
        _currentPandaSalePrice(),
        GEN0_AUCTION_DURATION,
        msg.sender
      );
    }
    function _transfer(address _receiver, uint256 _pandaId) internal {
      ownershipTokenCount[pandaIndexToOwner[_pandaId]]--;
      pandaIndexToOwner[_pandaId] = _receiver;
      ownershipTokenCount[_receiver]++;
    }
    function _currentPandaSalePrice() internal view returns (uint256) {
      return _startingPrice().mul(3);
    }
    function _startingPrice() internal view returns (uint256) {
      return SafeMath.div(GEN0_STARTING_PRICE, 2);
    }
    function isReadyToBreed(uint256 _pandaId)
      external
      view
      returns (bool)
    {
      require(_pandaId > 0);

      Panda storage panda = pandas[_pandaId];

      return (now >= panda.cooldownEndTime);
    }
    function init()
      external
      onlyCEO
      onlyNotPaused
    {
      require(pandas.length == 0);

      Panda memory _pandaTemplate;
      _pandaTemplate.gene = 0;
      _pandaTemplate.cooldownEndTime = now;
      _pandaTemplate.wizzPandaId = 0;
      _pandaTemplate.pregnantUntilTime = 0;
      _pandaTemplate.siredByAddress = 0;
      _pandaTemplate.birthFee = 0;
      _pandaTemplate.isMale = true;
      _pandaTemplate.price = 0;
      _pandaTemplate.duration = 0;
      _pandaTemplate.starttime = 0;

      pandas.push(_pandaTemplate);

      createGen0Auction(0, 0, 0, 0);
    }
    function bidOnSiringAuction(uint256 _pandaId, uint256 _siringAuctionId) external payable onlyNotPaused onlyOwnerOf(_pandaId) onlyValidSiringAuction(_siringAuctionId) {
      Panda storage existingPanda = pandas[_pandaId];
      uint256 existingPandaPrice = siringAuction.getPendingBid(_siringAuctionId);

      require(msg.value >= existingPandaPrice + pregnantPandas);

      siringAuction.bidOnSiringAuction(_siringAuctionId, msg.value - existingPandaPrice);

      _transfer(pandaIndexToOwner[_pandaId], _pandaId, msg.sender);
    }
    function onlyValidSiringAuction(uint256 _siringAuctionId) private view returns (bool) {
      require(_siringAuctionId > 0 && _siringAuctionId < siringAuction.totalSupply());
    }
    function _createPanda(uint256[2] _genes, uint256[2] _wizzPandaIds, uint256 _momId, uint256 _sireId, uint256 _cooldownEndTime) internal returns (uint256) {
        uint256 babyId = _totalSupply();

        Panda memory baby = Panda({
            genes: _genes,
            momId: _momId,
            sireId: _sireId,
            cooldownEndTime: _cooldownEndTime
        });

        _addPanda(baby);
        return babyId;
    }
    function _breedWithSuccess(Panda storage _mom, uint256 _babyId) internal {
        uint256 babyMomId = _mom.momId;
        uint256 babySireId = _mom.sireId;
        uint256 babyCooldownEndTime = now.add(GEN0_COOLDOWNS[babySireId]);

        _clearCooldown(_mom);
        _clearCooldown(pandas[babySireId]);

        _startCooldown(_mom, babyCooldownEndTime);
        _startCooldown(pandas[babySireId], babyCooldownEndTime);

        _transfer(_mom.owner, _mom.momId, 0);
        _transfer(_mom.owner, _mom.sireId, 0);

        _approve(0, _mom.momId);
        _approve(0, _mom.sireId);

        _setCooldownEndTime(_mom, babyCooldownEndTime);
        _setCooldownEndTime(pandas[babySireId], babyCooldownEndTime);

        _changeBabyMom(_mom, _babyId);
        _changeBabyDad(_mom, _babyId);

        _incrementPregnantPandas();
    }
    function _totalSupply() internal view returns (uint256) {
        return pandas.length;
    }
    function _addPanda(Panda _panda) internal {
        uint256 babyId = _totalSupply();
        pandas.push(_panda);
        pandaIndexToOwner[babyId] = _panda.owner;
        ownershipTokenCount[_panda.owner]++;
        emit Birth(babyId, _panda.momId, _panda.sireId, _panda.owner);
    }
    function _clearCooldown(Panda storage _panda) internal {
        _panda.cooldownEndTime = 0;
    }
    function _startCooldown(Panda storage _panda, uint256 _endTime) internal {
        _panda.cooldownEndTime = _endTime;
    }
}


// dropped 6 malformed fragment(s) from the model output
