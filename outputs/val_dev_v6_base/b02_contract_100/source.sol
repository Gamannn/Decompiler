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

contract Norsefire {
    uint256 public clones_to_create_one_idea=10;
    uint256 public starting_clones=1000;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    address private _current_norsefire_address;
    uint256 public marketIdeas;
    uint256 public norsefirePrice;
    bool public initialized=false;
    address public currentNorsefire;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => uint256) public lastDeploy;
    mapping (address => address) public referrals;
    event onNewNorsefire(
        address indexed player,
        uint256 timestamp,
        uint256 amountOfIdeas,
        uint256 priceInWei
    );
    event onIdeasBought(
        address indexed player,
        uint256 timestamp,
        uint256 amountOfIdeas,
        uint256 priceInWei
    );
    event onIdeasSold(
        address indexed player,
        uint256 timestamp,
        uint256 amountOfIdeas,
        uint256 priceInWei
    );
    modifier isInitialized(){
        require(initialized);
        _;
    }
    modifier onlyCurrentNorsefire(){
        require(msg.sender==currentNorsefire);
        _;
    }
    event onBoostCloneMarket(address player,uint256 amountOfIdeas);

    function getMyIdeas()
    public
    view
    returns(uint256)
    {
        return SafeMath.add(claimedIdeas[msg.sender],getIdeasSinceLastDeploy(msg.sender));
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateIdeaBuySimple(SafeMath.div(eth,norsefirePrice));
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas()
    isInitialized()
    public
    payable
    {
        address _customerAddress=msg.sender;
        uint256 _eth=msg.value;
        uint256 _taxedEth=SafeMath.sub(_eth,devFee(_eth));
        uint256 ideas_bought=getIdeasForEth(_taxedEth);

        currentNorsefire.transfer(devFee(_eth));

        claimedIdeas[_customerAddress]=SafeMath.add(claimedIdeas[_customerAddress],ideas_bought);
    }
    function devFee(uint256 amountOfEth) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amountOfEth,4),100);
    }
    function deployIdeas(address referrer) public isInitialized{
        address player=msg.sender;
        if(referrals[player]==0 && referrals[player]!=player){
            referrals[player]=referrer;
        }
        uint256 ideasToMint=calculateIdeaBuy(SafeMath.div(arrayOfClones[player],clones_to_create_one_idea));
        uint256 ideasBought=SafeMath.div(ideasToMint,clones_to_create_one_idea);
        arrayOfClones[player]=SafeMath.add(arrayOfClones[player],ideasBought);
        claimedIdeas[player]=0;
        lastDeploy[player]=now;
        if(arrayOfClones[referrals[player]]>0){
            uint256 referralBonus=SafeMath.div(ideasToMint,20);
            claimedIdeas[referrals[player]]=SafeMath.add(claimedIdeals[referrals[player]],referralBonus);
        }
        marketIdeas=SafeMath.add(marketIdeas,SafeMath.div(ideasToMint,10));
    }
    function calculateIdeaSell(uint256 ideas) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(ideas,norsefirePrice),SafeMath.add((SafeMath.mul(ideas,PSN)/PSNH),norsefirePrice));
    }
    function sellIdeas()
    isInitialized()
    public
    {
        address _playerAddress=msg.sender;
        uint256 _amountOfIdeas=getIdeasSinceLastDeploy(_playerAddress);

        uint256 _ideasValue=calculateIdeaSell(_amountOfIdeas);
        uint256 _taxedIdeas=_ideasValue-(SafeMath.div(SafeMath.mul(_ideasValue,4),100));

        arrayOfClones[_playerAddress]=SafeMath.sub(arrayOfClones[_playerAddress],_amountOfIdeas);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;

        marketIdeas=SafeMath.add(marketIdeas,_amountOfIdeas);

        currentNorsefire.transfer(_taxedIdeas);

        msg.sender.transfer(SafeMath.sub(_ideasValue,_taxedIdeas));
    }
    function hijackClones()
    isInitialized()
    payable
    public
    {
        require(msg.value==0.000000000000000001 ether);

        address payable _norsefire_address = address(uint160(currentNorsefire));
        _norsefire_address.transfer(msg.value);

        address _player_address=msg.sender;
        require(arrayOfClones[_player_address]==0);
        lastDeploy[_player_address]=now;
        arrayOfClones[_player_address]=starting_clones;
    }
    function boostCloneMarket(uint256 _amountOfIdeas) public isInitialized{
        emit onBoostCloneMarket(msg.sender,_amountOfIdeas);
    }
    function getNorsefirePrice()
        public
        view
        returns(uint256)
    {
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(24 hours,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 _amount_of_ideas) public payable
    onlyCurrentNorsefire()
    {
        require(marketIdeas == 0);
        initialized = true;
        marketIdeas=_amount_of_ideas;
        payDevFee(msg.value);
    }
    function payDevFee(uint256 _eth) private
    {
        if(!initialized)revert();
        emit onNewNorsefire(currentNorsefire,msg.block.timestamp,_eth,norsefirePrice);
    }
    function becomeNorsefire()
    isInitialized()
    public
    payable
    {
        address oldNorsefire=currentNorsefire;
        uint256 _marketIdeas=marketIdeas;
        uint256 _norsefirePrice=norsefirePrice;
        require(msg.value>=_norsefirePrice);

        uint256 ideas_bought=SafeMath.div(msg.value,_norsefirePrice);
        uint256 ideas_bought_minus_fees=SafeMath.sub(ideas_bought, SafeMath.div(SafeMath.mul(ideas_bought,10),100));
        uint256 fees=SafeMath.sub(ideas_bought, ideas_bought_minus_fees);
        currentNorsefire=msg.sender;

        oldNorsefire.transfer(fees);
        _current_norsefire_address.transfer(ideas_bought_minus_fees);
        boostCloneMarket(_marketIdeas);
        emit onNewNorsefire(currentNorsefire, now, ideas_bought, _norsefirePrice);
    }
    function getMyClones()
        public
        view
        returns(uint256)
    {
        return(arrayOfClones[msg.sender]);
    }
}

