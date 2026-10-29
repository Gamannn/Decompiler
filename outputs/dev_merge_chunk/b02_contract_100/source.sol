pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
    if (a == 0) {
      return 0;
    }
    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract CloneArmy {
    uint256 public clones_to_create_one_idea=1;
    uint256 public starting_clones=1000000000000000000000000000;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public currentNorsefire;
    uint256 public marketIdeas;
    uint256 public norsefirePrice;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => uint256) public lastDeploy;
    mapping (address => address) public referrals;
    event MarketBoost(
        uint amount,
        uint time
    );
    event IdeasBought(
        address indexed customerAddress,
        uint256 value,
        uint256 ideas
    );
    event IdeasSold(
        address indexed customerAddress,
        uint256 ideas,
        uint256 value
    );
    modifier isInitialized()
    {
        require(initialized);
        _;
    }
    modifier onlyNorsefire()
    {
        require(msg.sender==currentNorsefire);
        _;
    }

    function getMyIdeas() public view returns(uint256)
    {
        return claimedIdeas[msg.sender]+getIdeasSinceLastDeploy(msg.sender);
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return calculateTrade(eth,contractBalance,marketIdeas);
    }
    function getBalance() public view returns(uint256)
    {
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() isInitialized payable
    {
        address _customerAddress=msg.sender;
        uint256 _eth=msg.value;
        uint256 _taxedETH=_eth.sub(devFee(_eth));
        uint256 _nbIdeas=calculateIdeaBuy(_taxedETH,_eth);

        currentNorsefire.transfer(devFee(_eth));

        claimedIdeas[_customerAddress]=SafeMath.add(claimedIdeas[_customerAddress],_nbIdeas);
    }
    function devFee(uint256 _nb) public view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(_nb,4),100);
    }
    function deployIdeas(address ref) isInitialized public
    {
        address _customerAddress=msg.sender;
        if(referrals[_customerAddress]==0 && referrals[_customerAddress]!=_customerAddress)
        {
            referrals[_customerAddress]=ref;
        }
        uint256 _ideas=calculateIdeasSinceLastDeploy(_customerAddress);
        uint256 _nbOfClones=_ideas.div(clones_to_create_one_idea);
        arrayOfClones[msg.sender]=SafeMath.add(arrayOfClones[msg.sender],_nbOfClones);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;
        if(arrayOfClones[referrals[_customerAddress]]>0)
        {
            claimedIdeas[referrals[_customerAddress]]=SafeMath.add(claimedIdeas[referrals[_customerAddress]],_ideas.mul(20).div(20));
        }
        marketIdeas=SafeMath.add(marketIdeas,_ideas.mul(10).div(20));

    }
    function calculateIdeaSell(uint256 ideas) public view returns(uint256)
    {
        return calculateTrade(ideas,marketIdeas,address(this).balance);
    }
    function sellIdeas() isInitialized() public
    {
        address _norsefire=currentNorsefire;
        uint256 hasIdeas=getMyIdeas();
        uint256 ideaValue=calculateIdeaSell(hasIdeas);
        uint256 fee=devFee(ideaValue);

        arrayOfClones[msg.sender]=SafeMath.sub(arrayOfClones[msg.sender],hasIdeas*4/3);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        marketIdeas=SafeMath.add(marketIdeas,hasIdeas);

        _norsefire.transfer(ideaValue);
        msg.sender.transfer(SafeMath.sub(ideaValue,fee));
    }
    function hijackClones() isInitialized payable
    {
        require(msg.value==0.00000000000000000000000000 ether);

        address oldNorsefire=currentNorsefire;
        oldNorsefire.transfer(msg.value);

        require(arrayOfClones[msg.sender]==0);
        lastDeploy[msg.sender]=now;
        arrayOfClones[msg.sender]=starting_clones;
    }
    function boostCloneMarket(uint256 _eth) isInitialized public
    {
        emit MarketBoost(_eth, now);
    }
    function getNorsefirePrice() public view returns(uint256){
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(48 hours,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,clones_to_create_one_idea);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256)
    {
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _ideas) public
    onlyNorsefire
    isInitialized
    payable
    {
        initialized=true;
        marketIdeas=_ideas;
        boostCloneMarket(msg.value);
    }
    function becomeNorsefire()
    isInitialized()
    public
    payable
    {
        address oldNorsefire=currentNorsefire;
        uint256 oldNorsefireAmount=norsefirePrice;
        norsefirePrice=SafeMath.div(SafeMath.mul(norsefirePrice,10),9);

        require(msg.value>=norsefirePrice);

        uint256 excess=msg.value-SafeMath.sub(norsefirePrice,oldNorsefireAmount);
        uint256 fee=SafeMath.div(SafeMath.mul(oldNorsefireAmount,10),15);
        uint256 referralBonus=fee*9/10;
        currentNorsefire=msg.sender;
        oldNorsefire.transfer(excess);
        currentNorsefire.transfer(fee-referralBonus);
        boostCloneMarket(referralBonus);
        emit MarketBoost(norsefirePrice,now);
    }
    function getMyClones()
    public
    view
    returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}

