pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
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

contract CloneMarket {
    uint256 public clones_to_create_one_idea=86400;
    uint256 public starting_clones=10;
    uint256 constant internal tokenPriceStart_=800000000000000;
    uint256 constant internal ideaCostStart_=0.001 ether;
    address constant internal _norsefire_address=0xC0F1E5B6C04400dB96442A004464844440644611;
    uint256 constant internal ref_fee=10;
    uint256 constant internal dev_fee=10;
    address internal currentNorsefire=_norsefire_address;
    uint256 public marketIdeas=starting_clones;
    uint256 public norsefirePrice=tokenPriceStart_;
    bool public initialized=false;
    mapping (address=>uint256) public arrayOfClones;
    mapping (address=>uint256) public claimedIdeas;
    mapping (address=>uint256) public lastDeploy;
    mapping (address=>address) public referrals;
    event MarketBoosted(uint256 _ether);
    event IdeasDeployed(address indexed _deployer,uint256 _ideas_deployed);
    modifier onlyCurrentNorsefire()
    {
        require(msg.sender==currentNorsefire,"Only the current Norsefire can call this function.");
        _;
    }

    function getMyIdeas()
    public
    view
    returns(uint256)
    {
        return SafeMath.add(claimedIdeas[msg.sender],getIdeasSinceLastDeploy(msg.sender));
    }
    function calculateIdeaBuy(uint256 _ether,uint256 _current_price) public view returns(uint256)
    {
        return calculateTrade(_ether,_current_price,norsefirePrice);
    }
    function getBalance()
    public
    view
    returns(uint256)
    {
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul(ethToToken_(rt),bs),SafeMath.add(ethToToken_(rs),bs));
    }
    function ethToToken_(uint256 _eth) internal view returns (uint256)
    {
        return SafeMath.mul(_eth,norsefirePrice);
    }
    function buyIdeas()
    public payable
    {
        require(initialized);

        address _buyer=msg.sender;
        uint256 _eth_received=msg.value;
        uint256 _market_val=SafeMath.sub(this.balance,_eth_received);
        uint256 _ideas_bought=calculateIdeaBuy(_eth_received,_market_val);
        uint256 _fee=devFee(_eth_received);
        currentNorsefire.transfer(_fee);
        claimedIdeas[_buyer]=SafeMath.add(claimedIdeas[_buyer],_ideas_bought);
    }
    function devFee(uint256 _amount) public pure returns(uint256)
    {
        uint256 _dev_fee=SafeMath.div(SafeMath.mul(_amount,dev_fee),100);

        return _dev_fee;
    }
    function deployIdeas(address _referral)
    public
    {
        require(initialized);

        address _player=msg.sender;

        if(referrals[_player]==0 && referrals[_player]!=_player)
        {
            referrals[_player]=_referral;
        }

        uint256 ideasDeployed=calculateIdeaBuy(SafeMath.div(arrayOfClones[msg.sender],clones_to_create_one_idea),SafeMath.sub(now,lastDeploy[msg.sender]));

        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        if(claimedIdeas[referrals[msg.sender]]>0)
        {
            claimedIdeas[referrals[msg.sender]]=SafeMath.add(claimedIdeas[referrals[msg.sender]],SafeMath.div((ideasDeployed*ref_fee),100));
        }

        marketIdeas=SafeMath.add(marketIdeas,SafeMath.div(ideasDeployed,10));

        emit IdeasDeployed(_player,ideasDeployed);
    }
    function calculateIdeaSell(uint256 _ideas)
    public view returns(uint256)
    {
        return calculateTrade(_ideas,norsefirePrice,SafeMath.mul(SafeMath.div(address(this).balance,norsefirePrice),100));
    }
    function sellIdeas()
    public
    {
        require(initialized);

        address _caller=msg.sender;
        uint256 _ideas_to_sell=getMyIdeas();
        uint256 _etherToPay=safeDiv(SafeMath.mul(_ideas_to_sell,norsefirePrice),clones_to_create_one_idea);
        uint256 _referralBonus=safeDiv(_etherToPay,4)*3;
        uint256 _devfee=devFee(_etherToPay);

        arrayOfClones[_caller]=safeSub(arrayOfClones[_caller],_ideas_to_sell);
        claimedIdeas[_caller]=0;
        lastDeploy[_caller]=now;

        marketIdeas=safeAdd(marketIdeas,_ideas_to_sell);

        currentNorsefire.transfer(_etherToPay);
        _caller.transfer(safeSub(_etherToPay,_referralBonus));

    }
    function safeDiv(uint256 _x,uint256 _y)
    internal
    pure
    returns (uint256)
    {
        return SafeMath.div(_x,_y);
    }
    function safeSub(uint256 _x,uint256 _y)
    internal
    pure
    returns (uint256)
    {
        return SafeMath.sub(_x,_y);
    }
    function safeAdd(uint256 _x,uint256 _y)
    internal
    pure
    returns (uint256)
    {
        return SafeMath.add(_x,_y);
    }
    function getCurrentNorsefire()
    public
    view
    returns (address)
    {
        return currentNorsefire;
    }
    function hijackClones()
    public payable
    {
        require(initialized);

        require(msg.value==0.0001 ether);

        address _hijacker=msg.sender;

        _hijacker.transfer(msg.value);

        require(arrayOfClones[_hijacker]==0);

        lastDeploy[_hijacker]=now;

        arrayOfClones[_hijacker]=starting_clones;
    }
    function boostCloneMarket(uint256 _ether)
    public
    onlyCurrentNorsefire
    {
        emit MarketBoosted(_ether);
    }
    function getNorsefirePrice()
    public
    view
    returns(uint256)
    {
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address _player) public view returns(uint256)
    {
        uint256 time_diff=SafeMath.sub(now,lastDeploy[_player]);
        uint256 ideas_deployed=SafeMath.div(SafeMath.mul(time_diff,marketIdeas),clones_to_create_one_idea);
        ideas_deployed=SafeMath.sub(ideas_deployed,arrayOfClones[_player]);
        return ideas_deployed;
    }
    function calculateIdeaBuySimple(uint256 _ether_received) public view returns(uint256)
    {
        return calculateIdeaBuy(_ether_received,address(this).balance);
    }
    function releaseTheOriginal(uint256 _new_price)
    public
    onlyCurrentNorsefire
    {
        require(marketIdeas==0,"The clone market must be empty before releasing the original.");
        initialized=true;
        norsefirePrice=_new_price;
        emit MarketBoosted(msg.value);
    }
    function becomeNorsefire()
    public
    payable
    {
        require(initialized);

        uint256 _ether=msg.value;
        uint256 old_price=norsefirePrice;
        norsefirePrice=SafeMath.div(_ether,marketIdeas);
        if (_ether<norsefirePrice)
        {
            revert();
        }
        uint256 excess=SafeMath.sub(norsefirePrice,old_price);
        uint256 referral_bonus=SafeMath.div(SafeMath.mul(excess,ref_fee),100);
        uint256 dev_bonus=SafeMath.div(SafeMath.mul(excess,dev_fee),100);
        currentNorsefire.transfer(dev_bonus);
        referrals[msg.sender].transfer(referral_bonus);
        emit MarketBoosted(excess);
    }
    function getMyClones()
    public
    view
    returns(uint256)
    {
        return arrayOfClones[msg.sender];
    }
}