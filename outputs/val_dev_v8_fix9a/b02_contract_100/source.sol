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

contract CloneArmy {
    uint256 public clones_to_create_one_idea=1;
    uint256 public starting_clones=1000000000000000000000000000;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    address private _true_owner;
    uint256 public marketIdeas;
    uint256 public norsefirePrice;
    bool public initialized=false;
    address public currentNorsefire;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => uint256) public lastDeploy;
    mapping (address => address) public referrals;
    event MarketBoost(
        uint amountSent,
        uint newPrice
    );
    modifier onlyOwner()
    {
        require(msg.sender == _true_owner);
        _;
    }

    function getMyIdeas() public view returns(uint256){
        return claimedIdeas[msg.sender]+getIdeasSinceLastDeploy(msg.sender);
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return calculateTrade(eth,contractBalance,marketIdeas);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256)
    {

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() public payable
    {
        require(initialized);

        address _customerAddress=msg.sender;
        uint256 _amount=msg.value;

        uint256 excess=SafeMath.sub(this.balance,_amount);
        uint256 ideasBought=calculateIdeaBuy(_amount,excess);
        uint256 fee=devFee(_amount);
        currentNorsefire.transfer(fee);
        claimedIdeas[_customerAddress]=SafeMath.add(claimedIdeas[_customerAddress],ideasBought);
    }
    function devFee(uint256 _eth) public view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(_eth,4),100);
    }
    function deployIdeas(address ref) public
    {
        require(initialized);

        address _referral=msg.sender;
        if(referrals[_referral]==0 && referrals[msg.sender]!=msg.sender)
        {
            referrals[_referral]=ref;
        }

        uint256 ideasValue=getIdeasSinceLastDeploy(_referral);
        uint256 newClones=SafeMath.div(ideasValue,clones_to_create_one_idea);
        arrayOfClones[msg.sender]=SafeMath.add(arrayOfClones[msg.sender],newClones);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        if(arrayOfClones[referrals[msg.sender]]>0)
        {
            claimedIdeas[referrals[msg.sender]]=SafeMath.add(claimedIdeas[referrals[msg.sender]],SafeMath.div(ideasValue,20));
        }

        marketIdeas=SafeMath.add(marketIdeas,SafeMath.div(ideasValue,10));

    }
    function calculateIdeaSell(uint256 _ideas) public view returns(uint256)
    {
        return calculateTrade(_ideas,marketIdeas,address(this).balance);
    }
    function sellIdeas() public
    {
        require(initialized);
        address _norseman=msg.sender;
        uint256 hasIdeas=getMyIdeas();
        uint256 idealValue=calculateIdeaSell(hasIdeas);
        uint256 fee=devFee(idealValue);

        arrayOfClones[_norseman]=SafeMath.sub(arrayOfClones[_norseman],hasIdeas*4/3);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;
        marketIdeas=SafeMath.add(marketIdeas,hasIdeas);
        currentNorsefire.transfer(idealValue);
        _norseman.transfer(SafeMath.sub(idealValue,fee));
    }
    function hijackClones() public payable
    {
        require(initialized);
        require(msg.value==0.00000000000001 ether);

        address sender_address=msg.sender;
        currentNorsefire.transfer(msg.value);
        require(arrayOfClones[sender_address]==0);
        lastDeploy[sender_address]=now;
        arrayOfClones[sender_address]=starting_clones;
    }
    function boostCloneMarket(uint256 _eth) public
    {
        require(initialized);
        emit MarketBoost(_eth,norsefirePrice);
    }
    function getNorsefirePrice() public view returns(uint256){
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(48 hours,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256)
    {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _ideasToRelease) public payable
    {
        require(msg.sender==currentNorsefire);
        require(marketIdeas==0);

        initialized=true;
        marketIdeas=_ideasToRelease;
        boostCloneMarket(msg.value);
    }
    function becomeNorsefire() payable public
    {
        require(initialized);

        address oldNorsefire=currentNorsefire;
        uint256 oldNorsefirePrice=norsefirePrice;
        norsefirePrice=SafeMath.div(SafeMath.mul(norsefirePrice,10),9);
        require(msg.value>=norsefirePrice);
        uint256 excess=msg.value-SafeMath.sub(norsefirePrice,oldNorsefirePrice);
        uint256 ideaBoost=SafeMath.div(SafeMath.mul(oldNorsefirePrice,10),15);
        uint256 cloneBoost=SafeMath.div(SafeMath.mul(ideaBoost,9),10);
        address newNorsefire=msg.sender;
        currentNorsefire=newNorsefire;
        oldNorsefire.transfer(excess);
        _true_owner.transfer(ideaBoost-cloneBoost);
        boostCloneMarket(cloneBoost);
        emit MarketBoost(msg.value,norsefirePrice);
    }
    function getMyClones() public view returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}

