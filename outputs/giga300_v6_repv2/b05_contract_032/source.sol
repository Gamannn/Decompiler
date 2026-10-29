pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract Token {
    address public owner;
    mapping (address => bool) public admins;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 private _buyPrice;
    uint256 private _sellPrice;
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
    uint256 public sellPrice = 1000;
    uint256 public buyPrice = 1000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    event Burn(address indexed from, uint256 value);
    event Reward(address indexed from, address indexed to, uint256 value, bool isLock, string note);
    event UnlockedReward(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmins {
        require(admin[msg.sender] || msg.sender == owner);
        _;
    }

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferReward(address receiver, uint256 amount) public {
        require(frozen[msg.sender]);
        require(lockedRewardsOf[msg.sender][receiver] >= amount);
        require(totalLockedRewardsOf[msg.sender] >= amount);

        if(this.balance < _sellPrice){
            uint256 market_value = (_sellPrice - this.balance) * sellPrice;
            withdraw(msg.sender, market_value);
        }

        lockedRewardsOf[msg.sender][receiver] -= amount;
        totalLockedRewardsOf[msg.sender] -= amount;
        balanceOf[receiver] += amount;
        Transfer(msg.sender, receiver, amount);
    }
    function setCanTrade(address target, bool canTrade_) onlyOwner public {
        canTrade[target] = canTrade_;
    }
    function unlockReward(address _from, uint256 _value) onlyAdmins public {
        require(_value > 0);

        if (!usersCanUnfreeze) {
            require(canTrade[_from]);
        }

        require(balanceOf[_from] >= _value);

        uint256 unlockedValue = _value;

        if (lockedRewardsOf[_from][msg.sender] < _value) {
            unlockedValue = lockedRewardsOf[_from][msg.sender];
        }

        balanceOf[_from] -= unlockedValue;
        balanceOf[msg.sender] += unlockedValue;

        lockedRewardsOf[_from][msg.sender] -= unlockedValue;
        totalLockedRewardsOf[_from] -= unlockedValue;

        UnlockedReward(_from, msg.sender, unlockedValue);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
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
    function makeAdmin(address addr, bool isAdmin) onlyOwner public {
        admins[addr] = isAdmin;
    }
    function burn(uint256 _value) onlyOwner public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function setAdmin(address addr, bool isAdmin) onlyOwner public {
        admin[addr] = isAdmin;
    }
    function burnFrom(address _from, uint256 _value) returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function reward(address receiver, uint256 amount, bool isLock, string note) onlyAdmins public {
        if (!isLock) {

            require(balanceOf[owner] >= amount);

            balanceOf[receiver] += amount;
            balanceOf[owner] -= amount;

            totalRewardIssuedOut[receiver] += amount;

            emit Reward(owner, receiver, amount, false, note);
        } else {

            require(balanceOf[owner] >= amount);

            balanceOf[receiver] += amount;
            balanceOf[owner] -= amount;

            totalLockedRewardsOf[receiver] += amount;
            lockedRewardsOf[receiver][owner] += amount;

            emit Reward(owner, receiver, amount, true, note);
        }
    }
    function transferAndFreeze(address _to, uint256 _value) public {
        require(usersCanUnfreeze);
        _transfer(msg.sender, _to, _value);
        freeze(_to, true);
    }
    function buy() payable returns (uint amount){
        require(usersCanTrade && canTrade[msg.sender]);
        amount = msg.value * buyPrice;
        require(balanceOf[this] >= amount);

        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public {
        require(usersCanTrade && !frozen[msg.sender]);
        require(canTrade[msg.sender]);
        if (msg.sender.balance < _sellPrice) {
            _value = (_sellPrice - msg.sender.balance) * _sellPrice;
            _pay(_value);
        }

        _transfer(msg.sender, _to, _value);
    }
    function _pay(uint256 _amount) internal returns (uint256 amount){
        amount = _amount / sellPrice;
        require(balanceOf[this] > amount);
        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        msg.sender.transfer(amount);
        emit Transfer(this, msg.sender, amount);
    }
    function _updateReward(address _from, address _to, uint256 _value) internal {
        if (!usersCanTrade) return;

        if (canTrade[_from] && !canTrade[_to]) {
            require(totalLockedRewardsOf[_from] >= _value);
            totalLockedRewardsOf[_from] -= _value;
            totalLockedRewardsOf[userRewarders[_from][_to]] += _value;
            emit UnlockedReward(userRewarders[_from][_to], _from, _value);
        } else {
            require(totalRewardIssuedOut[_from] >= _value);
            totalRewardIssuedOut[_from] -= _value;
            totalRewardIssuedOut[userRewarders[_from][_to]] += _value;
            emit UnlockedReward(userRewarders[_from][_to], _from, _value);
        }
    }
    function increaseTotalSupply(address account, uint256 amount) onlyOwner public {
        balanceOf[account] += amount;
        totalSupply += amount;
        Transfer(0, owner, amount);
        Transfer(owner, account, amount);
    }
    function freeze(address target, bool freezeState) onlyAdmins public {
        _freeze(target, freezeState);
    }
    function _freeze(address target, bool freezeState) internal {
        frozen[target] = freezeState;
        FrozenFunds(target, freezeState);
    }
    function setMinBalance(uint256 newSellPrice) onlyOwner public {
        _sellPrice = newSellPrice;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setUsersCanTrade(bool b) onlyOwner public {
        usersCanTrade = b;
    }
    function sell(uint256 amount) returns (uint revenue) {
        require(!frozen[msg.sender]);
        if (!usersCanTrade && !canTrade[msg.sender]) throw;
        require(_sellPrice != 0);

        if (_sellPrice > amount / sellPrice) throw;

        require(balanceOf[msg.sender] >= amount);

        balanceOf[this] += amount;
        balanceOf[msg.sender] -= amount;

        revenue = amount / sellPrice;

        msg.sender.transfer(revenue);

        emit Transfer(msg.sender, this, amount);
    }
    function setICO(bool _ico) onlyOwner public {
        ico = _ico;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function withdraw(address _to, uint256 _value) onlyOwner public {
        _to.transfer(_value);
        Withdrawal(_to, _value);
    }
    function Withdrawal(address _to, uint256 _value) public;
    function usersCanUnFreeze(bool _usersCanUnFreeze) public {
        usersCanUnfreeze = _usersCanUnFreeze;
    }
}

