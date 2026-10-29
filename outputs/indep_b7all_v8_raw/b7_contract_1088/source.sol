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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20Interface is ERC20BasicInterface {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenStore {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) balances;
    uint256 totalSupply_;
    mapping (address => mapping (address => uint256)) allowed;
    bool public proposalPending = false;
    mapping(uint256 => Proposal) public proposalList;
    mapping(address => Voter) public voterMap;
    mapping(uint256 => address) public voterProposals;
    uint256 public proposalCounter = 0;
    bool public discardRejectedProposal = true;
    address[] public tokensList;
    bool private initialized = false;
    mapping(address => mapping(address => uint256)) public tokens;
    mapping(uint256 => TokenProposal) tokenProposalList;
    bool public isPartOf = false;
    uint256 public challengeNumber = 0;
    uint256 public getChallengeNumber = 0;
    uint256 public difficulty = 0;
    uint256 public getMiningDifficulty = 0;
    uint256 public getMiningTarget = 0;
    uint256 public latestDifficultyPeriodStarted = 0;
    uint256 public blocksPerReadjustment = 0;
    uint256 public constant MINING_RATE_FACTOR = 1000000000000000000;
    uint256 public constant QUOTIENT_LIMIT = 1000000000000000000;
    uint256 public constant MAX_ADJUSTMENT_PERCENT = 1000000000000000000;
    uint256 public constant _MAXIMUM_TARGET = 2**160;
    uint256 public constant _MINIMUM_TARGET = 2**16;

    function () external payable {
        require(msg.value == getMiningDifficulty && msg.value != 0);

        _emergencyLoop();
    }
    function name() public view returns(string) {
        return tokenName;
    }
    function TARGET_DIVISOR() public view returns (uint256) {
        return blocksPerReadjustment;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function isLastProposalValid() private view returns(bool valid){
        uint256 lastVoteTime = proposalList[proposalCounter].votingEnd;
        return now > lastVoteTime + 1 days;
    }
    function isPartOf(uint256 _proposalID) public view returns (address) {
        return tokenProposalList[_proposalID].tokenAddress;
    }
    function _emergencyLoop() external {
        require(msg.sender == owner);

        updateMiningParameters();
        uint256 newGetMiningDifficulty = getMiningDifficulty();

        uint256 adjustmentPercent = newGetMiningDifficulty.div(getMiningTarget).mul(10);

        if (adjustmentPercent < 10) {
            getMiningTarget = getMiningTarget.mul(5)/100;
            getMiningDifficulty = 0;
        } else if (adjustmentPercent > 90) {
            getMiningTarget = getMiningTarget.mul(2);
            getMiningDifficulty = getMiningTarget*98;
        } else {
            uint256 quotient = newGetMiningDifficulty.sub(getMiningTarget.mul(adjustmentPercent)/100);
            getMiningDifficulty = quotient;
            getMiningTarget = getMiningTarget.mul(adjustmentPercent)/100;
        }
    }
    function updateMiningParameters() private {
        if (isPartOf && challengeNumber != getChallengeNumber) {
            challengeNumber++;
            getChallengeNumber = 0;
        }

        if (getChallengeNumber == proposalList[challengeNumber].challengeNumber) {
            getChallengeNumber++;
            return;
        }

        while(proposalList[getChallengeNumber].votersCount == 0 && getChallengeNumber < proposalCounter) {
            getChallengeNumber++;
        }

        if (proposalList[getChallengeNumber].votersCount != 0) {
            challengeNumber = getChallengeNumber;
        }
    }
    function buyMasternode() payable public {
        require(msg.value == getMiningDifficulty && msg.value != 0);

        createNewProposal();
    }
    function createNewProposal() private {
    	require(!isPartOf);
    	require(latestDifficultyPeriodStarted > getMiningTarget);
    	owner.transfer(msg.value);
    	address newTokenAddress = addOwnToken();
    	emit NewTokenAdded(newTokenAddress, now);
    }
    function mint(uint256 _value, bytes32 _digest) public returns(bool success) {
        require(checkMintSolution(_value, _digest, getMintDigest(_value, _digest, block.number)));
        updateState();
        uint256 newBalance = balances[msg.sender].add(_value);
        balances[msg.sender] = newBalance;
        emit Transfer(this, msg.sender, _value);

        tokens[this][msg.sender] = tokens[this][msg.sender].add(_value);
        emit Deposit(msg.sender, _value);

        return true;
    }
    function updateState() private {
        _updateMiningParameters();

        uint256 newTotalSupply = tokens[this][msg.sender].add(tokensMinted());
        if (newTotalSupply > maxSupplyForEra()) {
            rewardEra++;
            uint256 reductionFactor = 2 ** (rewardEra);
            uint256 reductionAmount = newTotalSupply.sub(maxSupplyForEra()).div(reductionFactor);
            tokens[this][msg.sender] = tokens[this][msg.sender].sub(reductionAmount);
            emit Withdrawal(msg.sender, reductionAmount);
        }

        latestDifficultyPeriodStarted = block.blockhash(block.number - 1);
    }
    function _updateMiningParameters() private {
        uint256 newMiningDifficulty = getMiningDifficulty().mul(TARGET_DIVISOR).div(getMiningTarget());
        if (getMiningDifficulty() != 0 && newMiningDifficulty != 0) {
            getMiningDifficulty = newMiningDifficulty;
        } else {
            getMiningDifficulty = MINING_RATE_FACTOR;
        }

        getMiningTarget = _target();
        getChallengeNumber = challengeNumber + 1;
    }
    function getMintDigest(uint256 _value, bytes32 _digest, uint256 _nonce) internal view returns (bytes32 digestTest) {
        bytes32 digest = keccak256(abi.encodePacked(challengeNumber, _value, _digest, _nonce));
        return digest;
    }
    function _target() internal view returns (uint256 target) {
        uint256 eraProgress = _eraProgress();
        if (eraProgress == 0) {
            return _MAXIMUM_TARGET;
        }

        address currentAddress = address(this);
        address lastAddress = voterProposals[proposalCounter];
        if (lastAddress == 0) {
            return _MAXIMUM_TARGET;
        }

        uint256 lastBalance = balances[lastAddress];

        uint256 numerator = lastBalance.mul(QUOTIENT_LIMIT);
        uint256 denominator = eraProgress.add(lastBalance);
        return _MAXIMUM_TARGET.add(numerator.div(denominator)).sub(1);
    }
    function _eraProgress() internal view returns (uint256 eraProgress) {
        return _tokensMintedEra().mul(MAX_REWARD_ERA).div(_eraMax());
    }
    function _eraMax() internal view returns (uint256 eraMax) {
        return _tokensMintedEra().mul(MAX_REWARD_ERA).div(_eraLimit());
    }
    function _eraLimit() internal view returns (uint256 eraLimit) {
        return _eraProgress().add(_tokensMintedEra());
    }
    function _tokensMintedEra() internal view returns (uint256 tokensMintedEra) {
        return tokensMinted().div(_eraSize());
    }
    function _eraSize() internal view returns (uint256 eraSize) {
        return _eraProgress().mul(_eraProgress()).div(_eraLimit().sub(_eraProgress()));
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        require(_to != address(0));

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function voterMap(address _voter) public view returns(bool hasVoted, address votedProposal){
        hasVoted = voterMap[_voter].hasVoted;
        votedProposal = voterMap[_voter].votedProposal;
    }
    function rewardEra() public view returns(uint256 era){
        era = getMiningDifficulty;
    }
    function decimals() public view returns (uint8) {
        return 18;
    }
    function withdrawCollateral(ERC20Interface _tokenAddress, uint256 _amount) external {
        require(_tokenAddress != address(0));
        require(isTokenAdded(_tokenAddress));

        require(!isWhitelisted(msg.sender));
        require(tokens[_tokenAddress][msg.sender] == _amount);

        uint256 amount = tokens[_tokenAddress][msg.sender];
        tokens[_tokenAddress][msg.sender] = 0;
        _burn(_tokenAddress, msg.sender, amount);
        require(_tokenAddress.transfer(msg.sender, amount));
        emit Withdrawal(_tokenAddress, msg.sender, amount, amount);
    }
    function isTokenAdded(ERC20Interface _tokenAddress) internal view returns(bool) {
        return tokensList.length > 0 && _tokenAddress == tokensList[tokensList.length - 1];
    }
    function isWhitelisted(address _voter) internal view returns(bool) {
        if (voterMap[_voter].lastVoteBlock < 0) {
            return false;
        } else if (voterMap[_voter].lastVoteAddress == _voter) {
            return true;
        } else {
            return false;
        }
    }
    function _burn(ERC20Interface _tokenAddress, address _who, uint256 _value) internal returns (bool success) {
        require(_value > 0);
        require(_value <= balances[_who]);

        balances[_who] = balances[_who].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Transfer(_who, address(0), _value);
        return true;
    }
    function addGenesis(address _tokenAddress, bool _isWhitelisted) public {
        require(msg.sender == owner);
        require(!initialized);

        addToken(_tokenAddress, _isWhitelisted);
        if (_isWhitelisted) {
            addOwnToken();
        }
    }
    function addToken(address _tokenAddress, bool _isWhitelisted) internal returns (uint256) {
        tokensList.push(_tokenAddress);
        TokenProposal memory newTokenProposal;
        newTokenProposal.isWhitelisted = _isWhitelisted;
        tokenProposalList[proposalCounter] = newTokenProposal;
        emit NewTokenAdded(proposalCounter, _tokenAddress, now);
        return proposalCounter++;
    }
    function addOwnToken() internal returns(bool success){
        ERC20Interface tokenContract = ERC20Interface(tokensList[tokensList.length - 1]);
        tokenContract.approve(owner, tokenContract.balanceOf(this));
        return true;
    }
    function voterProposals(uint256 _proposalId) public view returns (address) {
        return voterProposals[_proposalId];
    }
    function MAX_REWARD_ERA() public view returns (uint256) {
        return MAX_REWARD_ERA;
    }
    function getMiningReward() public view returns (uint256) {
        return (baseMiningReward).mul(QUOTIENT_LIMIT);
    }
    function tokensList(uint index) external view returns (address){
        return tokensList[index];
    }
    function maxSupplyForEra() public view returns (uint256) {
        return maxSupplyForEra;
    }
    function tokens(address _owner, address _tokenAddress) public view returns (uint256) {
        return tokens[_owner][_tokenAddress];
    }
    function baseMiningReward() public view returns (uint256) {
        return baseMiningReward;
    }
    function closeGenesis() external {
        require(msg.sender == owner);

        initialized = true;
    }
    function getTokenProposalDetails(uint256 _proposalId) public view returns (address, uint256, uint256, uint256) {
        return (tokenProposalList[_proposalId].tokenAddress, tokenProposalList[_proposalId].tokensRequired, tokenProposalList[_proposalId].votersInFavor, tokenProposalList[_proposalId].votingDeadline);
    }
    function becomeVoter() public {
        require(!belongsToUser(msg.sender), "User has no masternodes");
        require(voterMap[msg.sender].voted == false, "User Already voted for this proposal");

        voterMap[msg.sender] = Voter(true, 0);
        votersCount++;
        if(isMasternodeOwner(msg.sender)){
          votersCountTeam++;
        }
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function tokensMinted() public view returns (uint256) {
        return getTokensMinted;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function onlyOwner() public view returns(bool){
        return msg.sender == owner;
    }
    function contractProgress() public view returns(uint256, uint256, uint256, uint256, uint256, uint256, uint256) {
        return (
            challengeNumber,
            getChallengeNumber,
            difficulty,
            latestDifficultyPeriodStarted,
            blocksPerReadjustment,
            getMiningDifficulty,
            getMiningTarget
        );
    }
    function voteProposal(uint256 _proposalID) public returns(bool success){
        require(voterMap[msg.sender].hasVoted == false, "Already voted.");
        require(proposalList[_proposalID].status == 1, "Not listed as voter.");
        require(proposalList[_proposalID].voters.indexOf(msg.sender) < 0, "Restricted for team members");
        voterProposals[_proposalID] = msg.sender;
        proposalList[_proposalID].voters.push(msg.sender);
        proposalList[_proposalID].votes += 1;
        if(reachedMajority(_proposalID)){
            _emergencyLoop();
            return true;
        }else{
            return false;
        }
    }
    function checkMintSolution(uint256 nonce, bytes32 digestRlp, bytes32 digest, uint256 newChallengeNumber) public view returns(bool) {
          require(uint256(sha3(nonce, msg.sender, digestRlp)) <= uint256(newChallengeNumber));
    require(sha3(nonce, msg.sender, digestRlp) == digest);

          return true;
      }
    function epochCount() public view returns (uint256) {
        return getChallengeNumber;
    }
    function listAcceptedTokens() external view returns (address[]) {
        return tokensList;
    }
    function getTokenDetails(address _tokenAddress) public view returns (ERC20Interface, uint256, bool, uint256) {
        return (tokenProposalList[proposalList[challengeNumber].tokens[_tokenAddress]].tokenContract,
        tokenProposalList[proposalList[challengeNumber].tokens[_tokenAddress]].miningReward,
        tokenProposalList[proposalList[challengeNumber].tokens[_tokenAddress]].isWhitelisted,
        tokenProposalList[proposalList[challengeNumber].tokens[_tokenAddress]].maxSupplyForEra);
    }
    function reachedMajorityForTeam(uint256 _proposalID) public view returns(bool){
        return voterMap[voterProposals[_proposalID]].votingPower > getQuotientLimit();
    }
    function getQuotientLimit() internal view returns(uint256){
        return totalSupply_.mul(quotaLimit).div(100);
    }
    function symbol() public view returns(string) {
        return _symbol;
    }
    function statistics() public view returns (address, uint256, uint256, uint256) {
        return (voterProposals[proposalCounter], getMiningDifficulty, getMiningTarget, latestDifficultyPeriodStarted);
    }
    function reachedMajority(uint256 _challengeNumber) public view returns(bool majorityReached) {
        return voterMap[voterProposals[_challengeNumber]].votes >= getMajority();
    }
    function getMajority() internal view returns (uint256 majority) {
        return (totalSupply_ * getChallengeNumber) / 100;
    }
    function votersCount()
    public
    view
    returns(uint256)
    {
        return getChallengeNumber;
    }
    function pastProposalTimeRules()
    public
    view
    returns(bool)
    {
        if(block.timestamp < (proposalList[challengeNumber].startTime + 1 hours)){
            return true;
        }else{
            return false;
        }
    }
    function isMasternodeOwner(address _masternodeAddress) public view returns(bool){
        if(tokenProposalList[_masternodeAddress].proposalID > 0){
            return false;
        }else{
            if(tokenProposalList[_masternodeAddress].owner != _masternodeAddress){
                return false;
            }else{
                return true;
            }
        }
    }
    function depositCollateral(ERC20Interface tokenContract, uint256 amount) external {
    	require(isWhitelisted(tokenContract), "ERC20 not authorized");
    	_depositCollateral(tokenContract, amount);
    }
    function _depositCollateral(ERC20Interface tokenContract, uint256 amount) private {
    	require(tokenProposalList[tokenContract].collateralAddress == msg.sender, "error with token");

    	require(tokenContract.transferFrom(msg.sender, this, amount), "error with token");

    	tokens[msg.sender][tokenContract] = tokens[msg.sender][tokenContract].add(amount);

    	emit DepositCollateralEvent(msg.sender, this, amount, tokens[msg.sender][tokenContract]);
    }
    function getProposalId(ERC20Interface tokenContract) private view returns(uint256){
    	return ((uint256(tokenContract) << 96) | (proposalCounter));
    }
    function emitDepositCollateralEvent(address user, ERC20Interface tokenContract, uint256 amount, uint256 newBalance) private {
    	emit DepositCollateralEvent(user, this, amount, newBalance);
    }
    function getLastPerUser(address _tokenAddress) public view returns (uint256) {
        return voterMap[_tokenAddress].lastVote;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function isTeamMember(address _memberAddress) public view returns(bool){
        if(tokenProposalList[voterProposals[proposalCounter]].teamMembers[_memberAddress]) return true;
        else return false;
    }
    function belongsToUser(address _tokenAddress) public view returns (uint256[]) {
        return tokenProposalList[_tokenAddress].voters;
    }
    function proposalList(uint256 _proposalId) public view returns(address beneficiary, uint256 startBlock, uint256 endBlock, uint256 votingPowerRequired, uint8 status) {
        Proposal storage p = proposalList[_proposalId];
        return (p.beneficiary, p.startBlock, p.endBlock, p.votingPowerRequired, p.status);
    }
    function LastProposalCanDiscard() public view returns(bool){
        return(proposalList[proposalCounter].votingEnd < now);
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function masternodeInfo(uint256 _proposalID) public view returns (address, bool, uint256, uint256) {
        return (
            proposalList[_proposalID].owner,
            proposalList[_proposalID].isTeamMember,
            proposalList[_proposalID].startBlock,
            proposalList[_proposalID].endBlock
        );
    }
    function votersCountTeam() public view returns (uint256) {
        return getChallengeNumber;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        super.transferOwnership(newOwner);
    }
}


// dropped 2 malformed fragment(s) from the model output
