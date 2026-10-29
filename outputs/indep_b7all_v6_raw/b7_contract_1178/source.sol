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

library AddressUtils {

  function isContract(address addr) internal view returns (bool) {
    uint256 size;

    assembly { size := extcodesize(addr) }
    return size > 0;
  }

}

contract SaleAuction {

    function createSaleAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _duration
    )
        external
        returns (uint256)
    ;

    function transfer(
        address _receiver,
        uint256 _amount
    )
        external
    ;

    function()
        payable
        public
    {
        revert();
    }
}

contract GeneScienceInterface {

    function isGeneScience() public pure returns (bool);

    function siringCheck(uint256 _pandaId, uint256 _targetPandaId) external view returns (bool);
}

contract SaleAuctionInterfaceERC20 {
    function createSaleAuction(
        address _pandaAddress,
        address _erc20TokenAddress,
        uint256 _startingPrice,
        uint256 _endingPrice,
        uint256 _duration,
        address _seller
    )
        external
        payable
    {
    }
}

contract SaleAuctionERC20 {

    function balanceOf(address _owner) external view returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);

}

contract PandaEartHub {
    string public constant NAME = "PandaEarth";
    string public constant SYMBOL = "PE";
    address public ceoAddress;
    address public cfoAddress;
    address public cooAddress;
    bool public paused = false;
    uint256 public gen0CreatedCount;
    uint32[9] private GEN0_INITIAL_COOLDOWNS;
    uint256 public constant GEN0_STARTING_PRICE = 10 finney;
    uint256 public constant GEN0_AUCTION_DURATION = 1 days;
    uint256 public constant GEN0_CREATION_LIMIT = 10000;
    uint256 public constant GEN0_TOTAL_COUNT = 10000;
    uint256 public constant GENSIS_TOTAL_COUNT = 100;
    uint256 public constant OPEN_PACKAGE_PRICE = 1 ether;
    uint256 public secondsPerBlock = 14;
    uint256 public constant WIZZ_PANDA_QUOTA_PER_WIZZ_TYPE = 1000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_1 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_2 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_3 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_4 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_5 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_6 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_7 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_8 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_9 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_10 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_11 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_12 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_13 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_14 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_15 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_16 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_17 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_18 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_19 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_20 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_21 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_22 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_23 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_24 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_25 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_26 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_27 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_28 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_29 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_30 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_31 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_32 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_33 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_34 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_35 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_36 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_37 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_38 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_39 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_40 = 10000;
    uint256 public constant WIZZ_PANDA_COUNT_PER_WIZZ_TYPE_41 = 10000;
    event Birth(
      uint256 indexed _pandaId,
      uint256 _wizzPandaId,
      address indexed _owner
    );

    function () external payable {

    }
    function supportsInterface(bytes4 _interfaceID) external view returns (bool);
    function name() external view returns (string) {
        return NAME;
    }
    function approve(address _to, uint256 _tokenId) external whenNotPaused {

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
    function getPanda(uint256 _pandaId)
        external
        view
        returns (
            bool isGrownup,
            bool isPregnant,
            uint256 wizzPandaCount,
            uint256 wizzPandaQuota,
            uint256 wizzType,
            uint256 cooldownIndex,
            uint256 cooldownEndTime,
            uint256 siringWithId,
            uint256 birthTime,
            uint256 genes,
            bool isReadyToBreed
        )
    {
        require(_pandaId < totalSupply());
        Panda storage panda = pandas[_pandaId];
        isGrownup = !isPregnant(panda);
        isPregnant = isPregnant(panda);
        wizzPandaCount = getWizzPandaCountOf(_pandaId);
        wizzPandaQuota = getWizzPandaQuotaOf(_pandaId);
        wizzType = getWizzTypeOf(_pandaId);
        cooldownIndex = panda.cooldownIndex;
        cooldownEndTime = panda.cooldownEndTime;
        siringWithId = panda.siringWithId;
        birthTime = panda.birthTime;
        genes = panda.genes;
        isReadyToBreed = isReadyToBreed(panda);
    }
    function setSiringAuctionAddress(address _siringAuctionAddress) public {
        require(msg.sender == ceoAddress);
        SaleAuction siringAuction = SaleAuction(_siringAuctionAddress);
        require(SaleAuction(_siringAuctionAddress).supportsInterface(0x1f05d251));
        siringAuctionAddress = _siringAuctionAddress;
    }
    function totalSupply() external view returns (uint256);
    function isPregnant(uint256 _pandaId) public view returns(bool) {
      require(_pandaId > 0);
      Panda storage myCopy = pandas[_pandaId];
      return (myCopy.sireId != 0);
    }
    function withdrawERC20Balance(address _tokenContract, address _to) external {
      require(msg.sender == cooAddress || msg.sender == ceoAddress || msg.sender == cfoAddress);

      ERC20 token = ERC20(_tokenContract);
      token.transfer(_to, token.balanceOf(this));
    }
    function siringAuction() public view returns(SaleAuction) {
        return SaleAuction(siringAuctionAddress);
    }
    function transferFrom(address _from, address _to, uint256 _tokenId) external whenNotPaused {
        require(_to != address(0));
        require(_to != address(this));

        clearAndTransferOwnership(_from, msg.sender, _to, _tokenId);
    }
    function whenNotPaused() public view returns (bool) {
      return !paused;
    }
    function clearAndTransferOwnership(address _owner, address _currentOwner, address _newOwner, uint256 _tokenId) internal {
        require(ownerOf(_tokenId) == _currentOwner);

        _clearOwnership(_owner, _tokenId);
        _transfer(_currentOwner, _newOwner, _tokenId);
    }
    function _clearOwnership(address _owner, uint256 _tokenId) internal {
        ownershipTokenCount[_owner]--;
        super._clearOwnership(_owner, _tokenId);
    }
    function _transfer(address _from, address _to, uint256 _tokenId) internal {
        super._transfer(_from, _to, _tokenId);

        Transfer(_from, _to, _tokenId);
    }
    function setGeneScienceAddress(address _geneScienceAddress) public {
        require(msg.sender == ceoAddress);
        GeneScienceInterface candidateContract = GeneScienceInterface(_geneScienceAddress);
        require(candidateContract.isGeneScience());
        geneScience = candidateContract;
    }
    function setCEO(address _newCEO) external {
        require(msg.sender == ceoAddress);
        require(_newCEO != address(0));

        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) external {
        require(msg.sender == ceoAddress);
        require(_newCOO != address(0));

        cooAddress = _newCOO;
    }
    function createSaleAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _duration
    )
        external
    {
        require(paused == false);

        address seller = msg.sender;

        require(_owns(seller, _pandaId));

        require(isPandaPregnant(_pandaId) == false);

        _clearPandaPregnancy(_pandaId);

        SaleAuction.createSaleAuction(
            _pandaId,
            _startPrice,
            _endPrice,
            _duration,
            seller
        );
    }
    function _clearPandaPregnancy(uint256 _pandaId) internal {
        Panda storage myCopy = pandas[_pandaId];
        myCopy.sireId = 0;
        myCopy.cooldownEndTime = now;
    }
    function isPandaPregnant(uint256 _pandaId) internal view returns(bool) {
        Panda storage myCopy = pandas[_pandaId];
        return (myCopy.sireId != 0);
    }
    function unpause() external {
        require(msg.sender == ceoAddress);
        require(paused);
        require(ceoAddress != address(0));
        require(cfoAddress != address(0));
        require(cooAddress != address(0));
        require(newContractAddress != address(0));

        _unpause();
    }
    function _unpause() internal {
        require(msg.sender == ceoAddress);
        require(paused);

        paused = false;
    }
    function sireAllowedToAddress(uint256 _pandaId) external view returns (address) {
        return sireAllowedToAddress(_pandaId);
    }
    function canBreedWith(uint256 _pandaId1, uint256 _pandaId2)
        public
        view
        returns(bool)
    {
        require(_pandaId1 > 0);
        require(_pandaId2 > 0);

        Panda storage panda1 = pandas[_pandaId1];
        Panda storage panda2 = pandas[_pandaId2];

        return _canBreedWith(panda1, panda2);
    }
    function _canBreedWith(Panda _panda1, Panda _panda2)
        internal
        view
        returns(bool)
    {

        if (_panda1.sireId != 0 || _panda1.pregnantUntilBlock != 0) {
            return false;
        }
        if (_panda2.sireId != 0 || _panda2.pregnantUntilBlock != 0) {
            return false;
        }
        if (_panda1.gene == _panda2.gene) {
            return false;
        }
        return true;
    }
    function createSiringAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _duration
    )
        external
    {
        require(paused == false);

        address seller = ownerOf(_pandaId);
        require(msg.sender == seller);

        _removePanda(_pandaId);
        _addSiringAuction(_pandaId, _startPrice, _endPrice, _duration);
    }
    function _removePanda(uint256 _pandaId) internal {
        delete sireAllowedToAddress[_pandaId];
    }
    function _addSiringAuction(
        uint256 _pandaId,
        uint256 _startPrice,
        uint256 _endPrice,
        uint256 _duration
    )
        internal
    {
        startedAt = now;
        startPrice = _startPrice;
        endPrice = _endPrice;
        duration = _duration;
        sireAllowedToAddress[_pandaId] = msg.sender;
    }
    function setAutoBirthFee(uint256 _autoBirthFee) external payable {
        require(msg.sender == cooAddress);
        autoBirthFee = _autoBirthFee;
    }
    function approveSiring(address _to, uint256 _pandaId) external whenNotPaused {

        require(isSireAllowed(_to));

        sireAllowedToAddress[_pandaId] = _to;
    }
    function isSireAllowed(address _account) view internal returns (bool) {
        return (geneScience.allowSiring(_account));
    }
    function setCFO(address _newCFO) external {
        require(msg.sender == ceoAddress);
        require(_newCFO != address(0));

        cfoAddress = _newCFO;
    }
    function getWizzTypeOf(uint256 _pandaId) external view returns (uint256) {
      return _pandas[_pandaId].wizzPandaType;
    }
    function createWizzPanda(uint256[2] _genes, uint256 _wizzPandaId, address _owner) external payable {
      require(msg.sender == cooAddress);

      createWizzPandaInternal(_genes, _wizzPandaId, _owner);
    }
    function createWizzPandaInternal(
      uint256[2] _genes,
      uint256 _wizzPandaId,
      address _owner
    )
      internal
    {

      require(_wizzPandaId != 0 && _wizzPandaId <= WIZZ_PANDA_COUNT_PER_WIZZ_TYPE);

      require(SafeMath.add(wizzPandaCount[_wizzPandaId], 1) <= WIZZ_PANDA_QUOTA_PER_WIZZ_TYPE);

      require(_owner != address(0));

      uint256 newPandaId = _createPanda(_genes, _wizzPandaId, _owner);

      emit Birth(newPandaId, _wizzPandaId, _owner);
    }
    function _createPanda(uint256[2] _genes, uint256 _wizzPandaId, address _owner) internal returns (uint256) {

      uint256 newPandaId = ++totalSupply;

      require(newPandaId < MAX_PANDAS);

      genesByPandaId[newPandaId] = Gene(_genes[0], _genes[1]);
      wizzPandaIdByPandaId[newPandaId] = _wizzPandaId;
      wizzPandaCount[_wizzPandaId]++;
      pandaIndexToOwner[newPandaId] = _owner;
      ownerPandaIndex[_owner][newPandaId] = balanceOf(_owner);
      ownerPandaCount[_owner]++;
      pandaIndexToBreeder[newPandaId] = msg.sender;
      pandaIndexToCooldown[newPandaId] = getGenerationCooldown(_wizzPandaId);
      emit PandaCreated(newPandaId, _wizzPandaId, _owner);
      return newPandaId;
    }
    function getGenerationCooldown(uint256 _wizzPandaId) internal view returns (uint32) {
      return GEN0_INITIAL_COOLDOWNS[_wizzPandaId];
    }
    function setSecondsPerBlock(uint256 _secondsPerBlock) external {
        require(msg.sender == cooAddress || msg.sender == ceoAddress || msg.sender == cfoAddress);
        require(_secondsPerBlock < GEN0_INITIAL_COOLDOWNS[0]);
        secondsPerBlock = _secondsPerBlock;
    }
    function withdrawBalance() external {
        require(msg.sender == cfoAddress);

        uint256 balanceToSend = this.balance - SafeMath.mul(SafeMath.add(WIZZ_PANDA_QUOTA_PER_WIZZ_TYPE,WIZZ_PANDA_COUNT_PER_WIZZ_TYPE),WIZZ_PANDA_COUNT_PER_WIZZ_TYPE);

        if(balanceToSend > 0){
            cfoAddress.transfer(this.balance - balanceToSend);
        }
    }
    function ownerOf(uint256 _pandaId) external view returns (address owner);
    function newContractAddress() external view returns (address) {
        return newContractAddress_;
    }
    function setSaleAuctionAddress(address _saleAuctionAddress) public {
        require(msg.sender == ceoAddress);
        SaleAuction candidateContract = SaleAuction(_saleAuctionAddress);
        require(candidateContract.isSaleAuction());
        saleAuction = candidateContract;
    }
    function balanceOf(address _owner) external view returns (uint256);
    function setNewAddress(address _newAddress) external payable {
        require(msg.sender == ceoAddress);
        require(paused);

        newContractAddress = _newAddress;
        NewAddress(newContractAddress);
    }
    function wizzPandaQuota(uint256 _wizzType) public view returns (uint256) {
        return wizzPandaQuotaOf[_wizzType];
    }
    function wizzPandaCount(uint256 _wizzType) public view returns (uint256) {
        return wizzPandaCount_[_wizzType];
    }
    function pandaIndexToOwner(uint256 _pandaId)
    external
    view
    returns (address);
    function isPandaPurchasable(uint256 _pandaId) internal view returns(bool) {
        Panda storage myCopy = getPanda(_pandaId);
        return (myCopy.sireId != 0);
    }
    function getWizzPandaQuotaOf(uint256 _pandaId) external view returns (uint256) {
        return wizzPandaQuota[_pandaId];
    }
    function pause() external {
        require(msg.sender == cooAddress || msg.sender == ceoAddress || msg.sender == cfoAddress);
        require(paused == false);

        paused = true;
    }
    function tokensOfOwner(address _owner) external view returns (uint256[] ownerTokens) {
        uint256 tokenCount = balanceOf(_owner);

        if (tokenCount == 0) {
            return new uint256[](0);
        } else {
            uint256[] memory result = new uint256[](tokenCount);
            uint256 totalPandas = totalSupply();
            uint256 resultIndex = 0;

            uint256 pandasOwned = 0;
            uint256 currentPandaId = 0;

            while (pandasOwned < totalPandas) {
                if (pandaIndexToOwner[currentPandaId] == _owner) {
                    result[resultIndex] = currentPandaId;
                    resultIndex++;
                }
                currentPandaId++;
                pandasOwned++;
            }
            return result;
        }
    }
    function saleAuctionERC20() public view returns(SaleAuctionERC20) {
        return SaleAuctionERC20(saleAuctionERC20Address);
    }
    function withdrawAuctionBalances() external {
      require(
        msg.sender == cooAddress ||
        msg.sender == ceoAddress ||
        msg.sender == cfoAddress
      );
      SaleAuction(saleAuction).withdraw();
      SaleAuctionERC20(saleAuctionERC20).withdraw();
    }
    function createPanda(uint256[2] _genes, uint256 _wizzPandaCount, uint256 _wizzPandaQuota) external payable {
      require(msg.sender == ceoAddress);
      require(paused == false);
      require(msg.value >= OPEN_PACKAGE_PRICE);

      address owner = msg.sender;
      uint256 wizzPandaCount = _wizzPandaCount;
      uint256 wizzPandaQuota = _wizzPandaQuota;
      uint256 genes = _genes[0];
      uint256 wizzType = _genes[1];

      require(geneScience.createPanda(owner, genes, wizzPandaCount, wizzPandaQuota, wizzType));
    }
    function symbol() external view returns (string) {
        return SYMBOL;
    }
    function setSaleAuctionERC20Address(address _saleAuctionAddress) public {
        require(msg.sender == ceoAddress);
        SaleAuction candidateContract = SaleAuction(_saleAuctionAddress);
        require(candidateContract.isSaleAuction());
        saleAuctionERC20Address = _saleAuctionAddress;
    }
    function cooldowns(uint256 _pandaId) external view returns (uint32) {
        return GEN0_INITIAL_COOLDOWNS[_pandaId / 8];
    }
    function transfer(address _to, uint256 _tokenId) external whenNotPaused {
        require(_to != address(0));
        require(_to != address(this));
        require(ownerOf(_tokenId) != _to);
        require(ownerOf(_tokenId) != msg.sender);

        clearAndTransferOwnership(msg.sender, _to, _tokenId);
    }
    function clearAndTransferOwnership(address _from, address _to, uint256 _tokenId) internal {
        uint256 currentBalance = balanceOf(_from);
        require(currentBalance > 0);
        balances[_from] -= 1;
        owners[_tokenId] = _to;
        if (_to != address(0)) {
            balances[_to] += 1;
            sireAllowedToAddress[_to] = 0;
            delete sireAllowedToAddress[_from];
        } else {
            delete sireAllowedToAddress[_from];
        }
        Transfer(_from, _to, _tokenId);
    }
    function autoBirthFee() public view returns (uint256) {
        return WIZZ_PANDA_QUOTA_PER_WIZZ_TYPE;
    }
    function setTotalWizzPandaOf(uint256 _pandaId, uint256 _wizzPandaCount) external payable {

        require(msg.sender == cooAddress || msg.sender == ceoAddress || msg.sender == cfoAddress);

        require(wizzPandaCount[_pandaId] == 0);
        require(_wizzPandaCount >= 0 && _wizzPandaCount <= WIZZ_PANDA_COUNT_PER_WIZZ_TYPE);

        wizzPandaCount[_pandaId] = _wizzPandaCount;
    }
    function pandaIndexToApproved(uint256 _pandaId)
        external
        view
        returns (address)
    {
        return sireAllowedToAddress[_pandaId];
    }
    function createGen0Auction(uint256 _pandaId) external payable {
        require(msg.sender == ceoAddress);

        require(_owns(msg.sender, _pandaId));

        _clearPregnancy(_pandaId);

        SaleAuction(0xeac9d94C).createSaleAuction(
            _pandaId,
            _getGen0Price(),
            GEN0_AUCTION_DURATION,
            msg.sender
        );
    }
    function _clearPregnancy(uint256 _pandaId) internal {
        Panda storage myCopy = pandas[_pandaId];
        myCopy.sireId = 0;
        myCopy.cooldownEndTime = SafeMath.add(now, GEN0_INITIAL_COOLDOWNS[myCopy.wizzPandaType]);
    }
    function _getGen0Price() internal view returns (uint256) {
        return _calculateGen0Price();
    }
    function _calculateGen0Price() internal view returns (uint256) {
        uint256 price = GEN0_STARTING_PRICE;
        uint256 discount = 0;

        if (gen0CreatedCount < GEN0_CREATION_LIMIT) {
            discount = SafeMath.div(SafeMath.mul(GEN0_STARTING_PRICE, gen0CreatedCount), GEN0_CREATION_LIMIT);
        }

        return SafeMath.sub(price, discount);
    }
    function isReadyToBreed(uint256 _pandaId) external view returns(bool) {
        require(_pandaId > 0);
        Panda storage myCopy = pandas[_pandaId];
        return _isReadyToBreed(myCopy);
    }
    function _isReadyToBreed(Panda storage _panda) internal view returns(bool) {
        if (_panda.sireId == 0) {
            return true;
        } else {
            return _panda.cooldownEndTime <= block.number;
        }
    }
    function _createPandas(uint256 _genes, uint256 _wizzPandaCount, uint256 _wizzType) internal {
        require(_wizzPandaCount <= WIZZ_PANDA_COUNT_PER_WIZZ_TYPE);

        if (_wizzPandaCount == 0) {
            _wizzPandaCount = WIZZ_PANDA_QUOTA_PER_WIZZ_TYPE;
        }

        uint256 genes = _genes;
        uint256 wizzPandaCount = _wizzPandaCount;
        uint256 wizzType = _wizzType;

        while (wizzPandaCount > 0) {
            if (totalSupply() >= GENSIS_TOTAL_COUNT + WIZZ_PANDA_COUNT_PER_WIZZ_TYPE * (wizzType - 1)) {
                break;
            }

            if (wizzPandaCount < WIZZ_PANDA_COUNT_PER_WIZZ_TYPE) {
                wizzPandaCount = WIZZ_PANDA_COUNT_PER_WIZZ_TYPE;
            }

            uint256 i = 0;
            while (i < wizzPandaCount) {
                _mintPanda(genes, wizzType);
                i++;
            }

            wizzPandaCount -= WIZZ_PANDA_COUNT_PER_WIZZ_TYPE;
            wizzType++;
        }
    }
    function _mintPanda(uint256 _genes, uint256 _wizzType) internal {
        require(totalSupply() < GENSIS_TOTAL_COUNT + WIZZ_PANDA_COUNT_PER_WIZZ_TYPE * 41);

        uint256 newPandaId = totalSupply();
        _addPanda(newPandaId, _genes, _wizzType);
        _clearPregnancy(newPandaId);
        _clearCooldown(newPandaId);
        _transfer(address(this), newPandaId);
    }
    function _addPanda(uint256 _pandaId, uint256 _genes, uint256 _wizzType) internal {
        require(_pandaId == totalSupply());
        require(_genes != 0);
        require(_wizzType != 0 && _wizzType <= 41);

        pandaIndexToOwner[_pandaId] = address(0);
        pandaIndexToSireAddress[_pandaId] = address(0);
        pandaIndexToGeneration[_pandaId] = 0;
        pandaIndexToParentId1[_pandaId] = 0;
        pandaIndexToParentId2[_pandaId] = 0;
        pandaIndexToWizzPandaCount[_pandaId] = 0;
        pandaIndexToWizzType[_pandaId] = uint32(_wizzType);
        pandaIndexToGenes[_pandaId] = uint64(_genes);
        pandaIndexToCooldown[_pandaId] = uint32(GEN0_INITIAL_COOLDOWNS[0]);
        pandaIndexToSiringCooldown[_pandaId] = uint32(GEN0_INITIAL_COOLDOWNS[0]);

        emit Birth(0, 0, _pandaId, _genes, _wizzType);
    }
    function _clearCooldown(uint256 _pandaId) internal {
        pandaIndexToCooldown[_pandaId] = uint32(GEN0_INITIAL_COOLDOWNS[0]);
        pandaIndexToSiringCooldown[_pandaId] = uint32(GEN0_INITIAL_COOLDOWNS[0]);
    }
    function saleAuction()
        external
        view
        returns(SaleAuction)
    {
        return SaleAuction(saleAuctionAddress);
    }
    function _breedWithAuto(uint256 _pandaId, uint256 _targetId, address _owner) internal {

      uint256 wizzPandaCount = getWizzPandaCountOf(_pandaId);
      uint256 wizzPandaQuota = getWizzPandaQuotaOf(wizzPandaCount);

      uint256 wizzType = getWizzTypeOf(wizzPandaCount);

      uint256 newPandaId = createPanda([wizzPandaCount,wizzPandaQuota],wizzType,_owner);

      _clearPregnancy(_targetId);

      _clearCooldown(_pandaId);

      _clearCooldown(newPandaId);

      _addPregnantCooldown(newPandaId, _targetId);

      _triggerCooldown(_pandaId);

      _transfer(_owner, newPandaId);
    }
    function _addPregnantCooldown(uint256 _pandaId, uint256 _targetId) internal {
      Panda storage myCopy = pandas[_pandaId];
      myCopy.cooldownEndBlock = SafeMath.add(block.number, GEN0_INITIAL_COOLDOWNS[getWizzPandaCountOf(_targetId)]);
    }
    function _triggerCooldown(uint256 _pandaId)
    function onlyCLevel()
        public
        view
        returns (bool)
    {
        return msg.sender == ceoAddress || msg.sender == cooAddress || msg.sender == cfoAddress;
    }
    function _nextPandaId()
        internal
        view
        returns (uint256)
    {
        return genes.length;
    }
    function _addPanda(
        uint256 _pandaId,
        uint256[2] _genes,
        uint256[2] _wizzTypes,
        address _owner
    )
        internal
    {
        require(_pandaId == genes.length);
        genes.push(Panda({
            genes: _genes[0],
            wizzTypes: _wizzTypes[0],
            owner: _owner,
            sireId: 0,
            pregnantUntilBlock: 0
        }));
        ownerPandaIndex[_owner].push(_pandaId);
        ownerPandaIndexCount[_owner]++;
    }
    function getWizzPandaCountOf(uint256 _wizzType) public view returns (uint256) {
        return wizzPandaCount[_wizzType];
    }
    function pregnantPandas() external view returns (uint256) { return _pandas.length; }
}


// dropped 9 malformed fragment(s) from the model output
