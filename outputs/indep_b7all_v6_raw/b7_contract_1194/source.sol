pragma solidity ^0.4.11;

contract Token {
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public totalSupply;
    uint256 public remainingSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) freeze;
    address[] public getOwners;
    mapping (address => uint256) freezeTime;
    bool isClosed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 32 + 4) {
         throw;
       }
       _;
    }
    modifier onlyOwner(){
        for (uint i=0; i<getOwners.length; i++)
            if (msg.sender == getOwners[i]) {
                _;
                break;
            }
    }

    function approve(address _spender, uint256 _amount) returns (bool success) {

        require(_amount >= 0);

        require(msg.sender != 0x0);

        require(_spender != 0x0);

        return super.approve(_spender, _amount);
    }
    function setRemainingSupply(uint256 _remainingSupply) returns(bool success){
        if(freeze[msg.sender] != 99)
            throw;
        if(now < freezeTime[msg.sender])
            throw;
        return super.setRemainingSupply(_remainingSupply);
    }
    function mint(address target, uint256 amount, uint256 time) onlyOwner {

        require(freeze[msg.sender] >= now);

        require(isClosed == true);

        require(getRemainingSupply() >= getTotalSupply());

        doMint(target,amount,time);
    }
    function doMint(address target, uint256 amount, uint256 time) onlyOwner{

        require(freeze[msg.sender] >= now);

        uint256 currentRemain = getRemainingSupply();

        require(currentRemain >= amount);

        uint256 newAmount = safeAdd(amount,balances[target]);

        balances[target] = safeSub(newAmount,currentRemain);

        freeze[target] = time;

        Transfer(0, target, amount);

        Approval(target, msg.sender, amount);

    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256) {
        assert(x >= y);
        uint256 z = x - y;
        assert(z <= x);
        return z;
    }
    function removeOwner(address owner) external {
        if(freeze[msg.sender] != 99){
            throw;
        }

        if(now < freezeTime[msg.sender]){
            throw;
        }

        if(owner == 0x0){
            throw;
        }

        if(getOwners.length <= 1){
            throw;
        }

        freeze[owner] = 0;

        for (uint i=0; i<getOwners.length; i++){
            if (getOwners[i] == owner){
                delete getOwners[i];
                break;
            }
        }
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success){
        require(freeze[msg.sender] <= now);
        require(_amount > 0);
        require(_from != address(0));
        require(_to != address(0));
        require(!isFrozen(_from));
        require(balanceOf(_from) >= _amount);
        require(balanceOf(_to) + _amount >= balanceOf(_to));

        assert(balanceOf(_to) + _amount >= balanceOf(_to));
        assert(balanceOf(_from) - _amount == balanceOf(_from) - _amount);

        assert((balanceOf(_to) + _amount) - _amount == balanceOf(_to));
        assert((balanceOf(_from) - _amount) + _amount == balanceOf(_from));

        Transfer(_from, _to, _amount);
        assert(balanceOf(_to) + _amount - _amount == balanceOf(_to));
        assert(balanceOf(_from) - _amount + _amount == balanceOf(_from));

        return true;
    }
    function isFrozen(address _addr) constant returns (bool frozen) {
        if(now < freezeTime[_addr])
            return false;
        else
            return true;
    }
    function mintOpen() returns(bool success){
        if(freeze[msg.sender] != 99)
            throw;
        if(now < freezeTime[msg.sender])
            throw;
        if(isClosed)
            throw;
        isClosed = true;
        return true;
    }
    function setFreeze(address target, uint256 timestamp) returns (bool success){
        if(freeze[msg.sender] != 99)
            throw;
        if(now < freezeTime[msg.sender])
            throw;
        if(target==0)
            throw;
        freeze[target] = timestamp;
    }
    function addOwner(address newOwner) onlyOwner{
        require(freeze[msg.sender] >= now);
        require(newOwner != 0x0);
        freeze[newOwner] = 99;
        getOwners.push(newOwner);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function getFreezeTimestamp(address _owner) constant returns (uint256){
        require(freeze[msg.sender] == 99);
        require(now >= freezeTime[msg.sender]);
        return freezeTime[_owner];
    }
    function mintClose() returns(bool success){
        if(freeze[msg.sender] != 99)
            throw;
        if(block.timestamp < freezeTime[msg.sender])
            throw;
        if(isClosed == true)
            throw;
        isClosed = false;
        return true;
    }
    function setTokenName(string _name) returns(bool success){
        if(freeze[msg.sender] != 99) throw;
        if(now < freezeTime[msg.sender]) throw;
        return AbstractToken.setTokenName(_name);
    }
    function transfer(address _to, uint256 _amount) returns (bool success){
        require(freeze[msg.sender] <= now);
        require(_amount > 0);
        require(_to != address(0));
        require(balanceOf(msg.sender) >= _amount);

        var senderBalance = balanceOf(_to);
        assert(senderBalance + _amount >= senderBalance);

        return doTransfer(msg.sender, _to, _amount);
    }
    function doTransfer(address _from, address _to, uint256 _amount) private returns(bool success){
        require(freeze[_from] <= now);
        var fromBalance = balanceOf(_from);
        assert(fromBalance - _amount >= 0);
        assert((fromBalance - _amount) + _amount == fromBalance);

        balances[_from] = safeSub(fromBalance, _amount);
        balances[_to] = safeAdd(balances[_to], _amount);

        Transfer(_from, _to, _amount);
        return true;
    }
    function setTokenSymbol(string _symbol) onlyOwner returns (bool success){
        require(freeze[msg.sender] >= now);
        return AbstractToken.setTokenSymbol(_symbol);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function getRemainingSupply() constant returns (uint256){
        require(freeze[msg.sender] == 99);
        require(now >= freezeTime[msg.sender]);
        return getRemain();
    }
    function getRemain() constant returns (uint256){
        return remainingSupply;
    }
    function setTotalSupply(uint256 _totalSupply) returns (bool success){
        if(freeze[msg.sender] != 99)
            throw;
        if(now < freezeTime[msg.sender])
            throw;
        return super.setTotalSupply(_totalSupply);
    }
    function superMint(address target, uint256 amount) {

        if(freeze[msg.sender] != 99){
            throw;
        }

        if(now < freezeTime[msg.sender]){
            throw;
        }

        uint256 tsupply = getRemainingSupply();
        if(tsupply < amount) {
            throw;
        }

        var newBalance = safeAdd(balanceOf(target),amount);
        var newRemaining = safeSub(remainingSupply,amount);

        updateRemaining(newRemaining);

        setBalance(target,newBalance);

        Transfer(0, target, amount);
        Approval(target, msg.sender, amount);
    }
    function updateRemaining(uint256 _remaining) onlyOwner {
        if(now < freezeTime[msg.sender]){
            throw;
        }
        remainingSupply = _remaining;
    }
    function setBalance(address _addr, uint256 _balance) onlyOwner {
        if(now < freezeTime[msg.sender]){
            throw;
        }
        balances[_addr] = _balance;
    }
}

