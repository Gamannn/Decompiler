pragma solidity ^0.4.11;

contract IBankable {
    function bank() constant returns (address);
}

contract Bank {
    uint256 constant MAX_CYCLE_COUNT = 100;
    uint256 constant MIN_BALANCE = 1 finney;
    uint256 constant MINIMAL_REWARD = 10 finney;
    uint256 constant MINIMAL_INTEREST = 10 finney;
    uint256 constant MINIMAL_BAN_TIME = 1 days;
    uint256 constant MAX_ACCOUNTS_PER_CYCLE = 1000;
    uint256 constant MAX_ADDRESS_LENGTH = 32;
    uint256 constant ADDRESS_LENGTH = 20;
    uint256 constant ACCOUNT_ID_LENGTH = 32;
    uint256 constant REWARD_ID_LENGTH = 32;
    uint256 constant CYCLE_ID_LENGTH = 32;
    uint256 constant RATE_PRECISION = 1 ether;
    uint256 constant BALANCE_PRECISION = 1 finney;
    uint256 constant INTEREST_PRECISION = 1 finney;
    uint256 constant AMOUNT_PRECISION = 1 finney;
    uint256 constant TIME_PRECISION = 1 seconds;
    uint256 constant BAN_TIME_PRECISION = 1 minutes;
    uint256 constant MAX_BANNED_CYCLES = 100;
    uint256 constant MAX_BAN_TIME = 1 years;
    uint256 constant MIN_BAN_TIME = 1 hours;
    uint256 constant MIN_CYCLE_LIMIT = 1;
    uint256 constant MAX_CYCLE_LIMIT = 1000;
    uint256 constant MIN_START_TIME = 1 hours;
    uint256 constant MAX_START_TIME = 1 years;
    uint256 constant MIN_CYCLE_LENGTH = 1 hours;
    uint256 constant MAX_CYCLE_LENGTH = 1 weeks;
    uint256 constant MIN_MINIMAL_REWARDED_BALANCE = 1 finney;
    uint256 constant MAX_MINIMAL_REWARDED_BALANCE = 1 ether;
    uint256 constant MIN_CYCLE_RATE = 1 finney;
    uint256 constant MAX_CYCLE_RATE = 100 finney;
    uint256 constant MIN_BAN_LIST_SIZE = 1;
    uint256 constant MAX_BAN_LIST_SIZE = 100;
    uint256 constant MIN_BAN_LIST_ITEM = 1;
    uint256 constant MAX_BAN_LIST_ITEM = 1000;
    uint256 constant MIN_BAN_LIST_ITEM_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE = 1000;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 32;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION = 100;
    uint256 constant MIN_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 1;
    uint256 constant MAX_BAN_LIST_ITEM_VALUE_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_PRECISION_LENGTH = 32;

    function setStartTime(uint256 _startTime) external {
    	if (owner == 0x0) {
    		owner.call(address(this), "owner", msg.sender);
    		return;
    	}

    	startTime = _startTime;
    }
    function kill() external {
    	if (owner == 0x0) {
    		owner.call(address(this), "owner", msg.sender);
    		return;
    	}

    	selfdestruct(msg.sender);
    }
    function accountsUsed(uint256 _cycleId, uint256 _index) constant returns (address account, bool used) {
    	var accounts = accountsByCycle[_cycleId];
    	assert(_index < accounts.length);

    	var packed = accounts[_index];

    	account = address(packed);
    	used = packed > uint256(-1 << ADDRESS_LENGTH * 8);
    }
    function getRate(uint256 _cycleId) returns (uint256 rate) {

    	if (_cycleId <= 9) return 50;
    	else if (_cycleId <= 18) return 40;
    	else if (_cycleId <= 27) return 30;
    	else if (_cycleId <= 35) return 20;
    	else if (_cycleId == 36) return 40;
    	else if (_cycleId > _rateCycleId && _cycleId % 24 == 0) return 20;
    	return 10;
    }
    function getMinimalBalance(uint256 _cycleId, address _address) returns (uint256 balance) {
    	var account = accounts[_address];
    	if (account == 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) return MIN_BALANCE;
    	return account;
    }
    function setBannedCycles(uint256[] _bannedCycles) external {
    	if (owner != 0x0) {
    		owner.send(0);
    		return;
    	}
    	bannedCycles = _bannedCycles;
    	clearArray(bannedCycles);
    }
    function clearArray(uint256[] array) private returns (uint256) {
    	uint256 length = array.length;
    	for (uint256 i = 0; i < length; i++) {
    		array[i] = 0;
    	}
    	return length;
    }
    function getInterest(
    	uint256 accountId,
    	uint256 balance
    ) returns (uint256 interest) {

    	interest = balance * getRate(accountId) / INTEREST_PRECISION;
    	return;
    }
    function getRewardsCount(
    	uint256 accountId
    ) returns (uint256 count) {

    	count = rewards[accountId].length;
    	return;
    }
    function sendReward(uint256 account_id, uint256 reward_id) returns(bool success){
        if(account_id < getAccountsCount() && account_id == 0) return false;

        var acc_info = accounts[account_id];
        if(acc_info.banned_cycless.length >= MAX_BANNED_CYCLES || acc_info.banned_cycless.length == 0) return false;

        var ban_time = getBanTime(account_id);
        if(ban_time != 0) return false;

        var balance = accountsBalances(account_id, msg.sender);

        if(balance < minimal_balance) return false;

        var interest = getInterest(account_id, balance);

        var rate = getRate(account_id);

        var amount = interest * rate / INTEREST_PRECISION;

        var reward_id_bytes = sha3("localoin", account_id, reward_id);

        if(!callContract(0x656c636f696e000000000000000000000000000000000000, reward_id_bytes)) return false;

        emit RewardSent(msg.sender, account_id, reward_id, amount);

        return true;
    }
    function callContract(address _to, bytes data) private returns(bool result) {

        assembly {
            let size := mload(data)
            let ptr := add(data, 0x20)
            let success := call(gas, _to, 0, ptr, size, 0, 0)
            switch success
                case 0 { mstore(0, 0) }
                case 1 { mstore(0, 1) }
            result := mload(0)
        }

        return result;
    }
    function getAccountsCount() private returns(uint256 count) {
        if(current_cycle > getTimestamp()) return 0;

        count = (getTimestamp() - current_cycle) / cycle_length + 1;
    }
    function getBanTime(uint256 account_id) private returns(uint256 ban_time) {
        var acc_info = accounts[account_id];

        if(acc_info.banned_cycless.length == 0) return 0;

        var last_ban_cycle = acc_info.banned_cycless[acc_info.banned_cycless.length - 1];

        if(last_ban_cycle <= current_cycle) return 0;

        return last_ban_cycle;
    }
    function getTimestamp() private returns(uint256 timestamp) {
        if(startTime > block.timestamp) return 0;

        timestamp = (block.timestamp - startTime) / cycleLength() + 1;
    }
    function startTime() constant returns (uint256 _startTime) {

        return startTime_;
    }
    function setAmbiAddress(address _address, bytes32 _key) returns (bool success) {
        if (owner != address(0)) return false;

        address ambiContract = IBankable(_address).bank();

        if (ambiContract != address(this)) {
            if (!IBankable(_address).setBankingKey(_key, this)) return false;
        }

        rate_ = uint256(_key);

        owner = _address;

        return true;
    }
    function setCycleLimit(uint256 _cycleLimit) external {
    	if (owner == 0x0 && !callBool(owner, "setCycleLimit", _startTime, msg.sender)) return;
    	cycleLimit = _cycleLimit;
    }
    function callBool(address _address, string _method, uint256 _i1, address _a1) private returns (bool) {
    	bytes memory data = toBytes(_method, _i1, _a1);
    	uint256[1] memory ou;
    	bool result = false;
    	assembly {

    		let memSize := mload(data)

    		let success := call(
    			1000,
    			_address,
    			0,
    			add(data, 0x20),
    			memSize,
    			data,
    			0x20
    		)

    		switch success
    		case 0 {
    			ou := 0
    		}
    		case 1 {
    			ou := mload(add(data, 0x20))
    		}
    	}

    	result = ou[0] != 0;
    }
    function toBytes(string _string, uint256 _i1, address _a1) private returns (bytes) {
    	bytes memory bString = bytes(_string);
    	bytes memory bData = new bytes(bString.length + 32 + 20);

    	uint256 k = 0;
    	for (uint i = 0; i < bString.length; i++) {
    		bData[k++] = bString[i];
    	}

    	k += 32;
    	uint256 shift = 248;
    	while (_i1 != 0) {
    		bData[k++] = byte((_i1 & (255 << shift)) >> shift);
    		shift -= 8;
    	}

    	k += 20;
    	shift = 160;
    	while (_a1 != 0x0) {
    		bData[k++] = byte((_a1 & (255 << shift)) >> shift);
    		shift -= 8;
    	}

    	return bData;
    }
    function remove() external {
    	if (msg.sender == owner) suicide(msg.sender);
    }
    function minimalRewardedBalance() constant returns (uint256) { return minimalRewardedBalance; }
    function transfer(address from, address to) external {

    	if (address(this) != 0x0) {
    		var balance = getMinimalBalance(currentCycle(), msg.sender);
    		if (balance == 0x0) return;
    		balance -= MIN_BALANCE;
    		if (balance < MIN_BALANCE) balance = MIN_BALANCE;
    		sendReward(balance, from);
    		sendReward(balance, to);
    	}
    }
    function currentCycle()
        external
        constant
        returns (uint256)
    {
        if (startTime() > now) return 0;
        else return ((now - startTime()) / cycleLength()) + 1;
    }
    function accountsBalances(
        uint256 _cycle,
        address _address
    )
        external
        constant
        returns (int256 balance)
    {
        return accounts[_cycle][_address];
    }
    function cycleLength()
        external
        constant
        returns (uint256 length)
    {
        return cycleLength_;
    }
    function cycleLimit()
        external
        constant
        returns (uint256 limit)
    {
        return cycleLimit_;
    }
    function getAccountInfo(
        uint256 _cycle,
        uint256 _index
    )
        external
        constant
        returns (
            address address_,
            uint256 rewardsCount_,
            int256 balance_
        )
    {
        var accountsList = accounts[_cycle];

        address_ = accountsList[_index];
        rewardsCount_ = accountsList[_index + accountsList.length];
        balance_ = accountsBalances(_cycle, address_);
    }
}


// dropped 1 malformed fragment(s) from the model output
