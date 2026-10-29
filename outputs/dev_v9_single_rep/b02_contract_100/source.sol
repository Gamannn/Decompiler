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
    modifier onlyInitialized()
    {
        require(initialized);
        _;
    }

    function getMyIdeas() public view returns(uint256)
    {
        return myIdeas( msg.sender)+claimedIdeas[msg.sender];
    }
    function calculateIdeaBuy(uint256 eth,uint256 _now)
    public
    view
    returns(uint256)
    {
        return calculateTrade(eth,marketIdeas,_now);
    }
    function getBalance() public view returns(uint256)
    {
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256)
    {

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() public payable
    payable
    {
        require(initialized);

        address _buyer = msg.sender;
        uint256 _sent = msg.value;

        uint256 excess=SafeMath.sub(this.balance,_sent);
        uint256 _amountBeforeBoost=pureCalculateTrade(_sent,excess,getNorsefirePrice);
        uint256 _actualAmount=_amountBeforeBoost;

        uint256 _referralBonus=devFee(_actualAmount);
        currentNorsefire.transfer(_referralBonus);

        claimedIdeas[_buyer]=SafeMath.add(claimedIdeas[_buyer],_actualAmount);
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
    function calculateIdeaSell(uint256 _ideasToSell) public view returns(uint256)
    {
        return calculateTrade(_ideasToSell,marketIdeas,address(this).balance);
    }
    function sellIdeas()
    public
    onlyInitialized
    {
        address _caller=msg.sender;
        uint256 hasIdeas=myIdeas();
        uint256 ideaValue=calculateIdeaSell(hasIdeas);
        uint256 fee=devFee(ideaValue);

        arrayOfClones[_caller]=SafeMath.div(arrayOfClones[_caller],4)*3;
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;
        marketIdeas=SafeMath.add(marketIdeas,hasIdeas);
        currentNorsefire.transfer(fee);
        _caller.transfer(SafeMath.sub(ideaValue,fee));
    }
    function myTokens()
    public
    view
    returns(uint256)
    {
        return SafeMath.sub(balanceOf(msg.sender),lastDeploy[msg.sender]);
    }
    function balanceOf(address _player)
    internal
    view
    returns(uint256)
    {
        return SafeMath.div(arrayOfClones[_player]*marketIdeas,PSN);
    }
    function hijackClones()
    public
    payable
    {
        require(initialized);
        require(msg.value==0.000000000000000001 ether);

        address _player=msg.sender;
        currentNorsefire.transfer(msg.value);
        require(arrayOfClones[_player]==0);
        lastDeploy[_player]=now;
        arrayOfClones[_player]=clones_to_create_one_idea;
    }
    function boostCloneMarket(uint256 _eth)
    public
    payable
    {
        require(initialized);
        emit MarketBoost(_eth,getNorsefirePrice(),marketIdeas);
    }
    function getIdeasSinceLastDeploy(address _customer_address) public view returns(uint256)
    {
        uint256 secondsPassed=min(SafeMath.sub(now,lastDeploy[_customer_address]), 48 hours);
        return SafeMath.mul(secondsPassed,arrayOfClones[_customer_address]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256)
    {
        return a < b ? a : b;
    }
    function norsefirePrice()
    public
    view
    returns(uint256)
    {
        return getNorsefirePrice;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256)
    {
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _ideasToMint)
    public
    payable
    onlyTrueOwner
    {
        require(marketIdeas==0);
        initialized=true;
        marketIdeas=_ideasToMint;
        boostCloneMarket(msg.value);
    }
    function becomeNorsefire()
    public
    payable
    {
        require(initialized);

        address oldNorse = currentNorsefire;
        uint256 oldNorseShare = SafeMath.div(SafeMath.mul(getNorsefirePrice,msg.value),PSN);
        require(msg.value>=oldNorseShare);

        getNorsefirePrice = SafeMath.add(oldNorseShare,SafeMath.div(SafeMath.sub(getNorsefirePrice,oldNorseShare),20));
        currentNorsefire.transfer(SafeMath.sub(msg.value,oldNorseShare));

        _true_owner.transfer(oldNorseShare);

        boostCloneMarket(20);

        emit MarketBoost(msg.value,getNorsefirePrice,marketIdeas);
    }
    function getMyClones() public view returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}

