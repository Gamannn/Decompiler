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
    uint256 public clones_to_create_one_idea=86400;
    uint256 public starting_clones=10;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public currentNorsefire;
    uint256 public marketIdeas;
    uint256 public norsefirePrice=0.001 ether;
    mapping (address => uint256) public getMyClones;
    mapping (address => uint256) public getMyIdeas;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => address) public referrals;
    mapping (address => uint256) public lastDeploy;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public sellIdeas;
    event OnTokenPurchase(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 tokensMinted,
        address referrer
    );
    modifier onlyOwner()
    {
        require(msg.sender==currentNorsefire);
        _;
    }

    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateIdeaBuySimple(eth);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() public payable{
        require(initialized);
        address _customerAddress=msg.sender;
        uint256 _incomingEthereum=msg.value;
        uint256 _undividedDividends=SafeMath.sub(_incomingEthereum,SafeMath.div(SafeMath.mul(_incomingEthereum,PSN),100));
        uint256 _referralBonus=SafeMath.div(SafeMath.mul(_undividedDividends,PSNH),100);
        uint256 _dividends=SafeMath.sub(_undividedDividends,_referralBonus);
        uint256 _taxedEthereum=_incomingEthereum-_undividedDividends;
        address _referrer=currentNorsefire;
        currentNorsefire.send(_referralBonus);
        getMyIdeas[_customerAddress]=SafeMath.add(getMyIdeas[_customerAddress],_dividends);
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function calculateIdeaSell(uint256 cloneAmount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(cloneAmount,marketIdeas),PSN);
    }
    function hijackClones() public payable
    {
        require(initialized);
        require(msg.value==0.0001 ether);
        address oldNorsefire=msg.sender;
        msg.sender.transfer(msg.value);
        require(arrayOfClones[oldNorsefire]==0);
        lastDeploy[msg.sender]=now;
        arrayOfClones[msg.sender]=starting_clones;
    }
    function boostCloneMarket(uint256 _amount) public
    onlyOwner()
    {
        emit OnTokenPurchase(msg.sender,_amount,address(0),address(0));
    }
    function getNorsefirePrice() public view returns(uint256){
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(clones_to_create_one_idea,SafeMath.sub(now,lastDeploy[adr]));
        return SafeMath.mul(secondsPassed,getMyClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth,this.balance);
    }
    function releaseTheOriginal(uint256 amount) public payable
    onlyOwner()
    {
        require(marketIdeas==0);
        initialized=true;
        marketIdeas=amount;
        buyIdeas();
    }
    function becomeNorsefire() public payable
    {
        require(initialized);
        address oldNorsefire=currentNorsefire;
        uint256 price=norsefirePrice;
        uint256 dividends=SafeMath.div(SafeMath.mul(price,PSN),PSNH);
        uint256 taxedEthereum=msg.value-dividends;
        require(taxEth>=price);

        currentNorsefire=msg.sender;
        oldNorsefire.transfer(dividends);
        currentNorsefire.transfer(taxEth);
        emit OnTokenPurchase(msg.sender,taxEth,SafeMath.div(SafeMath.mul(taxEth,PSN),PSNH-oldNorsefire),referrals[msg.sender]);
    }
}

// dropped 1 malformed fragment(s) from the model output
