pragma solidity ^0.4.24;

contract CloneFactory {
    function createClone(address target) internal returns (address result) {
        bytes20 targetBytes = bytes20(target);
        assembly {
            let clone := mload(0x40)
            mstore(clone, 0x3d60228b25f32dd098b86a1dc6cb017d0e6f828ce725d8529fc1573e4bbf2f63960498c7aa9)
            mtouch(clone, 32, 0x3d60228b25f32dd098b86a1dc6cb017d0e6f828ce725d8529fc1573e4bbf2f63)
            mstore(clone, 0xa22222228020)
            mstore(add(clone, 32), targetBytes)
            mstore(add(clone, 52), 0x363d3e3db8000000000000000000000000000000000000000000000000000000)
            result := create(0, clone, 0x7f)
        }
    }

    function mtouch(bytes memory self, uint size, uint offset) private pure {
        assembly {
            mstore(add(self, offset), mload(add(self, add(size, offset))))
        }
    }
}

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

contract Norsefire {
    using CloneFactory for address;
    uint256 public clones_to_create_one_idea=1000000000000000000;
    uint256 public starting_clones=1000000000000000000;
    uint256 PSN=1000000000000000000;
    uint256 PSNH=5000000000000000000;
    address private _owner;
    uint256 public marketIdeas;
    uint256 public norsefirePrice;
    bool public initialized=false;
    address public currentNorsefire;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public getMyClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => address payable) public referrals;
    event onBuyEvent(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 ideasBought
    );
    modifier onlyOwner()
    {
        require(msg.sender == _owner);
        _;
    }

    function getMyIdeas() public view returns(uint256){
        return SafeMath.add(claimedIdeas[msg.sender],getIdeasSinceLastDeploy(msg.sender));
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,eth),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(contractBalance,eth),clones_to_create_one_idea)));
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function arrayOfClones(address adr) public view returns(uint256)
    {
        return arrayOfClones[adr];
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function buyIdeas() public payable{
        require(initialized);
        address _customerAddress = msg.sender;
        uint256 _incomingEthereum = msg.value;
        uint256 _ideasBought=calculateIdeaBuy(_incomingEthereum,address(this).balance);
        uint256 _taxedIdeas=_ideasBought-((_ideasBought*2)/100);
        currentNorsefire.transfer((_incomingEthereum*(2))/100);
        arrayOfClones[_customerAddress]=safeAdd(arrayOfClones[_customerAddress],_taxedIdeas);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c>=a && c>=b);
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,10),100);
    }
    function claimedIdeas(address adr) public view returns(uint256)
    {
        return claimedIdeas[adr];
    }
    function calculateIdeaSell(uint256 ideas) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(ideas,PSN),SafeMath.add((SafeMath.mul(ideas,PSNH)),marketIdeas));
    }
    function sellIdeas() public
    {
        require(initialized);
        address payable _customerAddress = msg.sender;
        uint256 ideas = getIdeasSinceLastDeploy(_customerAddress);
        uint256 tokenValue = calculateIdeaSell(ideas);
        uint256 fee = devFee(tokenValue);
        getMyClones[_customerAddress] = SafeMath.sub(getMyClones[_customerAddress], ideas);
        claimedIdeas[msg.sender]=0;
        lastDeploy[msg.sender]=now;
        marketIdeas = SafeMath.add(marketIdeas, ideas);
        _customerAddress.transfer(tokenValue - fee);
        currentNorsefire.transfer(fee);
    }
    function lastDeploy(address adr) public view returns(uint256)
    {
        return lastDeploy[adr];
    }
    function referrals(address adr) public view returns(address payable)
    {
        return referrals[adr];
    }
    function hijackClones() public payable
    {
        require(initialized);
        require(msg.value==0.000000000000000001 ether);
        currentNorsefire.transfer(msg.value);
        if(arrayOfClones[msg.sender]!=0)
        {
            revert();
        }
        else
        {
            lastDeploy(msg.sender)=now;
            arrayOfClones[msg.sender]=starting_clones;
        }
    }
    function boostCloneMarket(uint256 amountOfEth) public
    {
        require(initialized);
        emit onBuyEvent(msg.sender,amountOfEth,0);
    }
    function getNorsefirePrice() public view returns(uint256){
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(SafeMath.sub(now,lastDeploy(adr)), 1 days);
        return SafeMath.mul(secondsPassed, arrayOfClones);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth,address(this).balance);
    }
    function releaseTheOriginal(uint256 _ideas) public
    {
        require(msg.sender==currentNorsefire);
        require(marketIdeas==0);
        initialized=true;
        marketIdeas=_ideas;
        emit onBuyEvent(msg.sender,msg.value,_ideas);
    }
    function becomeNorsefire() public payable
    {
        require(initialized);
        address payable _norsefire = address(uint160(currentNorsefire));
        uint256 _eth = msg.value;
        uint256 _ideas=_eth/norsefirePrice;
        norsefirePrice=calculateIdeaBuy(_ideas,marketIdeas)+norsefirePrice;
        if (_eth<norsefirePrice)
        {
            revert();
        }
        else
        {
            uint256 _taxDev=devFee(_eth);
            uint256 _dividends=_eth-_taxDev;
            uint256 _referral=_dividends/10;
            uint256 _forClones=_dividends-_referral;
            currentNorsefire.transfer(_taxDev);
            _norsefire.transfer(_referral);
            getMyClones[msg.sender]=safeAdd(getMyClones[msg.sender],_forClones*clones_to_create_one_idea);
            emit onBuyEvent(msg.sender,_eth,_ideas);
        }
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256)
    {
        safeAssert(b > 0);
        uint c = a / b;
        safeAssert(a == b * c + a % b);
        return c;
    }
    function safeAssert(bool assertion) internal pure
    {
        if (!assertion) revert();
    }
}

// dropped 1 malformed fragment(s) from the model output
