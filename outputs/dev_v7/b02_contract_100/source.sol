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

contract CloneFactory {
    using SafeMath for uint256;
    uint256 public clones_to_create_one_idea = 1000000000000000000;
    uint256 public starting_clones = 1000000000000000000;
    uint256 public marketIdeas = 1000000000000000000;
    uint256 public norsefirePrice = 1000000000000000000;
    address private _norsefire;
    uint256 private _current_norsefire_price;
    bool public initialized = false;
    address public currentNorsefire;
    mapping(address => uint256) public arrayOfClones;
    mapping(address => uint256) public claimedIdeas;
    mapping(address => uint256) public lastDeploy;
    mapping(address => address) public referrals;
    event IdeasBought(
        address indexed customerAddress,
        uint256 value,
        uint256 amountOfIdeas,
        uint256 timestamp
    );
    event IdeasSold(
        address indexed customerAddress,
        uint256 value,
        uint256 amountOfIdeas,
        uint256 timestamp
    );
    event IdeasReleased(
        address indexed customerAddress,
        uint256 value,
        uint256 amountOfIdeas,
        uint256 timestamp
    );
    event IdeasDeployed(
        address indexed customerAddress,
        uint256 value,
        uint256 amountOfIdeas,
        uint256 timestamp
    );
    modifier onlyNorsefire() {
        require(msg.sender == currentNorsefire);
        _;
    }

    function getMyIdeas() public view returns (uint256) {
        uint256 ideas = now.sub(lastDeploy[msg.sender]).mul(marketIdeas).div(clones_to_create_one_idea).add(arrayOfClones[msg.sender]);
        return ideas;
    }
    function calculateIdeaBuy(uint256 eth, uint256 contractBalance) public view returns (uint256) {
        return calculateTrade(eth, marketIdeas, contractBalance);
    }
    function getBalance() public view returns (uint256) {
        return address(this).balance;
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul( SafeMath.add(marketIdeas,bs), rt ), SafeMath.add(marketIdeas,rs));
    }
    function buyIdeas() external payable {
        require(initialized);

        address _customerAddress = msg.sender;
        uint256 _eth = msg.value;

        uint256 _nbIdeas = calculateIdeaBuy(_eth, address(this).balance);

        uint256 _devfee = devFee(_eth);

        uint256 _taxfee = _eth.sub(_devfee.add(_nbIdeas));

        currentNorsefire.transfer(_taxfee);

        claimedIdeas[_customerAddress] = claimedIdeas[_customerAddress].add(_nbIdeas);
    }
    function devFee(uint256 amount) public view returns (uint256){
        return amount.mul(4).div(100);
    }
    function deployIdeas(address referral) public {
        require(initialized);

        address customerAddress = msg.sender;

        if(referrals[customerAddress] == address(0) && referrals[customerAddress] != customerAddress){
            referrals[customerAddress] = referral;
        }

        uint256 ideasToDeploy = getIdeasSinceLastDeploy(customerAddress);

        uint256 clonesCreated = ideasToDeploy.div(clones_to_create_one_idea);

        arrayOfClones[customerAddress] = arrayOfClones[customerAddress].add(clonesCreated);
        claimedIdeas[customerAddress] = 0;
        lastDeploy[customerAddress] = now;

        if(arrayOfClones[referrals[customerAddress]] > 0){

            uint256 refBonus = ideasToDeploy.mul(20).div(100);

            claimedIdeas[referrals[customerAddress]] = claimedIdeas[referrals[customerAddress]].add(refBonus);
        }

        marketIdeas = marketIdeas.add(ideasToDeploy.mul(10).div(100));
    }
    function calculateIdeaSell(uint256 ideasToSell) public view returns (uint256) {
        return calculateTrade(ideasToSell, marketIdeas, address(this).balance);
    }
    function sellIdeas() external {
        require(initialized);

        address customerAddress = msg.sender;
        uint256 ideasToSell = getIdeasSinceLastDeploy(customerAddress);
        uint256 price = calculateIdeaSell(ideasToSell);
        uint256 fee = devFee(price);

        arrayOfClones[customerAddress] = arrayOfClones[customerAddress].sub(ideasToSell.mul(4).div(3));
        claimedIdeas[customerAddress] = 0;
        lastDeploy[customerAddress] = now;

        _current_norsefire_price = _current_norsefire_price.add(fee);

        currentNorsefire.transfer(price.sub(fee));

        customerAddress.transfer(devFee(price));
    }
    function hijackClones() external payable {
        require(initialized);
        require(msg.value == 0.000000000000000001 ether);

        currentNorsefire.transfer(msg.value);

        require(arrayOfClones[msg.sender] == 0);

        lastDeploy[msg.sender] = now;
        arrayOfClones[msg.sender] = starting_clones;
    }
    function boostCloneMarket(uint256 _amount) public {
        require(initialized);

        emit IdeasBought(msg.sender, msg.value, _amount, now);
    }
    function getNorsefirePrice() public view returns (uint256) {
        return _current_norsefire_price;
    }
    function getIdeasSinceLastDeploy(address adr) public view returns (uint256) {
        uint256 secondsPassed = min(now.sub(lastDeploy[adr]), 1 years);
        return secondsPassed.mul(arrayOfClones[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth, address(this).balance);
    }
    function releaseTheOriginal(uint256 _price) external payable onlyNorsefire {
        require(_current_norsefire_price == 0);

        initialized = true;
        _current_norsefire_price = _price;
        emit IdeasReleased(msg.sender, msg.value, 0, now);
    }
    function becomeNorsefire() external payable {
        require(initialized);

        address oldNorsefire = currentNorsefire;
        uint256 oldNorsefirePrice = _current_norsefire_price;

        _current_norsefire_price = oldNorsefirePrice.div(10);

        require(msg.value >= _current_norsefire_price);

        uint256 priceDifference = msg.value.sub(_current_norsefire_price);
        uint256 newNorsefirePrice = oldNorsefirePrice.add(priceDifference).div(20).mul(10);

        uint256 referralBonus = newNorsefirePrice.mul(10).div(9);
        uint256 ownerBonus = newNorsefirePrice.mul(9).div(10);

        address newNorsefire = msg.sender;
        referrals[newNorsefire] = oldNorsefire;

        oldNorsefire.transfer(referralBonus);
        _norsefire.transfer(ownerBonus);

        emit IdeasBought(newNorsefire, msg.value, newNorsefirePrice, now);
    }
    function getMyClones() public view returns (uint256) {
        return arrayOfClones[msg.sender];
    }
}

