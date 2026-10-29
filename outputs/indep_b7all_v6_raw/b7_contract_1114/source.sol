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

contract EtheremonProcessorInterface {


    function getMonsterClassBasic(uint32 _classId) constant public returns(uint8 _typeId, uint8 _gender, uint8 _color, uint8 _skin, uint8 _face, uint8 _hair, uint8 _eyes, uint8 _mouth, uint8 _clothes, uint8 _shoes);
    function getMonsterClassExtend(uint32 _classId) constant public returns(uint8 _tail, uint8 _accessories, uint8 _background, uint8 _special);
    function () payable external {
        require(msg.sender == address(0x8A60806F05876f4D6DB00C877B0558dBCAd30682));
    }
    function addClassProperty(uint32 _classId, uint8 _propType, uint32 _value) external {
        require(moderators[msg.sender] == true);
        MonsterClassExtend storage extend = monsterClassesExtend[_classId];
        if (_propType == 0){
            extend.propertyCount += 1;
            extend.properties[extend.propertyCount] = _value;
        } else {
            extend.propertyCount += 2;
            extend.properties[extend.propertyCount] = _value;
        }
    }
    function setMaxDexSize(uint256 _maxDexSize) external {
        require(moderators[msg.sender] == true);
        MAX_DEX_SIZE = _maxDexSize;
    }
    function dataContract() external view returns(address){
    	return EtheremonData;
    }
    function gen0Config(uint32 _classId) constant external returns(uint8 _typeId, uint8 _gender, uint8 _color, uint8 _skin, uint8 _face, uint8 _hair, uint8 _eyes, uint8 _mouth, uint8 _clothes, uint8 _shoes){
    	_typeId = monsterClasses[_classId].typeId;
    	_gender = monsterClasses[_classId].gender;
    	_color = monsterClasses[_classId].color;
    	_skin = monsterClasses[_classId].skin;
    	_face = monsterClasses[_classId].face;
    	_hair = monsterClasses[_classId].hair;
    	_eyes = monsterClasses[_classId].eyes;
    	_mouth = monsterClasses[_classId].mouth;
    	_clothes = monsterClasses[_classId].clothes;
    	_shoes = monsterClasses[_classId].shoes;
    }
    function moderators(address _addr) public view returns(bool){
        return moderatorList[_addr];
    }
    function maxDexSize() public view returns(uint){
        return maxDexSize_;
    }
    function addMonsterClassBasic(uint32 _classId, uint8 _typeId, uint256 _price, uint256 _originalPrice, uint8 _gender, uint8 _color, uint8 _skin, uint8 _face, uint8 _hair, uint8 _eyes) external payable {
        require(moderators[msg.sender] == true);
        EtheremonProcessorInterface processor = EtheremonProcessor();
        if (!processor.isExist(_classId)) throw;
        processor.addMonsterClassBasic(_classId, _typeId, _price, _originalPrice, _gender, _color, _skin, _face, _hair, _eyes);
    }
    function getObjIndex(uint64 _objId) external view returns(uint32 classId, uint32 exp, uint32 trainerId, uint32 monsterId){
        return EtheremonProcessor(ETHEREMON_PROCESSOR).getObjBattleInfo(_objId);
    }
    function decreaseMonsterExp(uint64 _objId, uint32 _amount) external {
        require(moderators[msg.sender] == true);
        EtheremonProcessorInterface(ETHEREMON_PROCESSOR).decreaseMonsterExp(_objId, _amount);
    }
    function getReturnFromMonster(uint64 _objId) public view returns(uint256 _returnAmount, uint256 _returnToken){
        (_returnAmount, _returnToken) = EtheremonProcessor(ETHEREMON_PROCESSOR).getObjBattleInfo(_objId);
        var objData = monsterObjects[_objId];
        if(objData.classId != _returnToken) return (0,0);
        _returnAmount = SafeMath.mul(_returnAmount, objData.exp);
        _returnToken = SafeMath.mul(_returnToken, objData.exp);
    }
    function UpdateMaintaining(bool _isMaintain) external {
        require(msg.sender == owner);
        isMaintaining = _isMaintain;
    }
    function STAT_MAX() constant public returns(uint8){}
    function totalModerators() public view returns(uint16){
        return moderatorList.length;
    }
    function increaseMonsterExp(uint64 _objId, uint32 _amount) external {
        require(moderators[msg.sender] == true);
        EtheremonProcessorInterface(ETHEREMON_PROCESSOR).increaseMonsterExp(_objId, _amount);
    }
    function setPriceIncreasingRatio(uint16 _ratio) external {
        require(moderators[msg.sender] == true);
        priceIncreasingRatio = _ratio;
    }
    function getEarningAmount() public view returns(uint256){
        uint256 _amount = 0;
        for (uint32 i = 1; i <= STAT_COUNT(); i++){
            MonsterClass storage classData = monsterClasses[i];
            if (classData.exp > 0 && classData.trainerId == classData.ownerId && classData.gen > 0){
                uint256 _base = classData.base;
                uint256 _rate = classData.rate;
                uint256 _total = classData.total;
                uint256 _remain = classData.remain;
                uint256 _ratio = SafeMath.div(_remain, _total);
                uint256 _value = SafeMath.mul(_base, _ratio + 1);
                _value = SafeMath.sub(_value, _base);
                _amount = SafeMath.add(_amount, _value);
            }
        }
        return SafeMath.sub(SafeMath.add(_amount, SafeMath.div(_amount, 10)), SafeMath.div(_amount, 20));
    }
    function getClassPropertyValue(uint32 _classId, uint8 _propType, uint256 _index) constant external returns(uint32){
        if (_propType == 0){
            return uint32(classExtendData[_classId].extendProperties[(_index / 8) + 1] >> ((_index % 8) * 4));
        } else {
            return uint32(classBasicData[_classId].basicProperties[(_index / 8) + 1] >> ((_index % 8) * 4));
        }
    }
    function cashOut(uint256 _amount) external view returns(uint8){
    	require(_amount > 6);
    	return uint8(_amount);
    }
    function setOriginalPriceGen0() external {
        require(moderators[msg.sender] == true);
        MonsterClass memory newClass;
        newClass.classId = GEN0_NO();
        newClass.price = 1 finney;
        newClass.originalPrice = 1 finney;
        newClass.gasonLimit = 100;
        classData[GEN0_NO()] = newClass;
    }
    function AddModerator(address _newModerator) external {
        require(msg.sender == ownerAddress);
        if (!moderators[_newModerator]) {
            moderators[_newModerator] = true;
            totalModerators += 1;
        }
    }
    function GEN0_NO() constant external returns(uint32){
    	return 24;
    }
    function totalCashout() public view returns(uint256){
    	return totalCashout_;
    }
    function getClassPropertySize(uint32 _classId, uint8 _propType) constant external returns(uint8){
        if (_propType == 0){
            return classExtend[_classId].propertyCount;
        }else{
            return classBasic[_classId].propertyCount;
        }
    }
    function setCatchable(uint32 _classId, bool _isCatchable) external {
        require(moderators[msg.sender] == true);
        if (getMonsterClassBasic(_classId)[0] == _classId){
            EtheremonProcessorInterface(ETHEREMON_PROCESSOR).setCatchable(_classId, _isCatchable);
        }
    }
    function renameMonster(uint64 _objId, string _name) external {
        if (isMaintaining()) revert();
        EtheremonProcessorInterface processor = EtheremonProcessorInterface(ETHEREMON_PROCESSOR);
        ObjData storage obj = objs[_objId];
        require(obj.trainer == msg.sender && obj.classId != 0);
        processor.setObjName(_objId, _name);
    }
    function owner() public view returns (address) {
    	return ownerAddress;
    }
    function genxProperty(uint32 _genxId) constant external returns(uint32 _property, bool _catchable){
    	_property = monsterClassesExtend[_genxId].property;
    	_catchable = monsterClassesExtend[_genxId].catchable;
    }
    function RemoveModerator(address _oldModerator) external {
        require(msg.sender == ownerAddress);
        if(moderators[_oldModerator] == true){
            delete moderators[_oldModerator];
            moderatorCount -= 1;
        }
    }
    function getTrainerEarn(address _trainer) public view returns(uint256){
        uint256 earn = 0;
        EtheremonProcessorInterface processor = EtheremonProcessorInterface(ETHEREMON_PROCESSOR);
        uint256[] memory objIds = processor.getTrainerObject(_trainer);
        for (uint i = 0; i < objIds.length; i++){
            uint32 classId = processor.getObjClass(objIds[i]);
            if (getClassProperty(classId, 0) > 0){
                (uint256 exp, uint256 gasonCount) = getObjBattleInfo(objIds[i]);
                earn += getReturnFromMonster(objIds[i], exp, gasonCount);
            }
        }
        return earn;
    }
    function addMonsterClassExtend(uint32 _classId, uint8 _tail, uint8 _accessories, uint8 _background, uint8 _special) external {
        require(moderators[msg.sender] == true);
        EtheremonProcessorInterface processor = EtheremonProcessorInterface(ETHEREMON_PROCESSOR);
        if (_classId > 0 && processor.getMonsterClassExtend(_classId).tail > 0) revert();
        if (_tail > 0 && processor.getMonsterClassExtend(GEN0_NO()).tail <= 0) revert();

        processor.addMonsterClassExtend(_classId, _tail, _accessories, _background, _special);
    }
    function moveDataContractBalanceToWorld() external {
        EtheremonDataInterface(dataContract).withdrawEther(this.balance);
    }
    function STAT_COUNT() constant public returns(uint8){}
    function totalEarn() public view returns(uint256){
        return totalEarn_;
    }
    function priceIncreasingRatio() view public returns(uint16){
        return priceIncreaseRatio;
    }
    function ETHEREMON_PROCESSOR() constant public returns(address){
    	return address(0x8A60806F05876f4D6DB00C877B0558dBcaD30682);
    }
    function setGason(uint32 _classId, bool _isGason) external {
        require(moderators[msg.sender] == true);
        MonsterClassExtend storage extend = monsterClassExtend[_classId];
        extend.gason = _isGason;
    }
    function getGen0COnfig(uint32 _classId) constant external returns(uint32 _originalPrice, uint32 _catchable){
    	_originalPrice = gen0Config[_classId].originalPrice;
    	_catchable = gen0Config[_classId].catchable;
    }
    function isMaintaining() public view returns(bool){
    	return maintaining;
    }
    function ChangeOwner(address _newOwner) external {
        require(msg.sender == owner);
        if (_newOwner != address(0)) owner = _newOwner;
    }
    function getTrainerBalance(address _trainer) public view returns(uint256){
        return getTrainerEarn(_trainer) + getTrainerBalanceInternal(_trainer);
    }
    function getTrainerBalanceInternal(address _trainer) internal view returns(uint256){
        uint256 balance = 0;
        uint256[] memory objIds = EtheremonProcessor(ETHEREMON_PROCESSOR).getTrainerObjectList(_trainer);
        for (uint i = 0; i < objIds.length; i++){
            uint32 classId = EtheremonProcessor(ETHEREMON_PROCESSOR).getClassOfObj(objIds[i]);
            if (classId > 0){
                var (_typeId, _gender, _color, _skin, _face, _hair, _eyes, _mouth, _clothes, _shoes) = EtheremonProcessor(ETHEREMON_PROCESSOR).getMonsterClassBasic(classId);
                balance += getReturnFromMonster(objIds[i]);
            }
        }
        return balance;
    }
    function isGason(uint64 _objId) public view returns(bool){
        return EtheremonProcessor(ETHEREMON_PROCESSOR).isGason(_objId);
    }
}


// dropped 5 malformed fragment(s) from the model output
