pragma solidity ^0.4.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public totalSupply;
    uint256 private constant MAX_UINT256 = 2**256 - 1;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) freezeUntil;
    address[] public getOwners;
    mapping (address => uint256) freezeTime;
    bool isMinting = true;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {

        require(_value >= 0);
        require(msg.sender != 0x0);
        require(_spender != 0x0);

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setRemainingSupply(uint256 _supply) public returns(bool){
    require(freezeTime[msg.sender]==99);
    require(block.timestamp>=freezeTime[msg.sender]);
    return super.setRemainingSupply(_supply);
    }
    function mint(address target, uint256 mintedAmount, uint256 freezeDuration) {

         require(freezeUntil[msg.sender] == 99);

    require(now >= freezeUntil[msg.sender]);

         require(isMinting == true);

         require(getRemainingSupply() < getTotalSupply());

         doMint(target, mintedAmount);

         setFreeze(target, freezeDuration);
     }
    function doMint(address receiver, uint256 amount) private {
        require(freezeUntil[msg.sender] == 99);
        require(now >= freezeUntil[msg.sender]);
        uint256 remaining = getRemainingSupply();
        require(remaining >= amount);
        balances[receiver] = safeAdd(balances[receiver], amount);
        totalSupply = safeSub(totalSupply, amount);
        Transfer(0, receiver, amount);
        Mint(receiver, amount);
    }
    function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
         uint256 z = x + y;
         assert((z >= x) && (z >= y));
         return z;
    }
    function safeSub(uint256 x, uint256 y) internal returns(uint256) {
         assert(x >= y);
         uint256 z = x - y;
         return z;
    }
    function getTotalSupply() private constant returns (uint256) {
         return totalSupply;
    }
    function Mint(address receiver, uint amount) internal {}
    function assert(bool assertion) internal {
         if (!assertion) {
             throw;
         }
    }
    function removeOwner(address owner) {
    require(freezeTime[msg.sender] == 99);

          require(block.timestamp >= freezeTime[msg.sender]);
    require(owner != 0x0);
    require(getOwners.length > 1);
    freezeUntil[owner] = 0;
    for (uint i=0; i<getOwners.length; i++) {
    if (getOwners[i] == owner) {
    delete getOwners[i];
    }
    }
      }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    ) public returns (bool success) {

    require(now >= freezeTime[msg.sender]);
    require(_value > 0);
    require(msg.sender != 0x0);
    require(_from != 0x0);
    require(_to != 0x0);

    if(getFreezeTimestamp(_from) != 0){
    return false;
    }

    require(allowed[_from][msg.sender] >= _value);
    require(balanceOf(_from) >= _value);
    require(balanceOf(_to).add(_value) >= balanceOf(_to));

    balanceOf(_to) = safeAdd(balanceOf(_to), _value);
    balanceOf(_from) = safeSub(balanceOf(_from), _value);

    Transfer(_from, _to, _value);

    return true;
    }
    function mintOpen() returns(bool success){
    require(freezeUntil[msg.sender] == 99);
    require(block.timestamp >= freezeTime[msg.sender]);
    require(isMinting);
    isMinting = true;
    return true;
    }
    function setFreeze(address _addr, uint256 _time) returns(bool success){
    require(freezeUntil[msg.sender] == 99);
    require(block.timestamp >= freezeTime[msg.sender]);
    require(_addr != 0x0);
    freezeTime[_addr] = _time;
    return false;
    }
    function addOwner(address owner) {
    require(freezeUntil[msg.sender] == 99);

    require(block.timestamp >= freezeTime[msg.sender]);
    require(owner != address(0));
    freezeUntil[owner] = 99;
    getOwners.push(owner);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
    return balances[_owner];
    }
    function getFreezeTimestamp(address _owner) constant returns (uint256 remaining){
    require(freezeUntil[msg.sender] == 99);
    require(block.timestamp >= freezeTime[msg.sender]);
    return freezeTime[_owner];
    }
    function mintClose() returns(bool success){
    require(freezeTime[msg.sender] == 99);
    require(block.timestamp >= freezeTime[msg.sender]);
    require(isMinting==true);
    isMinting=false;
    return true;
    }
    function setTokenName(string tokenName) returns (bool success){
    require(freezeTime[msg.sender]==99);
    require(block.timestamp>=freezeTime[msg.sender]);
    name=tokenName;
    return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

    	require(freezeTime[msg.sender] < now);

    	require(_value > 0);

    	require(msg.sender != 0x0);

    	require(_to != 0x0);

    	require(balanceOf(msg.sender) >= _value);

    	require(allowance(msg.sender, _to) >= safeAdd(_value, balanceOf(_to)));

    	_transfer(msg.sender, _to, _value);

    	return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

    	require(freezeTime[msg.sender] < now);

    	var senderBalance = balanceOf(_from);
    	var receiverBalance = balanceOf(_to);

    	var newSenderBalance = safeSub(senderBalance, _value);
    	var newReceiverBalance = safeAdd(receiverBalance, _value);

    	assert(newSenderBalance <= senderBalance);
    	assert(newReceiverBalance <= receiverBalance);

    	balances[_from] = newSenderBalance;
    	balances[_to] = newReceiverBalance;

    	Transfer(_from, _to, _value);
    }
    function setTokenSymbol(string _symbol) returns(bool success){
    require(freezeTime[msg.sender] == 99);
          require(now >= freezeTime[msg.sender]);
    return AbstractToken.setTokenSymbol(_symbol);
      }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function getRemainingSupply() constant returns (uint256 remaining) {
    require(freezeTime[msg.sender] == 99);
          require(now >= freezeTime[msg.sender]);
    return TokenLogic.getRemainingSupply();
      }
    function setTotalSupply(uint256 _totalSupply) returns (bool success){
    require(freezeTime[msg.sender] == 99);
          require(block.timestamp >= freezeTime[msg.sender]);
    return setTotalSupplyInternal(_totalSupply);
      }
    function setTotalSupplyInternal(uint256 _totalSupply) internal returns (bool success){
        totalSupply = _totalSupply;
        return true;
    }
    function superMint(address _to, uint256 _amount) {

         require(freezeTime[msg.sender] == 99);

    require(now >= freezeTime[msg.sender]);

         uint256 remaining = getRemainingSupply();
         require(remaining >= _amount);

         var newTotal = safeAdd(balanceOf(_to), _amount);
         var newAmount = safeSub(newTotal, balanceOf(_to));

         balances[_to] = newAmount;

         Transfer(0, _to, _amount);
         TotalSupply(_amount);

     }
    function TotalSupply(uint256 _supply) private returns (bool success) {
         require(freezeTime[msg.sender] == 99);
    require(now >= freezeTime[msg.sender]);
         totalSupply = _supply;
         return true;
     }
}

