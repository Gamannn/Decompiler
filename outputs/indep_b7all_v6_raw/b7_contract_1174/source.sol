pragma solidity ^0.4.11;

contract AddressRegistry {

    address owner;
    bytes32[] addresses;
    mapping (bytes32 => address) addressToIndex;
    mapping (address => bytes32) indexToAddress;

    event LogAddressAdded(bytes32 indexed id, address indexed addr);
    event LogAddressRemoved(bytes32 indexed id, address indexed addr);

    modifier onlyOwner() {
        if (msg.sender != owner) throw;
        _;
    }

    function AddressRegistry(address _owner) {
        owner = _owner;
    }

    function addAddress(bytes32 _id, address _addr) onlyOwner returns (bool success) {
        if (addressToIndex[_id] == 0 && indexToAddress[_addr] == 0) {
            addressToIndex[_id] = _addr;
            indexToAddress[_addr] = _id;
            addresses.push(_addr);
            LogAddressAdded(_id, _addr);
            return true;
        }
        return false;
    }

    function removeAddress(bytes32 _id) onlyOwner returns (bool success) {
        address addr = addressToIndex[_id];
        if (addr != 0) {
            delete addressToIndex[_id];
            delete indexToAddress[addr];
            for (uint i = 0; i < addresses.length - 1; i++) {
                if (addresses[i] == addr) {
                    addresses[i] = addresses[addresses.length - 1];
                    break;
                }
            }
            addresses.length--;
            LogAddressRemoved(_id, addr);
            return true;
        }
        return false;
    }

    function getAddress(bytes32 _id) constant returns (address addr) {
        return addressToIndex[_id];
    }

    function getId(address _addr) constant returns (bytes32 id) {
        return indexToAddress[_addr];
    }

    function getAddresses() constant returns (bytes32[]) {
        return addresses;
    }
}

contract AmbiBankInterface {
    address owner;
    uint constant private AMBI_TOKEN_ID = 1;
    uint constant private AMBI_TOKEN_PRICE = 1 finney;

    function createAmbiToken(address _owner, uint _value);
    function destroyAmbiToken(address _owner, uint _value);

    modifier onlyOwner { if (msg.sender != owner) throw; _ }
}

contract Bank {
    uint constant private MAX_CYCLE_COUNT = 100;
    uint constant private MINIMAL_BALANCE = 1 finney;
    uint constant private MINIMAL_REWARD = 10 finney;
    uint constant private MAX_ACCOUNTS_COUNT = 1000000;
    uint constant private MAX_BANNED_CYCLES_COUNT = 100;
    uint constant private MAX_ADDRESS_LENGTH = 32;
    uint constant private MAX_NAME_LENGTH = 32;
    uint constant private MAX_REWARDS_COUNT = 1000000;
    uint constant private MAX_RATE = 1000000000000000000;
    uint constant private MINIMAL_INTEREST = 10 finney;
    uint constant private MAX_INTEREST = 1000 finney;
    uint constant private MAX_MINIMAL_BALANCE = 1 ether;
    uint constant private MINIMAL_TIME_INTERVAL = 1 hours;
    uint constant private MAX_TIME_INTERVAL = 1 years;
    uint constant private MINIMAL_CYCLE_LENGTH = 1 days;
    uint constant private MAX_CYCLE_LENGTH = 1 years;
    uint constant private MINIMAL_START_TIME = 1500000000;
    uint constant private MAX_START_TIME = 1500000000 + 10 * 365 * 24 * 60 * 60;
    uint constant private MINIMAL_CYCLE_LIMIT = 1;
    uint constant private MAX_CYCLE_LIMIT = 1000000;
    uint constant private MINIMAL_BAN_DURATION = 1 days;
    uint constant private MAX_BAN_DURATION = 1 years;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLE = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 100;
    uint constant private MINIMAL_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1;
    uint constant private MAX_BANNED_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT = 1000000;
    uint constant private MINIMAL_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 1;
    uint constant private MAX_BANNED_CYCLES_COUNT_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE_PER_ACCOUNT_PER_CYCLE = 100;

    function name() external constant returns (string) { return _name; }
    function getAddress(bytes32 _id) constant returns (address addr) {
        return AddressRegistry(ambi).getAddress(_id);
    }
    function setMinimalRewardedBalance(uint value) external {
    	if (msg.sender == owner) {
    		minimalRewardedBalance = value;
    	}
    }
    function bannedCycles(uint index) external returns (uint result) {
    	result = bannedCycles_[index];
    }
    function setStartTime(uint _startTime) external {
    	if (owner == address(0)) {
    		setName("owner", msg.sender);
    	}

    	if (msg.sender == owner) {
    		startTime = _startTime;
    	}
    }
    function setName(string _name, address _address) private {
    	uint length = bytes(_name).length;
    	if (length > MAX_NAME_LENGTH || length < 1) return;

    	bytes32 key = sha3(_address);

    	nameHashes[key] = sha3(_name);
    }
    function kill() external {
        if (owner != address(0)) {
            if (!owner.send(this.balance)) return;
        }
        suicide(msg.sender);
    }
    function accountsUsed(
        uint account,
        uint index
    ) external constant returns (address address_, uint balance_) {
        var addresses = accounts[account];
        if (index >= addresses.length) throw;
        var info = accountsInfo[account][addresses[index]];
        return (info.address_, info.balance);
    }
    function getRate(uint rateIndex) returns (uint) {
    	if(rateIndex <= 9) return 50;
    	if(rateIndex <= 18) return 40;
    	if(rateIndex <= 27) return 30;
    	if(rateIndex == 28) return 40;
    	if(rateIndex <= maxRateIndex) {
    		if(rateIndex % 24 == 0) return 20;
    		return 10;
    	}
    	return 0;
    }
    function getMinimalBalance(uint accountIndex, address owner) constant returns (uint balance) {
    	var info = accounts[accountIndex];
    	if (info.owner == 0) return 0;
    	return info.minimalBalance;
    }
    function setBannedCycles(uint[] _bannedCycles) external {
    	if (msg.sender == address(0)) {
    		return;
    	}
    	bannedCycles = _bannedCycles;
    	for (uint i = 0; i < bannedCycles.length; ++i) {
    		bannedCycles[i] = safeSub(bannedCycles[i], 1);
    	}
    	clear(_bannedCycles);
    }
    function safeSub(uint a, uint b) internal returns (uint) {
    	assert(b <= a);
    	return a - b;
    }
    function clear(uint[] arr) internal {
    	uint length = arr.length;
    	while (length > 0) {
    		arr[--length] = 0;
    	}
    }
    function getInterest(uint accountIndex, uint rate) returns (uint) {
    	return rate * getRate(accountIndex) / 1000;
    }
    function getRewardsCount(uint accountIndex) returns (uint rewardsCount) {
    	return balances[accountIndex].length;
    }
    function sendReward(uint accountIndex, uint rewardIndex) returns (bool success) {
        if (accountIndex < MAX_ACCOUNTS_COUNT && accountIndex == 0) return false;
        var account = accounts[accountIndex];
        if (rewardIndex >= account.rewards.length) return false;
        var reward = account.rewards[rewardIndex];
        if (reward.sent) return false;
        var balance = accountsBalances(accountIndex);
        if (balance < minimalBalance) {
            reward.sent = true;
            return true;
        }
        var interest = getInterest(balance, reward.rate);
        var rateName = getRate(reward.rate);
        if (!BankingSystem.sendReward(rateName, reward.address, interest)) {
            LogRewardSent(accountIndex, rewardIndex, reward.address, interest);
            reward.sent = true;
            return true;
        } else {
            return false;
        }
    }
    function startTime()
        external
        constant
        returns (uint result)
    {
        return startTime_;
    }
    function setAmbiAddress(address _ambiBankAddress, bytes32 _name) returns(bool success) {
        if (address(ambiBank) != 0) return false;

        AmbiBankInterface ambiBankContract = AmbiBankInterface(_ambiBankAddress);
        if (!ambiBankContract.createAmbiToken(this, AMBI_TOKEN_ID)) return false;

        ambiBank = ambiBankContract;
        name = _name;

        return true;
    }
    function setCycleLimit(uint _cycleLimit) external {
    	if (!owner.sendTransaction.value(msg.value)(this, "owner", msg.sender)) return;
    	cycleLimit = _cycleLimit;
    }
    function remove() external {
        if (msg.sender == owner) {
            suicide(msg.sender);
        }
    }
    function minimalRewardedBalance() constant returns (uint result) {
    	return minimalRewardedBalance_;
    }
    function transfer(address from, address to) external {
        if (address(0) == address(this)) {
            var ecobank = ECobankInterface(getAddress("ecobank"));
            ecobank.sendReward.value(msg.value)(msg.sender);
        } else {
            if (startTime() != 0) return;

            addAccount(from);
            addAccount(to);
        }
    }
    function addAccount(address account) private {
        var name = getName();
        var accounts = accountsBalances(name);

        uint index = accounts.length;
        while (index > 0 && accounts[index - 1] != 0 && accounts[index - 1] < balanceOf(account)) {
            accounts[index] = accounts[index - 1];
            index--;
        }

        accounts[index] = account;
        accounts.push(0);
    }
    function getName() private returns (bytes32) {
        return name();
    }
    function balanceOf(address who) private returns (uint) {
        return this.balance;
    }
    function currentCycle()
        external
        constant
    returns (uint)
    {
        if (startTime() > now) return 0;
        else return 1 + (now - startTime()) / cycleLength();
    }
    function accountsBalances(
        uint account,
        address addr
    ) external returns (int balance) {
        return balances[account][addr];
    }
    function cycleLength() constant returns (uint result) {
    	return cycleLength_;
    }
    function cycleLimit() constant returns (uint result) {
    	return _cycleLimit;
    }
    function getAccountInfo(
        uint account,
        uint index
    ) external returns (address address_, uint rate_, uint balance_) {
        var addresses = accounts[account];
        if (index >= addresses.length) throw;

        address_ = addresses[index];

        var balances = balancesMap[account][addresses[index]];
        rate_ = balances.rate;
        balance_ = balances.balance;
    }
}

