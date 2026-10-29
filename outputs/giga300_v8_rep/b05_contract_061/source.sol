pragma solidity ^0.4.11;

contract owned {
    address public owner;
    function owned() {
        owner = msg.sender;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
}

contract Token is owned {
    uint256 public weiRaised;
    uint256 public endTime;
    event EtherWithdrawn(uint256);
    event CrowdSaleChanged(uint256);
    event WithdrawTokens(uint256);
    uint256 public cap;
    event ChangePurchaseCap(uint256);
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function icoStartBlock() constant returns (uint256 blockNumber) {
        return icoStartTime;
    }
    function changePurchaseCap(uint256 newCap) {
        require((msg.sender == executor) || (msg.sender == owner));
        cap = newCap;
        ChangePurchaseCap(newCap);
    }
    function withdrawTokens(Token token) onlyOwner {
        uint256 amount = token.balanceOf(this);
        require(token.transfer(owner, amount));
        WithdrawTokens(amount);
    }
    function changeCrowdSale(address newCrowdSale) {
        require((msg.sender == executor) || (msg.sender == owner));
        crowdSale = newCrowdSale;
        CrowdSaleChanged(crowdSale);
    }
    function withdrawEther() onlyOwner {
        require(this.balance != 0);
        owner.transfer(this.balance);
        EtherWithdrawn(this.balance);
    }
    function crowdSale() constant returns (address) { return crowdSale; }
    function changeICOStartTime(uint256 newICOStartTime) {
        require((msg.sender == executor) || (msg.sender == owner));
        startTime = newICOStartTime;
        ChangeICOStartTime(startTime);
    }
    function ChangeICOStartTime(uint256 newICOStartTime) external;
    function changeMinimumContribution(uint256 newMinContrib) {
        require((msg.sender == executor) || (msg.sender == owner));
        newMinContrib = newMinContrib;
        ChangeMinimumContribution(minContrib);
    }
    function ChangeMinimumContribution(uint256 newMinContrib) external;
    function minimumContribution() constant returns (uint256 amount) {
        return minContrib;
    }
    function changeExecutor(address newExecutor) onlyOwner {
        executor = newExecutor;
        ChangeExecutor(executor);
    }
    function ChangeExecutor(address newExecutor) external;
    function icoStartTime() constant returns (uint256 time) {
        return startTime;
    }
    function purchaseCap() constant returns (uint256 amount) {
        return cap;
    }
    function executor() constant returns (address) {
        return executor;
    }
    function buyICO() external {
        if ((startTime == 0 || block.number < getBlockNumber()) && (endTime == 0 || block.timestamp < getTimestamp())) {
            return;
        }
        if (this.balance < weiRaised) {
            return;
        }
        uint256 amount = safeSub(this.balance, weiRaised);
        weiRaised = safeAdd(weiRaised, amount);
        Token(Token).transfer(executor_, amount);
        Transfer(this, executor_, amount);
    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x < y) throw;
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x > -y) throw;
        return x + y;
    }
    function getBlockNumber() constant internal returns (uint256) {
        return block.number;
    }
    function getTimestamp() constant internal returns (uint256) {
        return block.timestamp;
    }
    function changeICOStartBlock(uint256 newICOStartBlock) {
        require(msg.sender == executor_ || msg.sender == owner);
        startTime = newICOStartBlock;
        ChangeICOStartBlock(startTime);
    }
    function ChangeICOStartBlock(uint256 newICOStartBlock) private {
        startTime = newICOStartBlock;
        LogChangeICOStartBlock(newICOStartBlock);
    }
    function LogChangeICOStartBlock(uint256 newICOStartBlock) private;
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

