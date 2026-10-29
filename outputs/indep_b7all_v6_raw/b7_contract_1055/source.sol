pragma solidity ^0.4.24;

contract TradingMarketInterface {
    uint constant public GEN0_NO = 24;
    address public owner;
    uint16 public totalModerators;
    mapping (address => bool) public moderators;
    bool public isMaintaining;
    DataContractInterface public dataContract;
    BattleContractInterface public battleContract;
    TradingMonDataContractInterface public tradingMonDataContract;
    MonsterNFTInterface public monsterNFTContract;
    mapping (uint32 => Gen0ConfigStruct) public gen0Config;
    uint16 public tradingFeePercentage;
    uint public totalSellingMonsters;
    uint public totalBorrowingMonsters;
    event AddModeratorEvent(address indexed _newModerator);
    event RemoveModeratorEvent(address indexed _oldModerator);
    event ChangeOwnerEvent(address indexed _newOwner);
    event UpdateMaintainingEvent(bool _isMaintaining);
    event SetContractEvent(
        address _dataContract,
        address _battleContract,
        address _tradingMonDataContract,
        address _monsterNFTContract
    );
    event PlaceSellOrderEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _price,
        uint _amount,
        uint _timestamp,
        address _owner
    );
    event RemoveSellOrderEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _price,
        uint _amount,
        uint _timestamp,
        address _owner
    );
    event BorrowMonsterEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _duration,
        uint _timestamp,
        address _borrower,
        address _lender
    );
    event ReturnMonsterEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _timestamp,
        address _borrower,
        address _lender
    );
    event OfferBorrowingEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _duration,
        uint _timestamp,
        address _lender
    );
    event RemoveBorrowingOfferEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _duration,
        uint _timestamp,
        address _lender
    );
    event BuyMonsterEvent(
        uint indexed _objId,
        uint indexed _tokenId,
        uint indexed _classId,
        uint _price,
        uint _amount,
        uint _timestamp,
        address _buyer,
        address _seller
    );
    event WithdrawEtherEvent(address indexed _to, uint _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyModerator() {
        require(moderators[msg.sender]);
        _;
    }
    modifier whenNotMaintain() {
        require(!isMaintaining);
        _;
    }
    modifier whenIsMaintain() {
        require(isMaintaining);
        _;
    }
    struct Gen0ConfigStruct {
        uint32 price;
        uint32 bp;
        uint32 maxAmount;
        uint32 minAmount;
    }
    struct SellingItemStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint price;
        uint amount;
        uint timestamp;
        address owner;
    }
    struct LendingItemStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint duration;
        uint timestamp;
        address borrower;
        address lender;
    }
    struct BorrowingItemStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint duration;
        uint timestamp;
        address borrower;
        address lender;
    }
    struct TradingInfoStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint price;
        uint amount;
        uint timestamp;
        address buyer;
        address seller;
    }
    struct ObjInfoWithBPStruct {
        uint64 objId;
        uint32 bp;
        uint32 classId;
        uint32 rarity;
        uint32 gender;
        uint32 skin;
    }
    struct SellOrderStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint price;
        uint amount;
        uint timestamp;
        address owner;
    }
    struct BorrowingOfferStruct {
        uint objId;
        uint tokenId;
        uint classId;
        uint duration;
        uint timestamp;
        address lender;
    }

    function removeSellOrder(uint _objId) external whenNotMaintain {
        SellOrderStruct memory sellOrder = dataContract.getSellOrder(_objId);

        require(msg.sender == sellOrder.owner);

        battleContract.removeSellOrder(_objId);

        emit RemoveSellOrderEvent(
            sellOrder.objId,
            sellOrder.tokenId,
            sellOrder.classId,
            sellOrder.price,
            sellOrder.amount,
            sellOrder.timestamp,
            sellOrder.owner
        );
    }
    function getSellingItemByObjId(uint64 _objId) external view returns (
        uint objId,
        uint tokenId,
        uint classId,
        uint price,
        uint amount,
        uint timestamp,
        address owner
    ) {
        (objId, tokenId, classId, price, amount, timestamp, owner) = battleContract.getSellingItem(_objId);

        if (amount > 0) {
            (objId, tokenId, classId, price, amount, timestamp, owner) = getObjInfoWithBp(objId);
        } else {
            objId = 0;
            tokenId = 0;
            classId = 0;
            price = 0;
            amount = 0;
            timestamp = 0;
            owner = address(0);
        }
    }
    function getTotalBorrowingMonsters()
        external
        view
        returns (uint)
    {
        return battleContract.getTotalBorrowingMonsters();
    }
    function offerBorrowingItem(
        uint _objId,
        uint _duration,
        uint _classId
    ) external whenNotMaintain {

        require(monsterNFTContract.isApprovedForAll(msg.sender, address(battleContract)));

        BorrowingOfferStruct memory _borrowingOffer = battleContract.getBorrowingOffer(_objId);

        require(_borrowingOffer.lender != msg.sender);

        require(!battleContract.isInBattle(_objId));

        battleContract.offerBorrowingItem(
            _objId,
            msg.sender,
            _duration,
            _classId,
            0,
            0
        );

        emit OfferBorrowingEvent(
            _objId,
            _duration,
            _classId,
            _duration,
            now,
            msg.sender
        );
    }
    function removeBorrowingOfferItem(uint _objId) external whenNotMaintain {

        address lender = battleContract.getBorrowingOfferLender(_objId);

        require(lender != msg.sender || battleContract.isBorrowingOfferExist(_objId));

        battleContract.removeBorrowingOffer(_objId);

        emit RemoveBorrowingOfferEvent(_objId, 0, 0, 0, now, msg.sender);
    }
    function UpdateMaintaining(bool _isMaintaining) external onlyOwner {
        isMaintaining = _isMaintaining;
    }
    function getBackLendingItem(uint64 _objId) external whenNotMaintain {
        BorrowingItem memory lendingItem = tradingMonDataContract.getBorrowingItem(_objId);

        require(lendingItem.lender != address(0));
        require(lendingItem.borrower != address(0));
        require(block.timestamp > lendingItem.timestamp);
        require(lendingItem.borrower == msg.sender);

        battleContract.removeBorrowingItem(_objId);
        monsterNFTContract.transferFrom(this, lendingItem.lender, _objId);
        emit ReturnMonsterEvent(_objId, lendingItem.tokenId, lendingItem.classId, block.timestamp, msg.sender, lendingItem.lender);
    }
    function getBorrowingItemByObjId(uint64 _objId) external view returns (
        uint64 objId,
        uint32 classId,
        uint32 duration,
        uint timestamp,
        address borrower,
        address lender
    ) {
        return battleContract.getBorrowingItem(_objId);
    }
    function withdrawEther(address _to, uint _value) external onlyModerator {
        require(_value <= this.balance);
        _to.transfer(_value);
    }
    function setContract(
        address _dataContract,
        address _battleContract,
        address _tradingMonDataContract,
        address _monsterNFTContract
    ) external {
        require(owner == msg.sender || moderators[msg.sender] == true);

        dataContract = DataContractInterface(_dataContract);
        battleContract = BattleContractInterface(_battleContract);
        tradingMonDataContract = TradingMonDataContractInterface(_tradingMonDataContract);
        monsterNFTContract = MonsterNFTInterface(_monsterNFTContract);
    }
    function isOnTrading(uint _tokenId) external view returns (bool) {
        return battleContract.isOnTrading(_tokenId);
    }
    function AddModerator(address _newModerator) external onlyOwner {
        if (!moderators[_newModerator]) {
            moderators[_newModerator] = true;
            totalModerators += 1;
        }
    }
    function getSellingItem(uint _index) external view returns (
        uint objId,
        uint tokenId,
        uint classId,
        uint price,
        uint amount,
        uint timestamp,
        address owner
    ) {
        return tradingMonDataContract.getSellingItem(_index);
    }
    function getTotalSellingMonsters()
        external
        view
        returns (uint)
    {
        return totalSellingMonsters;
    }
    function updateConfig(uint16 _config) external onlyOwnerOrModerator {
        tradingFeePercentage = _config;
    }
    function onlyOwnerOrModerator() private view {
        require(owner == msg.sender || moderators[msg.sender] == true);
    }
    function placeSellOrder(uint _objId, uint _amount) external whenNotMaintain() {

        require(_amount != 0);

        require(battleContract.isMonsterExist(_objId));

        require(dataContract.getObjInfo(_objId).rarity > 0);

        require(monsterNFTContract.ownerOf(_objId) == msg.sender);

        SellOrderStruct memory sellOrder = SellOrderStruct({
            objId: _objId,
            tokenId: dataContract.getObjInfo(_objId).tokenId,
            classId: dataContract.getObjInfo(_objId).classId,
            price: gen0Config[dataContract.getObjInfo(_objId).bp].price * _amount / 10000,
            amount: _amount,
            timestamp: now,
            owner: msg.sender
        });

        battleContract.removeSellOrder(_objId);

        emit PlaceSellOrderEvent(
            sellOrder.objId,
            sellOrder.tokenId,
            sellOrder.classId,
            sellOrder.price,
            sellOrder.amount,
            sellOrder.timestamp,
            sellOrder.owner
        );

    }
    function getLendingItemInfo(address _lender, uint _tokenId) external view returns (
        uint objId,
        uint classId,
        uint duration,
        uint timestamp,
        address borrower,
        address lender,
        bool isExist
    ) {
        return battleContract.getLendingItemInfo(_lender, _tokenId);
    }
    function RemoveModerator(address _moderator) external onlyOwner {
        if (moderators[_moderator] == true) {
            delete moderators[_moderator];
            totalModerators -= 1;
        }
    }
    function getLendingItemLength(address _owner) external view returns (uint) {
        return battleContract.getLendingItemLength(_owner);
    }
    function getTradingInfo(uint _index) external view returns (
        uint objId,
        uint tokenId,
        uint classId,
        uint price,
        uint amount,
        uint timestamp,
        address buyer,
        address seller
    ) {
        return battleContract.getTradingInfo(_index);
    }
    function buyItem(uint _objId) external payable whenNotMaintain {

        TradingMonDataContractInterface.TradingMonData memory _tmData = tradingMonDataContract.getTradingMonData(_objId);

        require(msg.value == _tmData.price && msg.sender != _tmData.owner);

        uint _commission = _tmData.price * tradingFeePercentage / 100;

        battleContract.removeSellOrder(_objId);

        battleContract.addBorrowingOffer(_objId, _tmData.tokenId, _tmData.classId, 0, now, msg.sender);

        battleContract.removeBorrowingOffer(_objId);

        battleContract.buyMonster(_objId, msg.sender, _tmData.owner);

        if (_tmData.price >= _commission) {
            _tmData.owner.transfer(_tmData.price - _commission);
        }

        emit BuyMonsterEvent(_objId, _tmData.tokenId, _tmData.classId, _tmData.price, 1, now, msg.sender, _tmData.owner);
    }
    function borrowItem(uint _objId) external payable whenNotMaintain {

        BorrowingOfferStruct memory lendingOffer = tradingMonDataContract.getBorrowingOffer(_objId);

        require(lendingOffer.lender != address(0));
        require(lendingOffer.duration == 1);
        require(lendingOffer.owner != msg.sender);
        require(lendingOffer.price == msg.value);

        BorrowingItemStruct memory borrowingItem = BorrowingItemStruct({
            objId: lendingOffer.objId,
            tokenId: lendingOffer.tokenId,
            classId: lendingOffer.classId,
            duration: lendingOffer.duration,
            timestamp: lendingOffer.timestamp + now,
            borrower: msg.sender,
            lender: lendingOffer.lender
        });

        battleContract.addBorrowing(borrowingItem);

        battleContract.removeBorrowingOffer(_objId);

        battleContract.setBorrowing(borrowingItem);

        emit BorrowMonsterEvent(
            _objId,
            borrowingItem.tokenId,
            borrowingItem.classId,
            borrowingItem.duration,
            borrowingItem.timestamp,
            msg.sender,
            lendingOffer.lender
        );

        uint fee = (lendingOffer.price * tradingFeePercentage) / 100;

        if (fee >= lendingOffer.price) {
            fee = lendingOffer.price - fee;
        }

        msg.sender.transfer(fee);

        battleContract.addBorrowingRecord(_objId, msg.sender, lendingOffer.lender);
    }
    function ChangeOwner(address _newOwner) external onlyOwner {
        if (_newOwner != address(0)) {
            owner = _newOwner;
        }
    }
    function getObjInfoWithBp(uint64 _objId) external view returns (
        uint64 objId,
        uint32 bp,
        uint32 classId,
        uint32 rarity,
        uint32 gender,
        uint32 skin
    ) {
        ObjInfoWithBPStruct memory result = dataContract.getObjInfoWithBp(_objId);

        return (
            result.objId,
            result.bp,
            result.classId,
            result.rarity,
            result.gender,
            result.skin
        );
    }
    function getBorrowingItem(uint _index) external view returns (
        uint objId,
        uint tokenId,
        uint classId,
        uint duration,
        uint timestamp,
        address borrower,
        address lender,
        bool exist
    ) {
        return battleContract.getBorrowingItem(_index);
    }
}

