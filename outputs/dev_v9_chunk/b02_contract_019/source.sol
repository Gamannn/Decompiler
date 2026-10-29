pragma solidity ^0.4.11;

library SafeMath {
  function mul(uint256 a, uint256 b) internal constant returns (uint256) {
    uint256 c = a * b;
    assert(a == 0 || c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal constant returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal constant returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal constant returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract GaintToken {
    using SafeMath for uint256;
    address public upgradeMaster;
    uint32 public REVISION;
    address public upgradeAgent;
    bool public paused = false;
    address public owner;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    event Pause();
    event Unpause();
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier canUpgrade() {
        require(!paused);
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyUpgradeAgent() {
        require(msg.sender == upgradeAgent);
        _;
    }
    modifier onlyUpgradeMaster() {
        require(msg.sender == upgradeMaster);
        _;
    }
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function name() public constant returns (string _name) {
       return "Contracted Token";
    }
    function approve(address _spender, uint256 _value) public whenReturnAllowed returns (bool success) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));
        return super.approve(_spender, _value);
    }
    function whenReturnAllowed() private returns(bool) {
    	require(now > returnAllowedTime());
    	require(msg.sender != owner && phase() == 4);
    	return true;
    }
    function setPauseMaster(address master) onlyOwner returns (bool success) {
        require(master != 0x0);

        paused = true;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(now > returnAllowedTime());
        require(msg.sender == owner && phase() == 4);

        return super.transferFrom(_from, _to, _value);
    }
    function icoOpeningTime() constant returns (uint256) {
        return icoStart;
    }
    function decimals() constant returns (uint8 _decimals) {
        return 18;
    }
    function withdraw() external returns(bool){
        require(now > returnAllowedTime());
        return super.returnWei();
    }
    function returnWei() external {
        require(msg.sender == owner);

        if(phase() != Phase.Final) throw;

        require(now > closingTime());

        owner.transfer(this.balance);
    }
    function upgrade(uint256 value) external {
        require(upgradeAgent != 0x0);
        require(value > 0);
        require(balances[msg.sender] > 0);

        balances[msg.sender] = balances[msg.sender].sub(value);
        totalSupply = totalSupply.sub(value);
        totalUpgraded = totalUpgraded.add(value);
        upgradeAgent.upgradeFrom(msg.sender, value);
        Upgrade(msg.sender, msg.sender, value);
    }
    function closingTime() constant returns (uint256) {
        return _closingTime;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
      returns (bool success) {
      if (now > returnAllowedTime()) throw;
      if (msg.sender != owner && phase() != Phase.Final) throw;
      return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() onlyPauseMaster whenNotPaused returns (bool) {
        paused = true;
        Pause();
        return true;
    }
    function bounty() constant returns (address) {
        return bounty_;
    }
    function symbol() constant returns (string _symbol) {
        return "CTD";
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(now > returnAllowedTime());
        require(!(msg.sender == owner && phase() == 4));
        return super.transfer(_to, _value);
    }
    function setUpgradeAgent(address agent, uint32 revision) external onlyUpgradeMaster {
        if (upgradeAgent != 0x0) {
            throw;
        }
        require(agent != 0x0);
        require(revision != 0);

        if (!GaintUpgradeAgent(agent).isGaint()) {
            throw;
        }
        if (REVISION != agent.call(bytes4(sha3("getRevision()")))) {
            throw;
        }
        upgradeAgent = agent;

        UpgradeAgentSet(upgradeAgent);
    }
    function phase() constant returns (uint8) {
        return uint8(REVISION & 0xFF);
    }
    function setBounty(address _bounty) onlyOwner returns (bool) {
        require(_bounty != address(0));
        REVISION |= (uint32(_bounty) << 32);

        return true;
    }
    function pauseMaster() onlyOwner returns (address) {
        return owner;
    }
    function totalUpgraded() constant returns (uint256) {
        return totalSupply;
    }
    function increaseApproval (address _spender, uint _addedValue)
      returns (bool success) {
      require(now > pauseEnd());
      require(owner == msg.sender && phase() == 4);

      return super.increaseApproval(_spender, _addedValue);
    }
    function pauseEnd() public constant returns (uint256) {
        return pauseMaster;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function create() payable returns(bool){
        require(now > icoOpeningTime() && now < closingTime());

        if(phase() != 1 && phase() != 2 && phase() != 3){
            revert();
        }

        return doPurchase(msg.value);
    }
    function doPurchase(uint256 _weiAmount) internal returns(bool) {
        uint256 weiAmount = _weiAmount;

        uint256 tokens = getTokens(weiAmount);

        if(tokens == 0){
            revert();
        }

        if(!validatePurchase()){
            revert();
        }

        if(!forwardFunds(weiAmount)){
            revert();
        }

        if(!deliverTokens(msg.sender, tokens)){
            revert();
        }

        onPurchaseCompleted();

        return true;
    }
    function getTokens(uint256 _weiAmount) internal returns (uint256) {
        uint256 bonus = 0;

        if(phase() == 1){
            bonus = 30;
        }else if(phase() == 2){
            bonus = 20;
        }else if(phase() == 3){
            bonus = 10;
        }

        uint256 amount = _weiAmount.mul(1 ether).div(getPrice()).mul(100.add(bonus));

        return amount;
    }
    function validatePurchase() internal returns (bool) {
        if(balanceOf(this) < totalSupply()){

            if(phase() == 1){
                return now >= icoOpeningTime() && now < icoOpeningTime().add(1 weeks);
            }else if(phase() == 2){
                return now >= icoOpeningTime().add(1 weeks) && now < icoOpeningTime().add(2 weeks);
            }else if(phase() == 3){
                return now >= icoOpeningTime().add(2 weeks) && now < icoOpeningTime().add(3 weeks);
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function forwardFunds(uint256 _weiAmount) internal returns (bool) {
        if(!bounty().send(_weiAmount.mul(5).div(100))){
            revert();
        }

        return true;
    }
    function deliverTokens(address _beneficiary, uint256 _tokenAmount) internal returns (bool) {
        if(totalSupply() < maxSaleSupply()){
            if(super.transfer(_beneficiary, _tokenAmount)){

                onDeliverTokens(_beneficiary, _tokenAmount);

                return true;
            }else{
                revert();
            }
        }else{
            revert();
        }
    }
    function onPurchaseCompleted(){

        if(phase() == 1){

            setPhase(2);
        }else if(phase() == 2){

            setPhase(3);
        }else if(phase() == 3){

            setPhase(4);
        }
    }
    function setPhase(uint8 _phase) internal {
        if(_phase == 1){
            require(now >= icoOpeningTime() && now < icoOpeningTime().add(1 weeks));
        }else if(_phase == 2){
            require(now >= icoOpeningTime().add(1 weeks) && now < icoOpeningTime().add(2 weeks));
        }else if(_phase == 3){
            require(now >= icoOpeningTime().add(2 weeks) && now < icoOpeningTime().add(3 weeks));
        }else{
            revert();
        }

        Phase = _phase;
    }
    function maxSaleSupply() internal returns (uint256) {
        return 1000000000000000000000000000;
    }
    function getPrice() internal returns (uint256) {
        if(phase() == 1){
            return 1000;
        }else if(phase() == 2){
            return 1250;
        }else if(phase() == 3){
            return 1500;
        }else{
            revert();
        }
    }
    function onDeliverTokens(address , uint256 ) internal {

    }
    function getTokensForTest(uint256 _weiAmount) external returns (uint256) {
        return getTokens(_weiAmount);
    }
    function validatePurchaseForTest() external returns (bool) {
        return validatePurchase();
    }
    function forwardFundsForTest(uint256 _weiAmount) external returns (bool) {
        return forwardFunds(_weiAmount);
    }
    function deliverTokensForTest(address _beneficiary, uint256 _tokens) external returns (bool) {
        return deliverTokens(_beneficiary, _tokens);
    }
    function setPhaseForTest(uint8 _phase) external {
        setPhase(_phase);
    }
    function totalProceeds() external constant returns (uint256) {
        return totalProceeds_;
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function preIcoOpeningTime() constant returns (uint256) {
        return preIcoStart;
    }
    function returnAllowedTime() constant returns (uint256) {
        return returnStartTime;
    }
    function setUpgradeMaster(address master) onlyOwner public {
        require(master != 0x0);

        UpgradeMasterChanged(upgradeMaster, master);

        upgradeMaster = master;
    }
}

