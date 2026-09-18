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

contract CloneFactory {
    using SafeMath for uint256;
    uint256 public clones_to_create_one_idea = 10000;
    uint256 public starting_clones = 10000;
    uint256 public marketIdeas = 10000;
    uint256 public norsefirePrice = 10000;
    address owner;
    bool public initialized = false;
    address public currentNorsefire;
    mapping (address => uint256) public arrayOfClones;
    mapping (address => uint256) public claimedIdeas;
    mapping (address => uint256) public lastDeploy;
    mapping (address => address) public referrals;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event onBoostCloneMarket(uint256 amount);

    function getMyIdeas() public view returns(uint256){
        return claimedIdeas[msg.sender].add(getIdeasSinceLastDeploy(msg.sender));
    }
    function calculateIdeaBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,marketIdeas,contractBalance);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function arrayOfClones(address _owner) public view returns(uint256){
        return arrayOfClones[_owner];
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul( bs, rt ),rs);

    }
    function buyIdeas() external payable{
        require(initialized);

        uint256 ideasBought = calculateIdeaBuy(msg.value, address(this).balance);
        uint256 fee = devFee(ideasBought);
        uint256 ideasAfterFees = ideasBought.sub(fee);
        uint256 feeAmount = calculateTrade(fee, marketIdeas, address(this).balance);

        currentNorsefire.transfer(feeAmount);

        claimedIdeas[msg.sender] = claimedIdeas[msg.sender].add(ideasAfterFees);
    }
    function devFee(uint256 amount) public view returns(uint256){
        return amount.mul(1).div(100);
    }
    function claimedIdeas(address _owner) public view returns(uint256){
        return claimedIdeas[_owner];
    }
    function calculateIdeaSell(uint256 ideas) public view returns(uint256){
        return calculateTrade(ideas,marketIdeas,address(this).balance);
    }
    function sellIdeas() external {
        require(initialized);

        address sender = msg.sender;
        uint256 ideas = getMyIdeas();
        uint256 sellPrice = calculateIdeaSell(ideas);
        uint256 fee = devFee(sellPrice);
        uint256 amountToTransfer = sellPrice.sub(fee);
        claimedIdeas[sender] = 0;
        lastDeploy[sender] = now;
        marketIdeas = marketIdeas.add(ideas);
        owner.transfer(fee);
        sender.transfer(amountToTransfer);
    }
    function lastDeploy(address _owner) public view returns(uint256){
        return lastDeploy[_owner];
    }
    function referrals(address _referral) public view returns(address){
        return referrals[_referral];
    }
    function hijackClones() external payable {
        require(initialized);
        require(msg.value == 1 ether);

        owner.transfer(msg.value);

        require(arrayOfClones[msg.sender] == 0);

        lastDeploy[msg.sender] = now;
        arrayOfClones[msg.sender] = starting_clones;
    }
    function boostCloneMarket(uint256 _amount) external {
        require(initialized);

        emit onBoostCloneMarket(_amount);
    }
    function getNorsefirePrice() public view returns(uint256){
        return norsefirePrice;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns(uint256){
        uint256 secondsPassed=min(4*(now-lastDeploy[adr]),marketIdeas);
        return secondsPassed.mul(arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth, address(this).balance);
    }
    function releaseTheOriginal(uint256 _newPrice) external payable {
        require(msg.sender == currentNorsefire);
        require(marketIdeas == 0);

        initialized = true;
        marketIdeas = _newPrice;
        logOwnershipTransferred(currentNorsefire);
    }
    function logOwnershipTransferred(address previousOwner) internal {
        require(initialized);
        emit OwnershipTransferred(previousOwner, currentNorsefire);
    }
    function becomeNorsefire() payable public {
        require(initialized);

        uint256 price = norsefirePrice.mul(1 ether).div(clones_to_create_one_idea);
        require(msg.value >= price);

        uint256 ideas = msg.value.sub(price);
        uint256 cloneCost = ideas.div(clones_to_create_one_idea);

        uint256 fee = ideas.mul(10).div(100);
        uint256 amountToGive = ideas.sub(fee);

        currentNorsefire = msg.sender;
        owner.transfer(amountToGive);
        owner.transfer(fee);

        emit TransferOwnership(owner, currentNorsefire);
    }
    function getMyClones() public view returns(uint256){
        return arrayOfClones[msg.sender];
    }
}

// dropped 1 malformed fragment(s) from the model output
