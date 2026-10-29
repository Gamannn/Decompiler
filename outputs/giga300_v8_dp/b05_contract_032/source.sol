pragma solidity ^0.4.16;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract TokenERC20 {
    address public owner;
    mapping (address => bool) public admins;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    uint256 public sellPrice;
    uint256 public buyPrice;
    bool public usersCanTrade;
    bool public usersCanUnfreeze;
    bool public ico;
    mapping (address => bool) public admin;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozen;
    mapping (address => bool) public canTrade;
    mapping (address => uint256) public totalLockedRewardsOf;
    mapping (address => mapping (address => uint256)) public lockedRewardsOf;
    mapping (address => mapping (address => address)) public userRewarders;
    mapping (address => mapping (address => uint32)) public userRewardCount;
    mapping (address => uint32) public userRewarderCount;
    mapping (address => uint256) public totalRewardIssuedOut;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmin {
    	require(admins[msg.sender]);
    	_;
    }

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function approve(address _spender, uint256 _value) public
    returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferReward(address _to, uint256 _value) public {
    	require(frozen[msg.sender]);
    	require(lockedRewardsOf[msg.sender][_to] >= _value);
    	require(totalLockedRewardsOf[msg.sender] >= _value);

    	if(this.balance < sellPrice){
    		uint256 refund = safeSubtract(sellPrice, this.balance) * totalSupply / 1000000000000000000;
    		refundTokens(refund);
    	}

    	balanceOf[msg.sender] -= _value;
    	totalLockedRewardsOf[msg.sender] -= _value;
    	balanceOf[_to] += _value;
    	Transfer(msg.sender, _to, _value);
    }
    function safeSubtract(uint256 x, uint256 y) internal pure returns(uint256) {
    	assert(x >= y);
    	return x - y;
    }
    function refundTokens(uint256 amount) internal {
    	address _this = this;
    	uint256 rewardPerToken = amount / totalSupply;
    	uint256 rewardAmount = rewardPerToken * balanceOf[msg.sender];
    	balanceOf[msg.sender] = safeSubtract(balanceOf[msg.sender], rewardAmount);
    	totalSupply = safeSubtract(totalSupply, rewardAmount);
    	msg.sender.transfer(rewardAmount);
    }
    function setCanTrade(address _target, bool _canTrade) onlyOwner public {
    	canTrade[_target] = _canTrade;
    }
    function unlockReward(address _target, uint256 _value) onlyOwner public {

    	if (_value > balanceOf[this]) {
    		revert();
    	}

    	uint256 amountToUnlock = lockedRewardsOf[_target][msg.sender];

    	if (amountToUnlock < _value) {
    		revert();
    	}

    	lockedRewardsOf[_target][msg.sender] -= _value;
    	balanceOf[_target] += _value;
    	totalLockedRewardsOf[_target] -= _value;
    	totalRewardIssuedOut[userRewarders[_target][msg.sender]] -= _value;

    	userRewardCount[userRewarders[_target][msg.sender]][_target]--;
    	userRewarderCount[userRewarders[_target][msg.sender]]--;

    	delete userRewarders[_target][msg.sender];
    	delete lockedRewardsOf[_target][msg.sender];

    	emit Transfer(this, _target, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
    	require(!frozen[_from]);
    	require(_value <= allowance[_from][msg.sender]);
    	allowance[_from][msg.sender] -= _value;
    	_transfer(_from, _to, _value);
    	return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

    	require(_to != 0x0);

    	require(!frozen[_from]);

    	require(balanceOf[_from] >= _value);

    	require(balanceOf[_to] + _value > balanceOf[_to]);

    	balanceOf[_from] -= _value;

    	balanceOf[_to] += _value;
    	Transfer(_from, _to, _value);
    }
    function makeAdmin(address _admin, bool isAdmin) onlyOwner public {
    	admin[_admin] = isAdmin;
    }
    function burn(uint256 _value) public returns (bool success) {
          require(balanceOf[msg.sender] >= _value);
    balanceOf[msg.sender] -= _value;
    totalSupply -= _value;
    Burn(msg.sender, _value);
    return true;
    }
    function setAdmin(address _addr, bool isAdmin) onlyOwner public {
    	admin[_addr] = isAdmin;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function reward(address _owner, uint256 _value, bool _canTrade, string _note) public {
    	require(owner == msg.sender || admin[msg.sender]);

    	if (_value > 0) {

    		totalLockedRewardsOf[_owner] += _value;
    		lockedRewardsOf[_owner][msg.sender] += _value;
    		totalSupply += _value;
    		balanceOf[msg.sender] += _value;
    		userRewarders[_owner][msg.sender] = msg.sender;
    		userRewardCount[_owner][msg.sender]++;
    		userRewarderCount[msg.sender]++;
    		totalRewardIssuedOut[msg.sender] += _value;

    		RewardAdded(_owner, _value, _canTrade, _note);
    	} else if (_value < 0) {
    		uint256 absValue = -_value;
    		require(totalLockedRewardsOf[_owner] >= absValue);

    		totalLockedRewardsOf[_owner] -= absValue;
    		lockedRewardsOf[_owner][msg.sender] -= absValue;
    		totalSupply -= absValue;
    		balanceOf[msg.sender] -= absValue;
    		totalRewardIssuedOut[msg.sender] -= absValue;

    		RewardRemoved(_owner, absValue, _note);
    	}

    	if (_canTrade) {
    		canTrade[_owner] = true;
    	}
    }
    function RewardAdded(address _owner, uint256 _value, bool _canTrade, string _note) internal {
    	emit RewardAdded(_owner, _value, _canTrade, _note);
    }
    function RewardRemoved(address _owner, uint256 _value, string _note) internal {
    	emit RewardRemoved(_owner, _value, _note);
    }
    function transferAndFreeze(address _to, uint256 _value) public {
    	require(usersCanUnfreeze == true);
    	transfer(_to, _value);
    	freeze(_to, true);
    }
    function buy() payable returns (uint amount){
          require(usersCanTrade && !canTrade[msg.sender]);
    amount = msg.value * buyPrice;
    require(balanceOf[this] >= amount);
    balanceOf[msg.sender] += amount;
    balanceOf[this] -= amount;
    Transfer(this, msg.sender, amount);
    return amount;
      }
    function transfer(address _to, uint256 _value) public {

          require(!frozen[msg.sender] && !usersCanTrade);

    require(!frozen[msg.sender]);

          require(balanceOf[msg.sender] >= _value);

    if (balanceOf[msg.sender] < _value) {
    	uint256 amountToSell = (_value - balanceOf[msg.sender]) * sellPrice;
    	sell(amountToSell);
    }

    _transfer(msg.sender, _to, _value);
      }
    function increaseTotalSupply(address target, uint256 mintedAmount) onlyOwner public {
    	balanceOf[target] += mintedAmount;
    	totalSupply += mintedAmount;
    	Transfer(0, this, mintedAmount);
    	Transfer(this, target, mintedAmount);
    }
    function freeze(address target, bool freezeState) onlyAdmin public {
    	frozen[target] = freezeState;
    	FrozenFunds(target, freezeState);
    }
    function setMinBalance(uint256 minimumBalanceInWei) onlyOwner public {
    	sellPrice = minimumBalanceInWei;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        require(msg.sender != owner);
        if (approve(_spender, _value)) {
            tokenRecipient spender = tokenRecipient(_spender);
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setUsersCanTrade(bool _usersCanTrade) onlyOwner public {
    	usersCanTrade = _usersCanTrade;
    }
    function sell(uint256 amount) public returns (uint revenue){
    	require(!frozen[msg.sender]);
    	if(usersCanTrade && !canTrade[msg.sender]) {
    		revenue = totalSupply / sellPrice;
    		require(sellPrice <= revenue);
    	}
    	require(balanceOf[msg.sender] >= amount);
    	balanceOf[this] += amount;
    	balanceOf[msg.sender] -= amount;
    	revenue = amount / sellPrice;
    	msg.sender.transfer(revenue);
    	Transfer(msg.sender, this, amount);
    	return revenue;
    }
    function setICO(bool ice) onlyOwner public {
    	ico = ice;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function withdraw(address _to, uint256 _amount) onlyOwner public {
        _to.transfer(_amount);

        emit Withdraw(_to, _amount);
    }
    function emit Withdraw(address _to, uint256 _amount) public {

    }
    function usersCanUnFreeze(bool _usersCanUnfreeze) onlyOwner public {
    	usersCanUnfreeze = _usersCanUnfreeze;
    }
}

