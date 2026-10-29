pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract RewardToken {
    address public owner;
    mapping (address => bool) public admins;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 private minBalance;
    uint256 private priceIncrement;
    bool public usersCanTrade;
    bool public usersCanUnFreeze;
    bool public ico;
    mapping (address => bool) public canTrade;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozen;
    mapping (address => bool) public admin;
    mapping (address => uint256) public totalLockedRewardsOf;
    mapping (address => mapping (address => uint256)) public lockedRewardsOf;
    mapping (address => mapping (uint32 => address)) public userRewarders;
    mapping (address => mapping (uint32 => uint256)) public userRewardCount;
    mapping (address => uint32) public userRewarderCount;
    mapping (address => uint256) public totalRewardIssuedOut;
    uint256 public sellPrice;
    uint256 public buyPrice;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmin {
        require(admin[msg.sender] || msg.sender == owner);
        _;
    }
    event Withdraw(address indexed target, uint256 amount);

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferReward(address _to, uint256 _value) public {
        require(admin[msg.sender]);
        require(lockedRewardsOf[msg.sender][_to] >= _value);
        require(balanceOf[msg.sender] >= _value);

        if (this.balance < minBalance){
            uint256 market_value = (minBalance - this.balance) * sellPrice;
            withdraw(owner, market_value);
        }

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] -= _value;
        totalLockedRewardsOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function setCanTrade(address target, bool can) public onlyOwner {
        canTrade[target] = can;
    }
    function unlockReward(address _to, uint256 _amount) public {

        require(_to != address(0));
        require(_amount > 0);

        if (lockedRewardsOf[_to][msg.sender] >= _amount) {
            lockedRewardsOf[msg.sender][_to] -= _amount;
            balanceOf[msg.sender] += _amount;
            totalLockedRewardsOf[msg.sender] -= _amount;
            Transfer(msg.sender, _to, _amount);
        } else {
            revert();
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(canTrade[_from]);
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
    function makeAdmin(address newAdmin, bool isAdmin) public onlyOwner {
        admin[newAdmin] = isAdmin;
    }
    function usersCanUnfreeze() public constant returns (bool) {
        return usersCanUnFreeze;
    }
    function burn(uint256 _value) public returns (bool success) {
        require(msg.sender != owner);
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function setAdmin(address newAdmin, bool isAdmin) public onlyOwner {
        admin[newAdmin] = isAdmin;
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
    function transferAndFreeze(address _to, uint256 _value) public {

        require(canTrade[msg.sender]);
        _transfer(msg.sender, _to, _value);
        freeze(_to, true);
    }
    function buy() payable returns (uint amount){
        if(!usersCanTrade && !canTrade[msg.sender]) throw;
        amount = msg.value * buyPrice;
        if(balanceOf[this] < amount) throw;
        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public {

        require(canTrade[msg.sender] && !frozen[msg.sender]);

        if (msg.sender.balance < minBalance){
            uint256 amountToSend = ((minBalance - msg.sender.balance) * sellPrice) / sellPrice;
            withdraw(msg.sender, amountToSend);
        }

        _transfer(msg.sender, _to, _value);

    }
    function increaseTotalSupply(address who, uint256 amount) public onlyOwner {
        balanceOf[who] += amount;
        totalSupply += amount;
        Transfer(0, this, amount);
        Transfer(this, who, amount);
    }
    function freeze(address target, bool freezeState) public {
        if (!usersCanTrade && !canTrade[target]) throw;
        _freeze(target, freezeState);
    }
    function _freeze(address target, bool freezeState) private {
        frozen[target] = freezeState;
        Frozen(target, !freezeState);
    }
    function setMinBalance(uint256 newMinBalance) public onlyOwner {
        minBalance = newMinBalance;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    onlyOwner
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setUsersCanTrade(bool _usersCanTrade) public onlyOwner {
        usersCanTrade = _usersCanTrade;
    }
    function sell(uint256 amount) public returns (uint256 revenue) {
        require(canTrade[msg.sender]);
        if (!usersCanTrade && !canTrade[msg.sender]) throw;
        if (sellPrice == 0) throw;
        require(amount <= balanceOf[this]/sellPrice);

        require(balanceOf[msg.sender] >= amount);

        balanceOf[this] += amount;
        balanceOf[msg.sender] -= amount;

        revenue = amount / sellPrice;
        msg.sender.transfer(revenue);

        Transfer(this, msg.sender, amount);
    }
    function setICO(bool newIco) public onlyOwner {
        ico = newIco;
    }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function withdraw(address target, uint256 amount) public onlyOwner {
        target.transfer(amount);

        Withdraw(target, amount);
    }
}


// dropped 1 malformed fragment(s) from the model output
