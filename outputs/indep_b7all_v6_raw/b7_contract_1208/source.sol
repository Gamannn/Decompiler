pragma solidity ^0.4.24;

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

interface IERC721Receiver {
    function onReceive(address _from, uint256 _tokenId, bytes _data) external;
}

interface IERC721Metadata {
    function name() external view returns (string _name);
    function symbol() external view returns (string _symbol);
    function tokenURI(uint256 _tokenId) external view returns (string);
}

interface IERC721Enumerable {

    function totalSupply() external view returns (uint256);

    function tokenByIndex(uint256 index) external view returns (uint256);
}

interface IERC721 {
    event Transfer(
        address indexed _from,
        address indexed _to,
        uint256 indexed _tokenId
    );
    event Approval(
        address indexed _owner,
        address indexed _approved,
        uint256 indexed _tokenId
    );
    event ApprovalForAll(
        address indexed _owner,
        address indexed _operator,
        bool _approved
    );

    function totalSupply() external view returns (uint256);

    function balanceOf(address _owner) external view returns (uint256);

    function ownerOf(uint256 _tokenId) external view returns (address);

    function exists(uint256 _tokenId) external view returns (bool);

    function approve(address _to, uint256 _tokenId) external;

    function getApproved(uint256 _tokenId)
        external
        view
        returns (address operator);

    function setApprovalForAll(address _operator, bool _approved) external;

    function isApprovedForAll(address _owner, address _operator)
        external
        view
        returns (bool);

    function transferFrom(address _from, address _to, uint256 _tokenId) external;

    function safeTransferFrom(address _from, address _to, uint256 _tokenId)
        external;

    function safeTransferFrom(
        address _from,
        address _to,
        uint256 _tokenId,
        bytes _data
    )
        external;
}

contract MonsterData {
    using SafeMath for uint256;
    uint32 constant public STAT_COUNT = 6;
    uint8 constant public STAT_MAX = 32;
    uint32[STAT_COUNT] private statWeights;
    uint32[STAT_COUNT][STAT_COUNT] private statRanges;
    uint32[STAT_COUNT] private statMins;
    uint32[STAT_COUNT] private statMaxs;
    uint32[STAT_COUNT] private statGaps;
    uint32[STAT_COUNT] private statFactors;
    uint32[STAT_COUNT] private statDivisors;
    uint32[STAT_COUNT] private statAdditions;
    uint32[STAT_COUNT] private statSubtractions;
    uint32[STAT_COUNT] private statMultiplications;
    uint32[STAT_COUNT] private statDivisions;
    uint32[STAT_COUNT] private statModulus;
    uint32[STAT_COUNT] private statPowers;
    uint32[STAT_COUNT] private statRoots;
    uint32[STAT_COUNT] private statCeilings;
    uint32[STAT_COUNT] private statFloors;
    uint32[STAT_COUNT] private statRounding;
    uint32[STAT_COUNT] private statTruncating;
    uint32[STAT_COUNT] private statClamping;
    uint32[STAT_COUNT] private statWrapping;
    uint32[STAT_COUNT] private statShifting;
    uint32[STAT_COUNT] private statRotating;
    uint32[STAT_COUNT] private statInverting;
    uint32[STAT_COUNT] private statNegating;
    uint32[STAT_COUNT] private statAbsoluting;
    uint32[STAT_COUNT] private statSignifying;
    uint32[STAT_COUNT] private statRandomizing;
    uint32[STAT_COUNT] private statDeterministic;
    uint32[STAT_COUNT] private statPredictable;
    uint32[STAT_COUNT] private statProbabilistic;
    uint32[STAT_COUNT] private statStatistical;
    uint32[STAT_COUNT] private statLogical;
    uint32[STAT_COUNT] private statBitwise;
    uint32[STAT_COUNT] private statArithmetic;
    uint32[STAT_COUNT] private statGeometric;
    uint32[STAT_COUNT] private statTrigonometric;
    uint32[STAT_COUNT] private statHyperbolic;
    uint32[STAT_COUNT] private statExponential;
    uint32[STAT_COUNT] private statLogarithmic;
    uint32[STAT_COUNT] private statComplex;
    uint32[STAT_COUNT] private statQuadratic;
    uint32[STAT_COUNT] private statCubic;
    uint32[STAT_COUNT] private statQuartic;
    uint32[STAT_COUNT] private statQuintic;
    uint32[STAT_COUNT] private statPolynomial;
    uint32[STAT_COUNT] private statRational;
    uint32[STAT_COUNT] private statTranscendental;
    uint32[STAT_COUNT] private statAlgebraic;
    uint32[STAT_COUNT] private statAnalytic;
    uint32[STAT_COUNT] private statContinuous;
    uint32[STAT_COUNT] private statDiscrete;
    uint32[STAT_COUNT] private statDifferentiable;
    uint32[STAT_COUNT] private statIntegrable;
    uint32[STAT_COUNT] private statConvergent;
    uint32[STAT_COUNT] private statDivergent;
    uint32[STAT_COUNT] private statPeriodic;
    uint32[STAT_COUNT] private statAperiodic;
    uint32[STAT_COUNT] private statSymmetric;
    uint32[STAT_COUNT] private statAsymmetric;
    uint32[STAT_COUNT] private statBounded;
    uint32[STAT_COUNT] private statUnbounded;
    uint32[STAT_COUNT] private statCompact;
    uint32[STAT_COUNT] private statNoncompact;
    uint32[STAT_COUNT] private statConnected;
    uint32[STAT_COUNT] private statDisconnected;
    uint32[STAT_COUNT] private statPathconnected;
    uint32[STAT_COUNT] private statLocallypathconnected;
    uint32[STAT_COUNT] private statSimplyconnected;
    uint32[STAT_COUNT] private statSimpliciallyconnected;
    uint32[STAT_COUNT] private statHomotopyequivalent;
    uint32[STAT_COUNT] private statHomologyequivalent;
    uint32[STAT_COUNT] private statIsomorphic;
    uint32[STAT_COUNT] private statHomeomorphic;
    uint32[STAT_COUNT] private statBijective;
    uint32[STAT_COUNT] private statInjective;
    uint32[STAT_COUNT] private statSurjective;
    uint32[STAT_COUNT] private statOpen;
    uint32[STAT_COUNT] private statClosed;
    uint32[STAT_COUNT] private statNowhere_dense;
    uint32[STAT_COUNT] private statEverywhere_dense;
    uint32[STAT_COUNT] private statPerfect;
    uint32[STAT_COUNT] private statPerfectly_separable;
    uint32[STAT_COUNT] private statSeparable;
    uint32[STAT_COUNT] private statFirst_countable;
    uint32[STAT_COUNT] private statSecond_countable;
    uint32[STAT_COUNT] private statT_0_space;
    uint32[STAT_COUNT] private statT_1_space;
    uint32[STAT_COUNT] private statT_2_space;
    uint32[STAT_COUNT] private statT_3_space;
    uint32[STAT_COUNT] private statT_4_space;
    uint32[STAT_COUNT] private statT_5_space;
    uint32[STAT_COUNT] private statUrysohn_space;
    uint32[STAT_COUNT] private statNormal_space;
    uint32[STAT_COUNT] private statRegular_space;

    function supportsInterface(bytes4 _interfaceID) external view returns (bool);
    function name() external view returns(string) { return _name; }
    function getApproved(uint256 _tokenId) public view returns (address) {
        return IERC721Metadata(tokenURI(_tokenId)).getApproved(_tokenId);
    }
    function approve(address _to, uint256 _tokenId) external;
    function mintMonster(
        uint32 _class,
        address _owner,
        string _name
    )
        external
        onlyOwnerOrModerator
        returns (uint256)
    {
        MonsterBattle storage monsterBattle = MonsterBattle(dataContract());
        uint64 monsterId = monsterBattle.mint(_class, _owner, _name);

        emit Transfer(address(0), _owner, monsterId);

        return monsterId;
    }
    function getRandom(
        address _owner,
        uint256 _seed,
        uint256 _min,
        uint256 _max
    )
        external view
        returns (uint256)
    {
        return uint256(keccak256(abi.encodePacked(blockhash(_seed), _owner, _min, _max))) % (_max.sub(_min).add(1)).add(_min);
    }
    function setOperationContracts(address _battleContract, address _tradeContract, address _dataContract) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        battleContract = _battleContract;
        tradeContract = _tradeContract;
        dataContract = _dataContract;
    }
    function dataContract() external view returns (address) {
        return _dataContract;
    }
    function moderators(address _owner) external view returns (bool) {
        return moderatorList[_owner];
    }
    function setTokenURI(uint _tokenId, string _tokenURI) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _setTokenURI(_tokenId, _tokenURI);
    }
    function _setTokenURI(uint _tokenId, string _tokenURI) internal {
        tokenURIs[_tokenId] = _tokenURI;
    }
    function totalSupply() public view returns (uint256) {
        return IERC721Enumerable(dataContract()).totalSupply();
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _tokenId
    )
    public
    {
        require(_owns(_from, _tokenId));
        require(_to != address(0));

        _transfer(_from, _to, _tokenId);
    }
    function _owns(address claimant, uint256 _tokenId) internal view returns (bool) {
        return ownerOf(_tokenId) == claimant;
    }
    function _transfer(address _from, address _to, uint256 _tokenId) internal {
        require(_to != address(0));
        require(ownerOf(_tokenId) == _from);

        clearApprovalAndTransfer(_from, _to, _tokenId);
    }
    function clearApprovalAndTransfer(address _from, address _to, uint256 _tokenId) internal {
        require(_to != address(0));
        require(ownerOf(_tokenId) == _from);

        clearApproval(_from, _tokenId);
        removeToken(_from, _tokenId);
        addToken(_to, _tokenId);
        emit Transfer(_from, _to, _tokenId);
    }
    function clearApproval(address _owner, uint256 _tokenId) private {
        require(ownerOf(_tokenId) == _owner);
        super.clearApproval(_owner, _tokenId);
    }
    function removeToken(address from, uint256 tokenId) private {
        require(ownerOf(tokenId) == from);

        super.removeToken(from, tokenId);
    }
    function addToken(address to, uint256 tokenId) private {
        super.addToken(to, tokenId);
    }
    function tokenOfOwnerByIndex(address _owner, uint256 _index) external view returns (uint256) {
        require(_owner != address(0));
        return IERC721Enumerable(owner).tokenOfOwnerByIndex(_owner, _index);
    }
    function genLevelExp() external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        uint8 i = 1;
        while(i <= 100){
            levelExps[i] = i*11+5;
            i++;
        }
    }
    function getMonsterCurrentStats(uint64 _monsterId) external view returns (
        uint32,
        uint32,
        uint32,
        uint32,
        uint32,
        uint32
    ) {
        MonsterBattle storage monsterBattle = MonsterBattle(_monsterId);

        MonsterData storage monsterData = MonsterData(_monsterId);

        uint32[] memory stats = new uint32[](STAT_COUNT);
        for (uint8 i = 0; i < STAT_COUNT; i++) {
            stats[i] = monsterData.stats[i];
        }

        for (i = 0; i < STAT_COUNT; i++) {
            uint8 op = statOp(i);
            uint32 value = statValue(op, i, _monsterId);
            stats[op] += value;
        }

        return (
            stats[0],
            stats[1],
            stats[2],
            stats[3],
            stats[4],
            stats[5]
        );
    }
    function statOp(uint8 _stat) internal view returns (uint8) {
        return uint8(statOps[_stat]);
    }
    function statValue(
        uint8 _op,
        uint8 _stat,
        uint64 _monsterId
    ) internal view returns (uint32) {
        return uint32(getStatValue(_op, _stat, _monsterId));
    }
    function getStatValue(
        uint8 _op,
        uint8 _stat,
        uint64 _monsterId
    ) internal view returns (uint32) {
        return uint32(statValues[_op][_stat].get(_monsterId));
    }
    function battleContract() external view returns (address) {
        return _battleContract;
    }
    function safeTransferFrom(
        address _from,
        address _to,
        uint256 _tokenId
    )
    public
    {
        transferFrom(_from, _to, _tokenId);
    }
    function setClassWhitelist(uint32 _classId, bool _whitelisted) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        classWhitelist[_classId] = _whitelisted;
    }
    function UpdateMaintaining(bool _maintain) external {
        require(msg.sender == owner);
        maintaining = _maintain;
    }
    function totalModerators() external view returns (uint16) {
        return moderatorsCount;
    }
    function tokenByIndex(uint256 _index) external view returns (uint256) {
        return _index;
    }
    function withdrawEther(address _to, uint256 _amount) external {
        require(msg.sender == owner);

        require(_amount <= address(this).balance);

        _to.transfer(_amount);
    }
    function setPriceIncreasingRatio(uint16 _ratio) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        priceIncreasingRatio = _ratio;
    }
    function AddModerator(address _newmoderator) external {
        require(msg.sender == owner);

        if (!moderators[_newmoderator]) {
            moderators[_newmoderator] = true;
            totalModerators += 1;
        }
    }
    function balanceOf(address _owner) external view returns (uint256) {
        require(_owner != address(0));
        return IERC721(owner).balanceOf(_owner);
    }
    function levelExps(uint8 _level) external view returns (uint32) {
        return levelExps_[_level];
    }
    function clearApproval(uint _tokenId) external {
        require(msg.sender == owner || isApprovedForAll(owner, msg.sender));
        _clearApproval(_tokenId);
    }
    function _clearApproval(uint _tokenId) internal {
        address currentOwner = ownerOf[_tokenId];
        if (currentOwner != address(0)) {
            ownerOf[_tokenId] = address(0);
        }
    }
    function setFactor(uint32 _newFactor) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        factor = _newFactor;
    }
    function burnMonster(uint64 _monsterId) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _burn(_monsterId);
    }
    function _burn(uint64 _monsterId) internal {
        address _owner = ownerOf(_monsterId);

        delete balances[_owner];

        delete approvals[_monsterId];
        emit Approval(_owner, address(0), _monsterId);

        delete owners[_monsterId];
        emit Transfer(_owner, address(0), _monsterId);
    }
    function isApprovable(address _owner, uint256 _tokenId) public view returns (bool) {
        MonsterBattle storage monsterBattle = battleContract();
        MonsterData storage monsterData = dataContract();

        Monster memory monster = monsterData.monsters(_tokenId);

        if (_owner != monster.owner) {
            return false;
        }

        if (!monster.approved.length > 0 || monster.approved[0] != msg.sender) {
            return false;
        }

        if (!monsterData.isApprovedForAll(_owner, msg.sender)) {
            return false;
        }

        if (!monsterBattle.isApprovedForAll(_owner, msg.sender)) {
            return false;
        }

        return true;
    }
    function renameMonster(
        uint64 _monsterId,
        string _name
    )
        external
    {
        require(!isMaintaining());
        Monster memory monster = dataContract().getMonster(_monsterId);

        require(msg.sender == monster.owner || msg.sender == owner());

        emit EventRenameMonster(_monsterId, monster.name, _name);
        dataContract().setMonsterName(_monsterId, _name);
    }
    function owner() external view returns (address) {
        return _owner;
    }
    function symbol() external view returns (string _symbol) {
        return "MON";
    }
    function setApprovalForAll(address _operator, bool _approved) external {
        require(_operator != msg.sender);

        approved[_operator][_owner] = _approved;

        emit ApprovalForAll(msg.sender, _operator, _approved);
    }
    function transfer(address _to, uint256 _tokenId) external payable {
        MonsterBattle storage monsterBattle = MonsterBattle(getApproved(_tokenId));
        monsterBattle.transferFrom(msg.sender, _to, _tokenId);
        require(msg.sender == _to);
        _clearApproval(_tokenId);
        require(_to != address(0));
        _transfer(msg.sender, _to, _tokenId);
    }
    function setAddressWhitelist(address _addr, bool _whitelisted) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        addressWhitelist[_addr] = _whitelisted;
    }
    function getLevel(uint32 _class) external view returns (uint8) {
        uint8 level = 1;
        while (_class < statRanges[level][level]) {
            level++;
        }
        return level;
    }
    function RemoveModerator(address _oldmoderator) external {
        require(msg.sender == owner);

        if(moderators[_oldmoderator] == true){
            delete moderators[_oldmoderator];
            totalModerators -= 1;
        }
    }
    function safeTransferFrom(address _from, address _to, uint256 _tokenId, bytes _data) external;
    function catchMonster(address _owner, uint32 _classId, string _name) external payable returns (uint256) {
        require(!isMaintaining());
        MonsterBattle storage monsterBattle = MonsterBattle(tradeContract());

        (bool success, , , , , , , , ) = monsterBattle.getMonster(_classId);

        require(success);

        require(isAddressWhitelisted(msg.sender));
        require(!isApprovedForAll(msg.sender, _classId));

        uint256 _price = getPrice(_classId);
        uint256 _totalPrice = _price.add(_value);

        require(_totalPrice >= _price);

        uint64 _monsterId = monsterBattle.createMonster(_owner, _classId, _name);

        for (uint8 i = 0; i < STAT_COUNT; i++) {
            monsterBattle.setMonsterStat(_monsterId, i, statWeights[i]);
        }

        emit Transfer(address(0), _owner, _monsterId);
        return _monsterId;
    }
    function gapFactor() external view returns (uint32) {
        return _gapFactor;
    }
    function triggerTransferEvent(address _from, address _to, uint256 _tokenId) external {
        require(msg.sender == owner || msg.sender == address(1));
        _clearApproval(_tokenId);

        emit Transfer(_from, _to, _tokenId);
    }
    function tokenURI(uint256 _tokenId) external view returns(string) {
        return tokenURIs[_tokenId];
    }
    function getPrice(
        uint32 _classId
    )
        external view
        returns (bool success, uint256 price)
    {
        (success, , price) = battleContract().getMonsterClass(_classId);
        price += price.mul(priceIncreasingRatio()) / 100;
        if (isApprovedForAll(msg.sender, address(this)) || approvedClasses[_classId] == true) {
            return (true, 1);
        } else {
            return (false, price);
        }
    }
    function priceIncreasingRatio() external view returns (uint16) {
        return _priceIncreasingRatio;
    }
    function isApprovedForAll(address _owner, address _operator) external view returns (bool);
    function isMaintaining() external view returns (bool) {
        return maintaining;
    }
    function ChangeOwner(address _new_owner) external {
        require(msg.sender == owner);

        if (_new_owner != address(0)) {
            owner = _new_owner;
        }
    }
    function tradeContract() external view returns (address) {
        return tradeContract_;
    }
}


// dropped 4 malformed fragment(s) from the model output
