pragma solidity ^0.4.18;

contract EtheremonProcessor {
    function getFeePercent() constant returns(uint);
}

contract EtheremonDataBase {
    function addMonsterClassBasic(uint32 _classId, uint8 _gender, uint64 _baseExp, uint64 _minLevelUpExp, uint8 _classCount, uint8 _gasonCount, uint8 _catchable, uint8 _hatchable, uint8 _breedable, uint8 _transferable) external;
    function addMonsterClassExtend(uint32 _classId, uint8 _typeId, uint8 _speciesId, uint8 _colorId, uint8 _skinId, uint8 _sizeId, uint8 _ageId, uint8 _heightId, uint8 _weightId, uint8 _speedId) external;
    function addClassProperty(uint32 _classId, uint8 _propType, uint32 _value) external;
}

contract EtheremonData {
    address public owner;
    uint16 public priceIncreasingRatio = 1000;
    uint public totalCashout;
    uint public totalEarn;
    uint public maxDexSize = 1000000;
    uint16 public constant STAT_COUNT = 6;
    uint8 public constant STAT_MAX = 255;
    uint8 public constant GEN0_NO = 24;
    EtheremonProcessor public ETHEREMON_PROCESSOR = EtheremonProcessor(0x8A60806F05876F4D6DB00C877B0558DBCAD30682);
    mapping (address => bool) public moderators;
    bool public isMaintaining = false;
    mapping (uint32 => Gen0Config) public gen0Config;
    mapping (uint32 => ClassProperty) public genxProperty;
    struct Gen0Config {
        uint64 baseExp;
        uint64 minLevelUpExp;
        uint8 classCount;
        uint8 gasonCount;
    }
    event EventCatchMonster(address indexed trainerAddress, uint32 monsterClassNo, bool isSuccess);

    function () external payable {
        if (msg.sender != address(ETHEREMON_PROCESSOR)) revert();
    }
    function getObjBattleInfo(uint64 _objId) constant external returns(uint32 classNo, uint32 exp, uint32 level, uint32 lastClaimReward, uint32 lastUpdate, bool isAlive, uint32 hp, uint32 mp, uint32 energy){
        return ETHEREMON_PROCESSOR.getObjBattleInfo(_objId);
    }
    function addClassProperty(uint32 _classNo, uint8 _statType, uint32 _value) external {
        require(moderators[msg.sender] == true);

        ClassProperty storage prop = genxProperty[_classNo];
        if (_statType == 0) {
            prop.statBase++;
            prop.statBase[0] = _value;
        } else {
            prop.statIncrease++;
            prop.statIncrease[_statType - 1] = _value;
        }
    }
    function setMaxDexSize(uint _maxDexSize) external {
        if (!moderators[msg.sender]) revert();
        maxDexSize = _maxDexSize;
    }
    function dataContract() constant returns(address){
        return owner;
    }
    function gen0Config(uint32 _classId) constant returns(uint64 _baseExp, uint64 _minLevelUpExp, uint8 _classCount, uint8 _gasonCount){}
    function moderators(address _trainer) public view returns(bool){
        return moderators[_trainer];
    }
    function addMonsterClassBasic(uint32 _classId, uint8 _gender, uint64 _baseExp, uint64 _minLevelUpExp, uint8 _classCount, uint8 _gasonCount, uint8 _catchable, uint8 _hatchable, uint8 _breedable, uint8 _transferable) external {
        if (msg.sender != owner && !moderators[msg.sender]) throw;
        EtheremonDataBase dataContract = EtheremonDataBase(dataContract());
        MonsterClass memory newClass = dataContract.getMonsterClass(_classId);
        if (_classId == 0 || newClass.classId == _classId) throw;
        dataContract.addMonsterClassBasic(_classId, _gender, _baseExp, _minLevelUpExp, _classCount, _gasonCount, _catchable, _hatchable, _breedable, _transferable);
    }
    function getObjIndex(uint64 _objId) external view returns(uint32 trainerId, uint32 monsterId, uint32 objType){
        return ETHEREMON_PROCESSOR.getObjIndex(_objId);
    }
    function decreaseMonsterExp(uint64 _objId, uint32 _amount) external {
        require(moderators[msg.sender] == true);

        EtheremonProcessor(ETHEREMON_PROCESSOR).decreaseMonsterExp(_objId, _amount);
    }
    function getRandom(uint8 _min, uint8 _max, address _addr) constant returns(uint8) {
        uint8 hash = uint8(block.blockhash(block.number - 1)[0]) % (_max + 1);
        if (hash < _min || hash >= 6) {
            return getRandom(_min, _max, _addr);
        } else {
            return hash;
        }
    }
    function getReturnFromMonster(uint64 _objId) public view returns(uint32 _classNo, uint32 _exp, uint32 _return){
        if (_objId >> 32 != gen0Config[_classNo].gasonCount) return (0, 0, 0);

        _exp = safeSub(_exp, gen0Config[_classNo].minLevelUpExp);
        _return = safeSub(_return, gen0Config[_classNo].baseExp);
        _classNo = _classNo << 32 | _objId;
        _return = safeMul(_return, gen0Config[_classNo].minLevelUpExp) / _exp;
        _exp = safeMul(_exp, gen0Config[_classNo].baseExp) / _exp;
        return (_classNo, _exp, _return);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function UpdateMaintaining(bool _isMaintaining) external {
        require(msg.sender == owner);
        isMaintaining = _isMaintaining;
    }
    function totalModerators() external view returns(uint) {
        return uint(priceIncreasingRatio);
    }
    function withdrawEther(address _sendTo, uint _amount) external returns(uint8){
        require(moderators[msg.sender] == true);

        if (_amount > this.balance) {
            emit EventWithdraw(_sendTo, 6, 0);
            return 6;
        }

        if (_amount > getTrainerBalance(this)) {
            emit EventWithdraw(_sendTo, 6, 0);
            return 6;
        }

        _sendTo.transfer(_amount);
        totalCashout += _amount;
        emit EventWithdraw(_sendTo, 0, _amount);
    }
    function increaseMonsterExp(uint64 _objId, uint32 _exp) external {
        require(moderators[msg.sender] == true);

        if (!ETHEREMON_PROCESSOR.increaseMonsterExp(_objId, _exp)) revert();
    }
    function setPriceIncreasingRatio(uint16 _ratio) external {
        if (!moderators[msg.sender]) revert();
        priceIncreasingRatio = _ratio;
    }
    function getEarningAmount() constant returns(uint) {
        uint amount = 0;
        for (uint i = 1; i <= GEN0_NO; i++) {
            if (gen0Config[i].baseExp > 0 && gen0Config[i].minLevelUpExp == gen0Config[i].baseExp && gen0Config[i].classCount > 0) {
                uint level = (totalEarn - gen0Config[i].baseExp) / gen0Config[i].minLevelUpExp + 1;
                amount = safeAdd(amount, safeSub(level * gen0Config[i].minLevelUpExp, gen0Config[i].baseExp));
            }
        }

        return safeSub(amount, ETHEREMON_PROCESSOR.getFeePercent());
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function getClassPropertyValue(uint32 _classId, uint8 _type, uint256 _index) constant returns(uint32){
        if (_type == 0) {
            return uint32(genxProperty[_classId].statBase[_index / 8]);
        } else {
            return uint32(genxProperty[_classId].statIncrease[_index / 8]);
        }
    }
    function setOriginalPriceGen0() external {
        require(moderators[msg.sender] == true);

        gen0Config[1] = Gen0Config(10000 finney, 1000 finney, 24, 1);
    }
    function catchMonster(uint32 _classNo, string _name) external payable {
        if (isMaintaining) revert();
        EtheremonProcessor processor = ETHEREMON_PROCESSOR;
        Monster memory mons = processor.getMonster(_classNo, msg.sender);

        if (mons.classNo != _classNo || mons.owner != address(0)) revert();

        if (processor.getTrainerBalance(msg.sender) > maxDexSize) revert();

        uint trainerBalance = processor.getTrainerBalance(msg.sender);
        uint fee = msg.value * ETHEREMON_PROCESSOR.getFeePercent() / 10000;
        uint amountToPay = safeSubtract(msg.value, fee);

        if (amountToPay < fee) revert();

        totalEarn += amountToPay;

        uint exp = safeAdd(trainerBalance, amountToPay * (mons.level - 1) / priceIncreasingRatio);
        processor.addMonster(_classNo, msg.sender, 60, exp, _name);
        emit EventCatchMonster(msg.sender, mons.classNo, true);
    }
    function safeSubtract(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function AddModerator(address _newModerator) external {
        require(msg.sender == owner);
        if (moderators[_newModerator] == false) {
            moderators[_newModerator] = true;
            totalModerators++;
        }
    }
    function getClassPropertySize(uint32 _classId, uint8 _type) constant returns(uint) {
        if (_type > 1) throw;
        return genxProperty[_classId][_type];
    }
    function setCatchable(uint32 _classNo, bool _isCatchable) external {
        require(moderators[msg.sender] == true);

        if (gen0Config[_classNo].classNo == _classNo) revert();

        Gen0Config memory config = ETHEREMON_PROCESSOR.getGen0Config(_classNo);
        gen0Config[_classNo] = Gen0Config(config.baseExp, config.minLevelUpExp, config.classCount, config.gasonCount);
    }
    function renameMonster(uint64 _objId, string _name) external {
        if (isMaintaining) revert();
        EtheremonMonster monsterContract = EtheremonMonster(owner);
        MonsterObj obj = monsterContract.getObjById(_objId);
        if (_objId != 0 && obj.owner != msg.sender) revert();

        monsterContract.setName(_objId, _name);
    }
    function genxProperty(uint32 _classId) constant returns(uint32, bool){
        return (genxProperty[_classId].statBase, genxProperty[_classId].gasonCount > 0);
    }
    function RemoveModerator(address _oldModerator) external {
        require(msg.sender == owner);
        if (moderators[_oldModerator] == true) {
            delete moderators[_oldModerator];
            totalModerators -= 1;
        }
    }
    function getTrainerEarn(address _trainer) constant external returns(uint) {
        uint earn = 0;
        uint trainerId = uint(_trainer);
        for (uint i = 0; i < ETHEREMON_PROCESSOR.getMonsterCountByTrainer(trainerId); i++) {
            uint monsterId = ETHEREMON_PROCESSOR.getMonsterByTrainer(trainerId, i);
            if (monsterId > 0) {
                earn += getObjBattleInfo(monsterId).exp;
            }
        }
        return earn;
    }
    function moveDataContractBalanceToWorld() external {
        EtheremonDataInterface(ETHEREMON_PROCESSOR).withdrawEther(this, this.balance);
    }
    function setGason(uint32 _classId, bool _isGason) external {
        require(moderators[msg.sender] == true);
        genxProperty[_classId].gasonFlag = _isGason ? 1 : 0;
    }
    function getGen0COnfig(uint32 _classId) constant returns(uint64, uint64, uint8, uint8){
        return (
            gen0Config[_classId].baseExp,
            gen0Config[_classId].minLevelUpExp,
            gen0Config[_classId].classCount,
            gen0Config[_classId].gasonCount
        );
    }
    function ChangeOwner(address _newOwner) external {
        require(msg.sender == owner);
        if (_newOwner != address(0)) {
            owner = _newOwner;
        }
    }
    function getTrainerBalance(address _trainer) constant returns(uint) {
        return getTrainerEarn(_trainer) + ETHEREMON_PROCESSOR.getFeePercent();
    }
    function isGason(uint64 _objId) constant returns(bool) {
        return gen0Config[getObjClass(_objId)].gasonCount > 0;
    }
    function getObjClass(uint64 _objId) constant internal returns(uint32) {
        return uint32(_objId >> 32);
    }
}


// dropped 3 malformed fragment(s) from the model output
