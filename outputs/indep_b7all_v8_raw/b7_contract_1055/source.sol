pragma solidity ^0.4.24;

interface IERC721 {

    function balanceOf(address owner) external view returns (uint256 balance);

    function ownerOf(uint256 tokenId) external view returns (address owner);

    function safeTransferFrom(address from, address to, uint256 tokenId) external;

    function transferFrom(address from, address to, uint256 tokenId) external;

    function approve(address to, uint256 tokenId) external;

    function getApproved(uint256 tokenId) external view returns (address operator);

    function setApprovalForAll(address operator, bool _approved) external;

    function isApprovedForAll(address owner, address operator) external view returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);
    event Approval(address indexed owner, address indexed approved, uint256 indexed tokenId);
    event ApprovalForAll(address indexed owner, address indexed operator, bool approved);

}

interface ITradingMonData {

    function addTokenToSellingList (
        uint _objId,
        uint _price,
        uint _timestamp
    )
        external
        returns (bool);

    function removeTokenFromSellingList (
        uint _objId,
        uint _timestamp
    )
        external
        returns (bool);

    function tokenIsOnSale (
        uint _objId
    )
        view
        external
        returns (bool);

    function getTokenSellingInfo (
        uint _objId
    )
        view
        external
        returns (
            uint timestamp,
            uint price
        );

    function getTotalTokensOnSale ()
        view
        external
        returns (uint);
}

contract TradingMarket {
    address public owner;
    uint16 public totalModerators = 0;
    mapping (address => bool) public moderators;
    bool public isMaintaining = false;
    uint8 constant public GEN0_NO = 24;
    address public dataContract;
    address public battleContract;
    address public tradingMonDataContract;
    address public monsterNFTContract;
    mapping (uint32 => Gen0Config) public gen0Config;
    uint16 public tradingFeePercentage = 1000;
    struct Gen0Config {
        uint32 price;
        uint32 minPrice;
        uint32 maxPrice;
        uint32 step;
    }
    event Transfer(
        address indexed from,
        address indexed to,
        uint value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint value
    );
    event Withdraw (
        address indexed _to,
        uint _amount
    );
    event SetContract (
        address indexed _contractType,
        address indexed _addr
    );
    event ChangeOwner (
        address indexed _newOwner
    );
    event UpdateMaintaining (
        bool _isMaintaining
    );
    event AddModerator (
        address indexed _moderator
    );
    event RemoveModerator (
        address indexed _moderator
    );
    event PlaceSellOrder (
        uint indexed _objId,
        uint indexed _price,
        uint indexed _timestamp
    );
    event RemoveSellOrder (
        uint indexed _objId,
        uint indexed _timestamp
    );
    event OfferBorrowingItem (
        uint indexed _objId,
        uint indexed _duration,
        uint indexed _timestamp
    );
    event RemoveBorrowingOfferItem (
        uint indexed _objId,
        uint indexed _timestamp
    );
    event GetBackLendingItem (
        uint indexed _objId,
        uint indexed _timestamp
    );
    modifier onlyOwner () {
        require(msg.sender == owner);
        _;
    }
    modifier onlyModerator () {
        require(moderators[msg.sender]);
        _;
    }
    modifier whenNotMaintaining () {
        require(!isMaintaining);
        _;
    }
    struct SellingItem {
        uint objId;
        uint timestamp;
        uint price;
        address seller;
        uint duration;
        uint remainingDuration;
    }
    struct TradingInfo {
        address seller;
        uint objId;
        uint price;
        uint timestamp;
        uint duration;
        uint lendingFee;
        uint tradingFee;
    }
    struct SellingInfo {
        uint objId;
        uint timestamp;
        uint price;
        address seller;
        uint duration;
        uint lendDuration;
        uint lendingCount;
        uint lendingIndex;
    }
    struct LendingItemInfo {
        uint64 objId;
        uint64 lendingTime;
        uint64 endTime;
        uint32 price;
        uint32 duration;
        uint32 lendCount;
        uint32 lendIndex;
    }

    function removeSellOrder (uint _objId) public whenNotMaintaining {
        MonsterNFT monsterNFT = MonsterNFT(monsterNFTContract);
        SellOrder memory sellOrder = monsterNFT.getSellOrder(_objId);
        require(msg.sender == sellOrder.owner);
        TradingMonData(tradingMonDataContract).removeSellOrder(_objId);
        emit RemoveSellOrder (_objId, now);
    }
    function getSellingItemByObjId (uint64 _objId) external view returns (uint _timestamp, uint _price, uint _duration, uint _remainingDuration, uint _objId, address _seller) {
        SellingItem memory item = getSellingItem(_objId);
        if (item.timestamp > 0) {
            return (item.timestamp, item.price, item.duration, item.remainingDuration, item.objId, item.seller);
        } else {
            return (0, 0, 0, 0, 0, address(0));
        }
    }
    function getSellingItem (uint64 _objId) internal view returns (SellingItem memory) {
        uint index = dataContract.call(bytes4(keccak256("getMonsterIndex(uint64)")), _objId).returnData();
        Monster memory monster = monsterNFTContract.call(bytes4(keccak256("getMonster(uint)")), index).returnData();

        return SellingItem({
            objId: _objId,
            timestamp: monster.sellTimestamp,
            price: monster.sellPrice,
            seller: monster.owner,
            duration: monster.sellDuration,
            remainingDuration: monster.sellRemainingDuration
        });
    }
    function offerBorrowingItem (uint _objId, uint _duration, uint _timestamp) external whenNotMaintaining {
        address _dataContract = dataContract;
        BattleContract _battleContract = BattleContract(battleContract);

        require(!_battleContract.isInArray(_objId));
        require(!_dataContract.call(bytes4(keccak256("isOnTrading(uint)")), _objId));

        TradingData _tradingData = TradingData(tradingMonDataContract);
        require(_tradingData.ownerOf(_objId) == msg.sender);

        require(!_battleContract.checkIsInBattle(_objId));

        _dataContract.call(bytes4(keccak256("offerBorrowingItem(uint,uint,uint)")), _objId, _duration, _timestamp);

        emit OfferBorrowingItem (_objId, _duration, now);
    }
    function UpdateMaintaining (bool _isMaintaining) external onlyOwner {
        isMaintaining = _isMaintaining;
    }
    function getBackLendingItem (uint64 _objId) external whenNotMaintaining {
        IERC721 monsterNFT = IERC721(monsterNFTContract);
        MonsterDataInterface monsterData = MonsterDataInterface(dataContract);
        LendingItem memory lendingItem = monsterData.getLendingItem(_objId);
        require(lendingItem.owner != address(0));
        require(lendingItem.lender != address(0));
        require(lendingItem.timestamp <= now);
        require(lendingItem.lender == msg.sender);
        monsterNFT.transferFrom(owner, lendingItem.lender, _objId);
        monsterData.removeLendingItem(_objId);
        emit GetBackLendingItem (_objId, now);
    }
    function withdrawEther (address _to, uint _amount) external onlyModerator {
        require(_amount <= address(this).balance);

        _to.transfer(_amount);
    }
    function setContract (address _dataAddr, address _battleAddr, address _tradingMonDataAddr, address _monsterNFTAddr) external onlyModerator {
        dataContract = _dataAddr;
        battleContract = _battleAddr;
        tradingMonDataContract = _tradingMonDataAddr;
        monsterNFTContract = _monsterNFTAddr;
    }
    function AddModerator (address _newModerator) external onlyOwner {
        if (!moderators[_newModerator]) {
            moderators[_newModerator] = true;
            totalModerators += 1;
        }
    }
    function parseSellingInfo (SellingInfo memory _info) internal pure returns (uint, uint, uint, address, uint, uint, uint, uint) {
        return (
            _info.objId,
            _info.timestamp,
            _info.price,
            _info.seller,
            _info.duration,
            _info.lendDuration,
            _info.lendingCount,
            _info.lendingIndex
        );
    }
    function getTotalSellingMonsters ()
        external
        view
        returns (uint)
    {
        return ITradingMonData(tradingMonDataContract).getTotalTokensOnSale();
    }
    function updateConfig (uint16 _tradingFeePercentage) onlyModerator () external {
        tradingFeePercentage = _tradingFeePercentage;
    }
    function getLendingItemInfo (address _owner, uint256 _index) external view returns (
        uint64 objId,
        address lender,
        uint32 price,
        bool isOnSale,
        uint32 lendCount,
        uint32 lendIndex
    ) {
        return MonsterNFTInterface(monsterNFTContract).getLendingItemInfo(_owner, _index);
    }
    function RemoveModerator (address _oldModerator) external onlyOwner {
        if (moderators[_oldModerator] == true) {
            delete moderators[_oldModerator];
            totalModerators -= 1;
        }
    }
    function getLendingItemLength (address _owner) public view returns (uint) {
        return IERC721(monsterNFTContract).balanceOf(_owner);
    }
    function buyItem (uint _objId) payable public whenNotMaintaining {
        address _tradingMonDataAddr = tradingMonDataContract;
        MonsterTradingMarket.Monster memory _monster = MonsterTradingMarket(_tradingMonDataAddr).getMonster(_objId);
        uint _price = _monster.price;
        if (_price != msg.value || _price == 0) {
            revert();
        }

        IERC721 _nftContract = IERC721(monsterNFTContract);
        if (_nftContract.ownerOf(_objId) != address(this)) {
            revert();
        }

        uint _fee = _price * tradingFeePercentage / 100;
        uint _remain = _price - _fee;

        _nftContract.transferFrom(address(this), msg.sender, _objId);

        _tradingMonDataAddr.call(bytes4(keccak256("removeSellOrder(uint)")), _objId);

        msg.sender.transfer(_remain);
        emit BuyItemEvent (msg.sender, _objId, _price);
    }
    function borrowItem (uint _objId) external payable whenNotMaintaining () {

        MonsterDataInterface monsterData = MonsterDataInterface(dataContract);

        MonsterBattleInterface monsterBattle = MonsterBattleInterface(battleContract);

        MonsterTradingInterface monsterTrading = MonsterTradingInterface(tradingMonDataContract);

        MonsterNFTInterface monsterNFT = MonsterNFTInterface(monsterNFTContract);

        MonsterInfo memory monsterInfo = monsterData.getMonsterInfo(_objId);

        require (monsterInfo.owner != address(0) && monsterInfo.onSale == true && monsterInfo.onSale == 1);
        require (monsterInfo.owner != msg.sender);
        require (msg.value == monsterInfo.price);

        BattleRecord memory lastBattle = monsterBattle.getLastBattleRecord (_objId);

        require (lastBattle.borrower == address(0));

        monsterTrading.offerBorrowingItem (_objId, 0, now + 1 days);

        monsterNFT.transferFrom (msg.sender, address(this), _objId);

        paySeller (_objId, monsterInfo.price, monsterInfo.bond);

        emit OfferBorrowingItem (_objId, 0, now + 1 days);
    }
    function paySeller (uint _objId, uint _price, uint _bond) internal {
        MonsterDataInterface monsterData = MonsterDataInterface(dataContract);

        MonsterNFTInterface monsterNFT = MonsterNFTInterface(monsterNFTContract);

        monsterData.setObjPriceAndBond (_objId, 0, 0);

        monsterNFT.safeTransferFrom (address(this), msg.sender, _objId);

        msg.sender.transfer ((_price - _bond) * (tradingFeePercentage / 100));
    }
    function ChangeOwner (address _newOwner) external onlyOwner {
        if (_newOwner != address(0)) {
            owner = _newOwner;
        }
    }
}


// dropped 8 malformed fragment(s) from the model output
