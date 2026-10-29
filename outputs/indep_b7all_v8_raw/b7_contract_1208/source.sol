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
    function onERC721Received(address operator, address from, uint256 tokenId, bytes data) external returns (bytes4);
}

interface IERC721 {
    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);

    event Approval(address indexed owner, address indexed approved, uint256 indexed tokenId);

    event ApprovalForAll(address indexed owner, address indexed operator, bool approved);

    function balanceOf(address owner) external view returns (uint256 balance);

    function ownerOf(uint256 tokenId) external view returns (address owner);

    function safeTransferFrom(address from, address to, uint256 tokenId) external;

    function transferFrom(address from, address to, uint256 tokenId) external;

    function approve(address to, uint256 tokenId) external;

    function getApproved(uint256 tokenId) external view returns (address operator);

    function setApprovalForAll(address operator, bool _approved) external;

    function isApprovedForAll(address owner, address operator) external view returns (bool);

    function safeTransferFrom(address from, address to, uint256 tokenId, bytes data) external;

    function _exists(uint256 tokenId) external view returns (bool);

    function _isApprovedOrOwner(address spender, uint256 tokenId) external view returns (bool);
}

contract MonsterData {
    using SafeMath for uint256;
    using SafeMath for uint32;
    using SafeMath for uint64;
    using SafeMath for uint16;
    using SafeMath for uint8;
    mapping (uint64 => uint32) private _monsterClasses;
    mapping (uint64 => uint32) private _monsterLevels;
    mapping (uint64 => uint32) private _monsterStars;
    mapping (uint64 => uint32) private _monsterCPs;
    mapping (uint64 => uint32) private _monsterPrices;
    mapping (uint64 => uint32) private _monsterCats;
    mapping (uint64 => uint32) private _monsterHPs;
    mapping (uint64 => uint32) private _monsterATKs;
    mapping (uint64 => uint32) private _monsterDEFs;
    mapping (uint64 => uint32) private _monsterSPds;
    mapping (uint64 => uint32) private _monsterLUCKs;
    mapping (uint64 => uint32) private _monsterSkills;
    mapping (uint64 => uint32) private _monsterSkillLvls;
    mapping (uint64 => uint32) private _monsterAwakenings;
    mapping (uint64 => uint32) private _monsterAwakeNums;
    mapping (uint64 => uint32) private _monsterAwakeStages;
    mapping (uint64 => uint32) private _monsterAwakeCosts;
    mapping (uint64 => uint32) private _monsterAwakeMaterials;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs;
    mapping (uint64 => uint32) private _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums;

    function supportsInterface(bytes4 interfaceID) external view returns (bool);
    function getMonsterCP(uint64 _id) external view returns (
        uint32,
        uint32,
        uint32,
        uint32,
        uint32,
        uint32
    ) {
        MonsterBattle storage monsterBattle = MonsterBattle(dataContract());
        uint32[] memory exps = new uint32[](STAT_COUNT);
        uint32[] memory levels = new uint32[](STAT_COUNT);

        uint32 base = _monsterCPs[_id];
        uint32 star = _monsterStars[_id];

        uint32 i;
        while (i < STAT_COUNT) {
            exps[i] = genLevelExp();
            levels[i] = getLevel(exps[i]);
            i++;
        }

        uint32 sum = 0;
        uint32 j;
        while (j < STAT_COUNT) {
            sum += exps[j].mul(levels[j]);
            j++;
        }

        uint32 avg = sum.div(STAT_COUNT);
        uint32 cp = avg.mul(star).div(3);

        uint32 k;
        while (k < STAT_COUNT) {
            exps[k] = monsterBattle.getStatExp(_id, k);
            levels[k] = monsterBattle.getStatLevel(_id, k);
            k++;
        }

        uint32 sum2 = 0;
        uint32 l;
        while (l < STAT_COUNT) {
            sum2 += exps[l].mul(levels[l]);
            l++;
        }

        uint32 avg2 = sum2.div(STAT_COUNT);
        uint32 cp2 = avg2.mul(star).div(3);

        return (base, cp, cp2, avg, avg2, star);
    }
    function name() external view returns(string) {
        return _name;
    }
    function getApproved(uint256 _tokenId) public view returns (address) {
        return super.getApproved(_tokenId);
    }
    function approve(address to, uint256 tokenId) public;
    function mintMonster(
        uint32 monsterClass,
        address owner,
        string name
    )
        external
        onlyOwnerOrModerator
        returns (uint256)
    {
        MonsterBattle storage monsterBattle = MonsterBattle(tradeContract());
        uint64 monsterID = monsterBattle.createMonster(monsterClass, owner, 96, name);

        _mint(monsterID, owner);

        emit Transfer(0, owner, monsterID);
        return monsterID;
    }
    function getRandom(address _addr, uint256 _seed1, uint256 _seed2, uint256 _seed3) external view returns (uint256) {
        return uint256(keccak256(abi.encodePacked(blockhash(_seed2), _addr, _seed1, _seed3)));
    }
    function setOperationContracts(address _dataContract, address _tradeContract, address _battleContract) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        dataContract = _dataContract;
        tradeContract = _tradeContract;
        battleContract = _battleContract;
    }
    function dataContract() public view returns (address) {
        return _dataContract;
    }
    function moderators(address _owner) public view returns (bool) {
        return _moderators[_owner];
    }
    function setTokenURI(uint256 _tokenId, string _tokenURI) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        super.setTokenURI(_tokenId, _tokenURI);
    }
    function totalSupply() external view returns (uint256);
    function transferFrom(address _from, address _to, uint256 _tokenId) external {
        MonsterBattle storage monsterBattle = MonsterBattle(tradeContract());
        TokenData storage tokenData = _tokenData(_tokenId);

        require(tokenData.owner != address(0));
        _clearApproval(_tokenId);
        require(tokenData.owner == _from);
        require(_to != address(0));

        _transfer(_from, _to, _tokenId);

        emit Transfer(_from, _to, _tokenId);
    }
    function _clearApproval(uint256 _tokenId) internal {
        require(_exists(_tokenId));
        _approvals[_tokenId] = 0;
    }
    function _exists(uint256 _tokenId) internal view returns (bool) {
        return _ownerOf(_tokenId) != address(0);
    }
    function _transfer(address _from, address _to, uint256 _tokenId) internal {
        require(_to != address(0));
        require(_to != _from);
        require(_ownerOf(_tokenId) == _from);

        _removeToken(_from, _tokenId);
        _addTokenTo(_to, _tokenId);

        emit Transfer(_from, _to, _tokenId);
    }
    function _removeToken(address _from, uint256 _tokenId) internal {
        require(_exists(_tokenId));
        require(_ownerOf(_tokenId) == _from);

        uint256 tokenIndex = _ownedTokensIndex[_tokenId];
        uint256 lastTokenIndex = balanceOf(_from).sub(1);
        uint256 lastToken = _ownedTokens[_from][lastTokenIndex];

        _ownedTokens[_from][tokenIndex] = lastToken;
        _ownedTokensIndex[lastToken] = tokenIndex;
        _ownedTokens[_from].length--;

        _balances[_from] = _balances[_from].sub(1);
    }
    function _addTokenTo(address _to, uint256 _tokenId) internal {
        require(_to != address(0));
        require(!_exists(_tokenId));

        _tokenOwner[_tokenId] = _to;
        _ownedTokensCount[_to] = _ownedTokensCount[_to].add(1);
    }
    function _ownerOf(uint256 _tokenId) internal view returns (address) {
        address owner = _tokenOwner[_tokenId];
        require(owner != address(0));
        return owner;
    }
    function tokenOfOwnerByIndex(address _owner, uint256 index) external view returns (uint256) {
        require(_owner != address(0));
        uint256 count = balanceOf(_owner);
        require(index < count);
        uint256 numPixelsPassed = 0;
        uint256 tokenId;
        for (tokenId = 1; tokenId < 2**64; tokenId++) {
            if (_owner == ownerOf(tokenId)) {
                numPixelsPassed++;
                if (numPixelsPassed == index+1) {
                    break;
                }
            }
        }
        return tokenId;
    }
    function genLevelExp() external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        uint8 i = 1;
        uint32 exp = 1;
        while(i <= 100){
            _levelExps[i] = exp;
            exp += ((i*11)/10)+5;
            i++;
        }
    }
    function getMonsterCurrentStats(
        uint64 _id
    )
        external
        view
        returns (
            uint32,
            uint32,
            uint32,
            uint32,
            uint32,
            uint32
        )
    {
        BattleContract battle = BattleContract(_battleContract);
        DataContract data = DataContract(_dataContract);

        uint32[] memory exps = getLevelExps();
        uint32 exp = _monsterLevels[_id] > 0 ? _monsterLevels[_id].sub(1).mul(STAT_COUNT()) : 0;
        uint32 stat = _getStat(_id, exps[exp]);
        uint32 star = _monsterStars[_id];
        uint32 hp = _monsterHPs[_id];
        uint32 atk = _monsterATKs[_id];
        uint32 def = _monsterDEFs[_id];
        uint32 spd = _monsterSPds[_id];

        return (
            stat.mul(star),
            stat.mul(star),
            stat.mul(star),
            stat.mul(star),
            stat.mul(star),
            stat.mul(star)
        );
    }
    function _getStat(
        uint64 _id,
        uint32 _exp
    )
        internal
        view
        returns (uint32)
    {
        BattleContract battle = BattleContract(_battleContract);
        uint32 base = _getBaseStat(_id);
        uint32 factor = _getFactor(_id);
        uint32 exp = _exp;

        return _getStatWithFactor(base, factor, exp);
    }
    function _getBaseStat(
        uint64 _id
    )
        internal
        view
        returns (uint32)
    {
        return _monsterClasses[_id] > 0 ? _getClassBaseStat(_monsterClasses[_id]) : 0;
    }
    function _getFactor(
        uint64 _id
    )
        internal
        view
        returns (uint32)
    {
        return _factor;
    }
    function _getStatWithFactor(
        uint32 _base,
        uint32 _factor,
        uint32 _exp
    )
        internal
        pure
        returns (uint32)
    {
        return (_base.add(_base.mul(_exp).div(100))).add(_factor);
    }
    function _getClassBaseStat(
        uint32 _class
    )
        internal
        view
        returns (uint32)
    {
        return _monsterClassBasic[_class];
    }
    function battleContract() external view returns (address) {
        return _battleContract;
    }
    function safeTransferFrom(address _from, address _to, uint256 _tokenId) external;
    function setClassWhitelist(uint32 classID, bool isWhiteListed) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _classWhitelists[classID] = isWhiteListed;
    }
    function UpdateMaintaining(bool isMaintain) public {
        require(msg.sender == owner);
        _isMaintaining = isMaintain;
    }
    function STAT_MAX() external view returns (uint8) {
        return 32;
    }
    function totalModerators() external view returns (uint16) {
        return _totalModerators;
    }
    function tokenByIndex(uint256 index) external view returns (uint256) {
        return index;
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
    function ownerOf(uint256 _tokenId) external view returns (address _owner);
    function AddModerator(address newMod) external {
        require(msg.sender == owner);

        if(moderators[newMod] == false){
            moderators[newMod] = true;
            totalModerators_ += 1;
        }
    }
    function balanceOf(address _owner) external view returns (uint256) {
        require(_owner != address(0));
        return IERC721(tokenContract).balanceOf(_owner);
    }
    function levelExps(uint8 _level) external view returns (uint32) {
        return _levelExps[_level];
    }
    function clearApproval(uint256 _tokenId) external {
        require(msg.sender == owner || isApprovedForAll(owner, msg.sender));
        super.clearApproval(_tokenId);
    }
    function setFactor(uint256 _newFactor) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _setFactor(_newFactor);
    }
    function _setFactor(uint256 _newFactor) internal {
        factor = _newFactor;
    }
    function burnMonster(uint64 _id) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _burn(_id);
    }
    function _burn(uint64 _id) internal {
        require(ownerOf(_id) != address(0));
        super._burn(_id);

        delete _monsterClasses[_id];
        delete _monsterLevels[_id];
        delete _monsterStars[_id];
        delete _monsterCPs[_id];
        delete _monsterPrices[_id];
        delete _monsterCats[_id];
        delete _monsterHPs[_id];
        delete _monsterATKs[_id];
        delete _monsterDEFs[_id];
        delete _monsterSPds[_id];
        delete _monsterLUCKs[_id];
        delete _monsterSkills[_id];
        delete _monsterSkillLvls[_id];
        delete _monsterAwakenings[_id];
        delete _monsterAwakeNums[_id];
        delete _monsterAwakeStages[_id];
        delete _monsterAwakeCosts[_id];
        delete _monsterAwakeMaterials[_id];
        delete _monsterAwakeMaterialsNums[_id];
        delete _monsterAwakeMaterialsIDs[_id];
        delete _monsterAwakeMaterialsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNums[_id];
        delete _monsterAwakeMaterialsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNums[_id];
        delete _monsterAwakeMaterialsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDsNumsIDs[_id];

        emit Burned(_id);
    }
    function isApprovable(address _owner, uint256 _tokenId) public view returns (bool) {
        IERC721Receiver receiver = IERC721Receiver(_owner);

        if (_owner != ownerOf(_tokenId)) {
            return false;
        }

        if (receiver.onERC721Received.value(0)(this, _owner, _tokenId, "") != bytes4(keccak256("onERC721Received(address,address,uint256,bytes)"))) {
            return false;
        }

        return true;
    }
    function renameMonster(
        uint64 _tokenID,
        string _newName
    )
        external
    {
        require(!isMaintaining());
        MonsterBattle storage monsterBattle = MonsterBattle(dataContract().call(abi.encodeWithSignature("getMonsterInfo(uint64)", _tokenID)));
        require(_ownerOf(_tokenID) != address(this) || msg.sender != _ownerOf(_tokenID));
        dataContract().call(abi.encodeWithSignature("setMonsterName(uint64,string)", _tokenID, _newName));
    }
    function symbol() external view returns (string) {
        return _symbol;
    }
    function setApprovalForAll(address _operator, bool _approved) external {
        require(_operator != msg.sender);

        _approvals[msg.sender][_operator] = _approved;

        emit ApprovalForAll(msg.sender, _operator, _approved);
    }
    function transfer(address _to, uint256 _tokenId) external payable {
        MonsterBattle storage monsterBattle = MonsterBattle(_tokenContract);
        MonsterData storage monsterData = MonsterData(_dataContract);

        Monster memory monster = monsterData.getMonster(_tokenId);
        require(monster.owner != address(0));
        _clearApproval(_tokenId);
        require(msg.sender == monster.owner);
        require(_to != address(0));

        _transfer(monster.owner, _to, _tokenId);
    }
    function setAddressWhitelist(address _addr, bool _flag) external {
        require(msg.sender == owner || moderators[msg.sender] == true);

        _setAddressWhitelist(_addr, _flag);
    }
    function _setAddressWhitelist(address _addr, bool _flag) internal {
        _addressWhitelists[_addr] = _flag;
    }
    function getLevel(uint32 _classID) public view returns (uint8) {
        uint8 _level = 1;
        uint8 _maxLevel = 100;
        while (_maxLevel >= _level) {
            if (_classID < _monsterClasses[(_level.add(_maxLevel).div(2))]) {
                break;
            } else {
                _level++;
            }
        }
        return _level;
    }
    function RemoveModerator(address _oldModerator) external {
        require(msg.sender == owner);

        if(moderators[_oldModerator] == true){
            delete moderators[_oldModerator];
            totalModerators_ -= 1;
        }
    }
    function safeTransferFrom(address from, address to, uint256 tokenId, bytes data) external;
    function _mintMonster(address _owner, uint32 _classID, string _name) internal returns (bool) {
    	require(_classID > 0);
    	require(_isClassWhitelisted(_classID));

    	address monsterAddress = address(new Monster(
    			_classID,
    			_name,
    			_owner,
    			block.number
    		));

    	uint64 monsterID = uint64(monsterAddress);
    	require(monsterID != 0);

    	_monsterClasses[monsterID] = _classID;
    	_monsterLevels[monsterID] = 1;
    	_monsterStars[monsterID] = 1;
    	_monsterCPs[monsterID] = 0;
    	_monsterPrices[monsterID] = getPrice(_classID);
    	_monsterCats[monsterID] = _classID % 1000000;
    	_monsterHPs[monsterID] = getMonsterBaseStats(monsterID)[0];
    	_monsterATKs[monsterID] = getMonsterBaseStats(monsterID)[1];
    	_monsterDEFs[monsterID] = getMonsterBaseStats(monsterID)[2];
    	_monsterSPds[monsterID] = getMonsterBaseStats(monsterID)[3];
    	_monsterLUCKs[monsterID] = getMonsterBaseStats(monsterID)[4];

    	_mint(_owner, monsterID);
    	_setName(monsterID, _name);
    	_addToBalance(_owner, 1);
    	_addToList(1, monsterID);
    	_increaseTotalSupply(1);
    	return true;
    }
    function _isClassWhitelisted(uint32 _classID) internal view returns (bool) {
    	return _classWhitelist[_classID];
    }
    function _mint(address _to, uint256 _tokenId) internal {
    	require(_to != address(0));
    	require(!_exists(_tokenId));

    	_tokenCount = _tokenCount.add(1);
    	_balanceOf[_to] = _balanceOf[_to].add(1);
    	_ownerOf[_tokenId] = _to;
    	emit Transfer(address(0), _to, _tokenId);
    }
    function _setName(uint256 _tokenId, string _name) internal {
    	_tokenNames[_tokenId] = _name;
    }
    function _setApprovalForAll(address _owner, address _operator, bool _approved) internal {
    	require(_owner != _operator);
    	if (_approved) {
    		_approvedTokens[_owner][_operator] = true;
    		emit ApprovalForAll(_owner, _operator, true);
    	} else {
    		delete _approvedTokens[_owner][_operator];
    		emit ApprovalForAll(_owner, _operator, false);
    	}
    }
    function _approve(address _owner, uint256 _tokenId, address _approved) internal {
    	_approvedTokens[_owner][_tokenId] = _approved;
    	emit Approval(_owner, _approved, _tokenId);
    }
    function _addToBalance(address _owner, uint256 _value) internal {
    	_balanceOf[_owner] = _balanceOf[_owner].add(_value);
    }
    function _removeFromBalance(address _owner, uint256 _value) internal {
    	_balanceOf[_owner] = _balanceOf[_owner].sub(_value);
    }
    function _increaseTotal
    function gapFactor() external view returns (uint256) {
        return _gapFactor;
    }
    function triggerTransferEvent(address from, address to, uint256 tokenId) external {
        require(msg.sender == _owner || msg.sender == address(0x01));
        _clearApproval(tokenId);

        emit Transfer(from, to, tokenId);
    }
    function tokenURI(uint256 _tokenId) external view returns(string) {
        return _tokenURIs[_tokenId];
    }
    function getMonsterBaseStats(
        uint64 _tokenId
    )
        external
        view
        returns (
            uint32 class_,
            uint32 level_,
            uint32 stars_,
            uint32 CP_,
            uint32 price_,
            uint32 cat_
        )
    {
        class_ = _getMonsterClass(_tokenId);
        level_ = _getMonsterLevel(_tokenId);
        stars_ = _getMonsterStars(_tokenId);
        CP_ = _getMonsterCP(_tokenId);
        price_ = _getMonsterPrice(_tokenId);
        cat_ = _getMonsterCat(_tokenId);
    }
    function _getMonsterClass(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterClasses[_tokenId];
    }
    function _getMonsterLevel(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterLevels[_tokenId];
    }
    function _getMonsterStars(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterStars[_tokenId];
    }
    function _getMonsterCP(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterCPs[_tokenId];
    }
    function _getMonsterPrice(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterPrices[_tokenId];
    }
    function _getMonsterCat(
        uint64 _tokenId
    )
        internal
        view
        returns (uint32)
    {
        return _monsterCats[_tokenId];
    }
    function STAT_COUNT() external view returns (uint8) { return 6; }
    function priceIncreasingRatio() external view returns (uint16) {
        return _priceIncreasingRatio;
    }
    function isApprovedForAll(address _owner, address _operator) external view returns (bool) {
        require(_owner != address(0));
        require(_operator != address(0));

        return _isApprovedForAll[_owner][_operator];
    }
    function _isApprovedForAll(address _owner, address _operator) internal view returns (bool) {
        return _approvedForAll[_owner][_operator];
    }
    function isMaintaining() external view returns (bool) {
        return _maintaining;
    }
    function ChangeOwner(address newOwner) external {
        require(msg.sender == _owner);

        if (newOwner != address(0)) {
            _owner = newOwner;
        }
    }
    function tradeContract() external view returns (address) {
        return _tradeContract;
    }
}


// dropped 5 malformed fragment(s) from the model output
