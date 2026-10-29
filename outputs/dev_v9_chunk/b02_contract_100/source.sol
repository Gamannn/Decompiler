pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256)
  {
    if (a == 0)
    {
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

contract CloneFarmFarmer {
    uint256 public starting_clones=100;
    uint256 public clones_to_create_one_idea=10000;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    address private _true_owner;
    uint256 public marketIdeas;
    uint256 public getNorsefirePrice;
    bool public initialized=false;
    address public currentNorsefire;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => uint256) public lastDeploy;
    mapping (address => address) public referrals;
    event MarketBoost(
        uint amountSent,
        uint newPrice,
        uint newSupply
    );
    modifier onlyTokenHolders()
    {
        require(myTokens()>0);
        _;
    }
    modifier onlyNonZeroAmount()
    {
        require(msg.value>0);
        _;
    }
    modifier onlyValidAddress(address _toCheck)
    {
        require(_toCheck != 0x0 && _toCheck != msg.sender);
        _;
    }
    modifier onlyTrueOwner()
    {
        require(msg.sender == _true_owner);
        _;
    }

    function getMyIdeas() public view returns(uint256)
    {
        return myIdeas() + claimedIdeas[msg.sender];
    }
    function calculateIdeaBuy(uint256 eth,uint256 _now) public view returns(uint256)
    {
        return calculateTrade(eth,_now,marketIdeas);
    }
    function getBalance() public view returns(uint256)
    {
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256)
    {

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() public payable
    payable
    {
        require(initialized);

        address _buyer=msg.sender;
        uint256 _sent=msg.value;

        uint256 excess=getBalance().sub(_sent);
        uint256 taxedEther=purchaseIdeas(_sent,excess);
        uint256 fee=devFee(taxedEther);

        currentNorsefire.transfer(fee);

        claimedIdeas[_buyer]=SafeMath.add(claimedIdeas[_buyer],taxedEther);
    }
    function purchaseIdeas(uint256 _eth, uint256 _excess) private returns(uint256)
    {

        uint256 _nbIdeas=calculateIdeaBuy(_eth,_excess);
        marketIdeas=SafeMath.add(marketIdeas,_nbIdeas);
        getNorsefirePrice=SafeMath.add(getNorsefirePrice,PSN.div(PSNH));
        emit MarketBoost(_eth,getNorsefirePrice,marketIdeas);
        return _nbIdeas;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function deployIdeas(address _referral)
    public
    payable
    onlyInitialized
    {
        address _player=msg.sender;
        if(referrals[_player]==0 && referrals[_player]!=_player){
            referrals[_player]=_referral;
        }
        uint256 _amountOfIdeas=myIdeas();
        uint256 _nbOfClones=_amountOfIdeas.div(starting_clones);

        arrayOfClones[msg.sender] = SafeMath.add(arrayOfClones[msg.sender],_nbOfClones);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        if(arrayOfClones[referrals[_player]] > 0)
        {
            claimedIdeas[referrals[_player]]=SafeMath.add(claimedIdeas[referrals[_player]],_amountOfIdeas.mul(20).div(20));
        }

        marketIdeas=SafeMath.add(marketIdeas,_amountOfIdeas.mul(10).div(10));

    }
    function myIdeas() public view returns(uint256)
    {
        return getMyIdeas().mul(SafeMath.div(now,lastDeploy[msg.sender]));
    }
    function calculateIdeaSell(uint256 _ideas) public view returns(uint256)
    {
        return calculateTrade(_ideas,marketIdeas,address(this).balance);
    }
    function sellIdeas() public
    onlyInitialized
    {
        address _caller=msg.sender;
        uint256 hasIdeas=getMyIdeas();
        uint256 ideaValue=calculateIdeaSell(hasIdeas);
        uint256 fee=devFee(ideaValue);

        arrayOfClones[_caller]=SafeMath.div(SafeMath.mul(arrayOfClones[_caller],4),3);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;
        marketIdeas=SafeMath.add(marketIdeas,hasIdeas);
        currentNorsefire.transfer(fee);
        _caller.transfer(SafeMath.sub(ideaValue,fee));
    }
    function hijackClones() public payable
    {
        require(initialized);
        require(msg.value==0.00001 ether);

        address _originalFarmer=msg.sender;
        currentNorsefire.transfer(msg.value);
        require(arrayOfClones[_originalFarmer]==0);
        lastDeploy[_originalFarmer]=now;
        arrayOfClones[_originalFarmer]=clones_to_create_one_idea;
    }
    function boostCloneMarket(uint256 _eth) public payable
    {
        require(initialized);
        emit MarketBoost(_eth,getNorsefirePrice(),marketIdeas);
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256)
    {
        uint256 secondsPassed=min(48 hours,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256)
    {
        return a < b ? a : b;
    }
    function norsefirePrice() public view returns(uint256){
        return getNorsefirePrice;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256)
    {
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _ideasToRelease)
    public
    onlyTrueOwner
    payable
    {
        require(marketIdeas==0);
        initialized=true;
        marketIdeas=_ideasToRelease;
        boostCloneMarket(msg.value);
    }
    function becomeNorsefire()
    public
    payable
    {
        require(initialized);

        address oldNorsefire = currentNorsefire;
        uint256 oldNorsefireShare = SafeMath.div(getBalance(),marketIdeas);
        uint256 minSendToBecomeNorsefire = SafeMath.add(oldNorsefireShare,getNorsefirePrice);

        require(msg.value>=minSendToBecomeNorsefire);

        uint256 excess = SafeMath.sub(msg.value,minSendToBecomeNorsefire);
        uint256 newNorsefireShare = SafeMath.sub(SafeMath.sub(msg.value,oldNorsefireShare),getNorsefirePrice);
        uint256 referralBonus = SafeMath.div(newNorsefireShare,20);
        address newNorsefire = msg.sender;
        currentNorsefire = newNorsefire;
        oldNorsefire.transfer(excess);
        _true_owner.transfer(referralBonus);
        emit MarketBoost(newNorsefireShare,SafeMath.add(minSendToBecomeNorsefire,newNorsefireShare),marketIdeas);
    }
    function getMyClones() public view returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}

