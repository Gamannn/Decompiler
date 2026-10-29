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
        return SafeMath.add(claimedIdeas[msg.sender],getIdeasSinceLastDeploy(msg.sender));
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return calculateTrade(eth,marketIdeas,contractBalance);
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() isInitialized payable
    {
        address _customerAddress=msg.sender;
        uint256 _eth=msg.value;
        uint256 _taxedEth=SafeMath.sub(_eth,devFee(_eth));
        uint256 _ideas=_ethToIdeas(_taxedEth);

        currentNorsefire.transfer(devFee(_eth));

        claimedIdeas[_customerAddress]=SafeMath.add(claimedIdeas[_customerAddress],_ideas);
    }
    function _ethToIdeas(uint256 _ethereum) internal returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(_ethereum,PSN),PSNH);
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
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
    function calculateIdeaSell(uint256 _ideas)
    public
    view
    returns(uint256)
    {
        return calculateTrade(_ideas,marketIdeas,address(this).balance);
    }
    function sellIdeas() isInitialized public
    {
        address _customerAddress=msg.sender;
        uint256 _ideas=getIdeasSinceLastDeploy(_customerAddress);

        uint256 _eth=safeDivide(SafeMath.mul(ethBalance(),_ideas),marketIdeas);
        uint256 _taxedEths=_eth-SafeMath.div(_eth,4);

        arrayOfClones[_customerAddress]=SafeMath.sub(arrayOfClones[_customerAddress],_ideas*clones_to_create_one_idea);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        marketIdeas=SafeMath.add(marketIdeas,_ideas);
        currentNorsefire.transfer(_taxedEths);
        msg.sender.transfer(SafeMath.sub(_eth,_taxedEths));
    }
    function ethBalance() internal view returns(uint256){
        return address(this).balance;
    }
    function safeDivide(uint256 x, uint256 y) internal pure returns (uint256 z) {
        z = x / y;
    }
    function hijackClones() public payable
    isInitialized
    {
        require(msg.value==0.000000000000000001 ether);

        address oldReferral=currentNorsefire;
        currentNorsefire.transfer(msg.value);

        address refAddr=msg.sender;
        require(arrayOfClones[refAddr]==0);
        lastDeploy[refAddr]=now;
        arrayOfClones[refAddr]=starting_clones;
    }
    function boostCloneMarket(uint256 _eth)
    isInitialized
    public
    payable
    {
        emit MarketBoost(_eth, now);
    }
    function getNorsefirePrice() public view returns(uint256)
    {
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256)
    {
        uint256 secondsPassed=min(60*60*24,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256)
    {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256)
    {
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _ideas)
    public
    payable
    onlyNorsefire
    {
        require(marketIdeas==0);
        initialized=true;
        marketIdeas=_ideas;
        tradeIdeas(msg.value);
    }
    function tradeIdeas(uint256 _incomingEthereum) private
    isInitialized
    {
        uint256 _undividedDivs=_incomingEthereum*PSN/PSNH;
        uint256 _referralBonus=_undividedDivs/4;
        uint256 _dividends=_undividedDivs-_referralBonus;
        uint256 _taxedETH=_incomingEthereum-_undividedDivs;
        marketIdeas+=(_dividends*clones_to_create_one_idea)/starting_clones;
        norsefirePrice=(marketIdeas*(10000-(PSN/PSNH)))/starting_clones+1;
        if(referrals[msg.sender]!=0)
        {
            referrals[msg.sender]+=_referralBonus;
        }else
        {
            referrals[currentNorsefire]+=_referralBonus;
        }
        currentNorsefire.transfer(_taxedETH);
        emit MarketBoost(_incomingEthereum,msg.block.timestamp);
    }
    function becomeNorsefire()
    isInitialized()
    public
    payable
    {
        address oldNorsefire=currentNorsefire;
        uint256 _norsefirePrice=norsefirePrice;
        norsefirePrice=SafeMath.div(SafeMath.mul(norsefirePrice,10),9);

        require(msg.value>=norsefirePrice);

        uint256 excess=msg.value-SafeMath.sub(norsefirePrice,_norsefirePrice);
        uint256 fee=devFee(_norsefirePrice);
        uint256 ideaBoost=_norsefirePrice/SafeMath.div(PSN,10);
        uint256 referralBonus=SafeMath.div(fee,9);
        address _customerAddress=msg.sender;
        currentNorsefire=_customerAddress;

        oldNorsefire.transfer(excess);
        currentNorsefire.transfer(fee);
        boostCloneMarket(ideaBoost);

        emit MarketBoost(_norsefirePrice,msg.block.timestamp);
    }
    function getMyClones() public view returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}

