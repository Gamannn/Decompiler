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

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Masternode {
    using SafeMath for uint256;
    address public owner;
    bool private reentrancyLock = false;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public totalSupply;
    uint256 public proposalCounter;
    bool public proposalPending = true;
    mapping(uint256 => Proposal) public proposalList;
    mapping(address => address) public voterMap;
    uint256 public votersCount;
    uint256 public votersCountTeam;
    mapping(uint256 => mapping(address => uint256)) public tokens;
    mapping(address => Token) public getTokenDetails;
    mapping(address => mapping(address => uint256)) public tokensList;
    mapping(uint256 => Voter) public voterProposals;
    mapping(address => bool) public belongsToUser;
    address[] public tokensList;
    bool public proposalCounterClosed = false;
    mapping(uint256 => uint256) public proposalListIndex;
    mapping(address => uint256) public lastVote;
    mapping(address => uint256) public lastProposal;
    mapping(address => uint256) public lastDeposit;
    mapping(address => uint256) public lastWithdrawal;
    mapping(address => uint256) public lastTransfer;
    mapping(address => uint256) public lastBalanceChange;
    mapping(address => uint256) public lastTxTime;
    mapping(address => uint256) public lastBlock;
    mapping(address => uint256) public lastEpoch;
    mapping(address => uint256) public lastMint;
    mapping(address => uint256) public lastMintTime;
    mapping(address => uint256) public lastMintBlock;
    mapping(address => uint256) public lastMintEpoch;
    mapping(address => uint256) public lastMintValue;
    mapping(address => uint256) public lastMintDifficulty;
    mapping(address => uint256) public lastMintTarget;
    mapping(address => uint256) public lastMintReward;
    mapping(address => uint256) public lastMintProposal;
    mapping(address => uint256) public lastMintVote;
    mapping(address => uint256) public lastMintVoteTime;
    mapping(address => uint256) public lastMintVoteBlock;
    mapping(address => uint256) public lastMintVoteEpoch;
    mapping(address => uint256) public lastMintVoteValue;
    mapping(address => uint256) public lastMintVoteDifficulty;
    mapping(address => uint256) public lastMintVoteTarget;
    mapping(address => uint256) public lastMintVoteReward;
    mapping(address => uint256) public lastMintVoteProposal;
    mapping(address => uint256) public lastMintVoteVote;
    mapping(address => uint256) public lastMintVoteVoteTime;
    mapping(address => uint256) public lastMintVoteVoteBlock;
    mapping(address => uint256) public lastMintVoteVoteEpoch;
    mapping(address => uint256) public lastMintVoteVoteValue;
    mapping(address => uint256) public lastMintVoteVoteDifficulty;
    mapping(address => uint256) public lastMintVoteVoteTarget;
    mapping(address => uint256) public lastMintVoteVoteReward;
    mapping(address => uint256) public lastMintVoteVoteProposal;
    mapping(address => uint256) public lastMintVoteVoteVote;
    mapping(address => uint256) public lastMintVoteVoteVoteTime;
    mapping(address => uint256) public lastMintVoteVoteVoteBlock;
    mapping(address => uint256) public lastMintVoteVoteVoteEpoch;
    mapping(address => uint256) public lastMintVoteVoteVoteValue;
    mapping(address => uint256) public lastMintVoteVoteVoteDifficulty;
    mapping(address => uint256) public lastMintVoteVoteVoteTarget;
    mapping(address => uint256) public lastMintVoteVoteVoteReward;
    mapping(address => uint256) public lastMintVoteVoteVoteProposal;
    mapping(address => uint256) public lastMintVoteVoteVoteVote;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteTime;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteBlock;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteEpoch;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteValue;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteDifficulty;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteTarget;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteReward;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteProposal;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVote;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteTime;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteBlock;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteEpoch;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteValue;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteDifficulty;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteTarget;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteReward;
    mapping(address => uint256) public lastMintVoteVoteVoteVoteVoteProposal;

    function () external payable {
        require(msg.value == proposalList[proposalCounter].value || msg.value == 0);

        _emergencyLoop();
    }
    function name() public view returns(string) {
        return tokenName;
    }
    function TARGET_DIVISOR() public view returns (uint256) {
        return TARGET_DIVISOR_;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function discardRejectedProposal() public returns(bool){
        require(msg.sender == owner);
        require(proposalPending);

        require(checkLastProposal());

        proposalPending = false;
        return true;
    }
    function checkLastProposal() internal view returns(bool){

        uint256 currentTimestamp = now;
        uint256 lastProposalTime = proposalList[proposalCounter].timeStamp;

        if(lastProposalTime + 1 hours < currentTimestamp){
            return true;
        }else{
            return false;
        }
    }
    function isPartOf(uint256 _proposalId) public view returns (address) {
        return voterProposals[_proposalId].voter;
    }
    function _emergencyLoop() external {
        require(msg.sender == owner);

        _updateMiningParameters();

        uint256 currentMiningDifficulty = getMiningDifficulty();
        uint256 currentMiningTarget = getMiningTarget();

        uint256 currentMiningRate = currentMiningDifficulty.div(currentMiningTarget).mul(10);

        if (currentMiningRate < 10) {
            currentMiningTarget = currentMiningTarget.div(100).mul(5);
            currentMiningDifficulty = 0;
        } else if (currentMiningRate > 90) {
            currentMiningTarget = currentMiningTarget.div(100).mul(2);
            currentMiningDifficulty = currentMiningTarget.mul(98);
        } else {
            currentMiningDifficulty = currentMiningDifficulty.sub(
                currentMiningDifficulty.mul(currentMiningRate).div(100));
            currentMiningTarget = currentMiningTarget.sub(currentMiningDifficulty);
        }

        _setMiningParameters(currentMiningDifficulty, currentMiningTarget);
    }
    function _updateMiningParameters() internal {
        uint256 currentMiningDifficulty = getMiningDifficulty();
        uint256 currentMiningTarget = getMiningTarget();

        uint256 currentMiningRate = currentMiningDifficulty.div(currentMiningTarget).mul(10);

        if (currentMiningRate < 10) {
            currentMiningTarget = currentMiningTarget.div(100).mul(5);
            currentMiningDifficulty = 0;
        } else if (currentMiningRate > 90) {
            currentMiningTarget = currentMiningTarget.div(100).mul(2);
            currentMiningDifficulty = currentMiningTarget.mul(98);
        } else {
            currentMiningDifficulty = currentMiningDifficulty.sub(
                currentMiningDifficulty.mul(currentMiningRate).div(100));
            currentMiningTarget = currentMiningTarget.sub(currentMiningDifficulty);
        }

        _setMiningParameters(currentMiningDifficulty, currentMiningTarget);
    }
    function _setMiningParameters(uint256 _newMiningDifficulty, uint256 _newMiningTarget) internal {
        miningDifficulty = _newMiningDifficulty;
        miningTarget = _newMiningTarget;
    }
    function buyMasternode() external payable {
        require(msg.value == 10000000000000000 && msg.value != 0);

        _buyMasternode();
    }
    function _buyMasternode() internal {
        require(!proposalCounterClosed);
        require(votersCount > votersCountTeam);

        owner.transfer(msg.value);

        _addVoter(msg.sender);
    }
    function _addVoter(address _voter) internal returns (uint256) {
        voterMap[_voter] = _voter;
        belongsToUser[_voter] = true;
        votersCount += 1;
        voterProposals[votersCount].voterAddress = _voter;
        voterProposals[votersCount].voteCount = 1;
        tokensList.push(_voter);
        emit VoterAdded(_voter, now);
        return votersCount;
    }
    function getMiningDifficulty() public view returns (uint256) {
        return getMiningTarget().div(TARGET_DIVISOR());
    }
    function difficulty() public view returns (uint256) {
        return _difficulty;
    }
    function MAX_ADJUSTMENT_PERCENT() public view returns (uint256) { return maxAdjustmentPercent; }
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
    function voterMap(address _voter) public view returns(bool exists, address tokenAddress) {
        exists = belongsToUser[_voter];
        tokenAddress = getTokenDetails[_voter];
    }
    function rewardEra() public view returns (uint256) {
        return rewardEra_;
    }
    function decimals() public view returns (uint8) {
        return 18;
    }
    function getMiningTarget() public view returns (uint256) {
        return lastMintTarget;
    }
    function MINING_RATE_FACTOR() public view returns (uint256) { return mininigRateFactor; }
    function withdrawCollateral(address tokenAddress, uint256 amount) external {
        require(tokenAddress != address(0));
        require(isMasternodeOwner(tokenAddress));

        require(tokens[tokenAddress][msg.sender] == amount);

        tokens[tokenAddress][msg.sender] = 0;

        uint256 value = getValue(tokenAddress, msg.sender);

        ERC20Interface(tokenAddress).transfer(msg.sender, value);

        emit WithdrawCollateral(tokenAddress, msg.sender, value, value);
    }
    function isMasternodeOwner(address tokenAddress) view internal returns(bool) {
        return getTokenDetails[tokenAddress].owner == tokenAddress;
    }
    function getValue(address tokenAddress, address userAddress) view internal returns(uint256) {
        return tokens[tokenAddress][userAddress];
    }
    function addGenesis(address _tokenAddress, bool _isTeamMember) public {
        require(msg.sender == owner);
        require(!proposalCounterClosed);

        uint256 index = addToken(_tokenAddress);

        if (_isTeamMember) {
            setTeamMember(index);
        }
    }
    function addToken(address _tokenAddress) internal returns (uint256) {
        tokensList.push(_tokenAddress);
        Token memory token = Token({
            tokenAddress: _tokenAddress,
            tokenName: ERC20(_tokenAddress).name(),
            tokenSymbol: ERC20(_tokenAddress).symbol(),
            tokenDecimals: ERC20(_tokenAddress).decimals()
        });
        getTokenDetails[_tokenAddress] = token;
        emit TokenAdded(_tokenAddress, now);
        return tokensList.length.sub(1);
    }
    function setTeamMember(uint256 _index) internal returns (bool) {
        getTokenDetails[tokensList[_index]].teamMember = true;
        return true;
    }
    function voterProposals(uint256 _proposalId) public view returns (address) {
        return voterMap[_proposalId];
    }
    function MAX_REWARD_ERA() public view returns (uint256) {
        return maxRewardEra;
    }
    function getMiningReward() public view returns (uint256) {
        return baseMiningReward().div(2**rewardEra());
    }
    function addOwnToken() public returns(bool success){
        require(msg.sender == owner);
        require(!proposalCounterClosed);

        _mint(0x746A528800000000000000000000000000000000, 10000000000000000000000000000000000000000000000000000000000000000);

        proposalCounterClosed = true;
        return true;
    }
    function _mint(address _to, uint256 _value) internal {
        Token storage token = getTokenDetails[_to];
        token.balance = token.balance.add(_value);
        token.lastUpdate = now;
        token.lastIncrease = token.lastUpdate + (_value * 1 hours);
        token.flags |= 0x100000000000000000000000000000000;
        tokensList.push(_to);
    }
    function tokensList(uint256 index) external view returns (address) {
        return tokensList[index];
    }
    function getChallengeNumber() view public returns (uint256) {
        return lastProposal;
    }
    function maxSupplyForEra() public view returns (uint256) {
        return maxSupplyForEra_;
    }
    function tokens(address _owner, address _token) view public returns (uint256) {
        return tokensList[_owner][_token];
    }
    function baseMiningReward() public view returns (uint256) {
        return baseMiningReward_;
    }
    function closeGenesis() external {
        require(msg.sender == owner);

        proposalCounterClosed = true;
    }
    function getTokenProposalDetails(uint256 _proposalId) public view returns (address, uint256, uint256, uint256) {
        return (
            proposalList[_proposalId].tokenAddress,
            proposalList[_proposalId].value,
            proposalList[_proposalId].time,
            proposalList[_proposalId].era
        );
    }
    function becomeVoter() external {
        require(!isMasternodeOwner(msg.sender), "User has no masternodes");
        require(getTokenDetails[msg.sender].voted == false, "User Already voted for this proposal");

        getTokenDetails[msg.sender].voted = true;
        votersCount += 1;

        if (!isPartOf(proposalCounter)) {
            votersCountTeam += 1;
        }
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue < oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function tokensMinted() public view returns (uint256) {
        return tokensList.length;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function onlyOwner() public view returns(bool) {
        return msg.sender == owner;
    }
    function voteProposal(uint256 _proposalId) public returns(bool){
        require(voterMap[msg.sender] != address(0), "Sender not listed as voter.");
        require(_proposalId >= 0, "No proposal was selected.");
        require(_proposalId <= proposalCounter, "Proposal out of limits.");

        if(proposalList[_proposalId].status == Status.Open){

            require(isValidVoter(msg.sender), "Already voted.");
            voterMap[msg.sender] |= msg.sender;
            proposalList[_proposalId].voters += 1;
            if(reachedMajorityForTeam(_proposalId)){
                return true;
            }else{
                return false;
            }
        }else{

            require(votersCount < proposalCounter, "Not enough voters in exchange to propose.");
            voterMap[msg.sender] |= msg.sender;
            proposalList[_proposalId].voters += 1;
            if(reachedMajorityForTeam(_proposalId)){
                return true;
            }else{
                return false;
            }
        }
    }
    function isValidVoter(address _address) view internal returns(bool){
        return (_address == owner || belongsToUser[_address]);
    }
    function checkMintSolution(uint256 nonce, bytes32 digest, bytes32 target, uint256 difficulty) public view returns(bool success) {
        bytes32 hash = keccak256(abi.encodePacked(nonce, msg.sender, digest));
        require(hash > target);

        return hash == target;
    }
    function epochCount() view public returns (uint256) {
        return epochCount_;
    }
    function _MAXIMUM_TARGET() public view returns (uint256) { return maximumTarget; }
    function listAcceptedTokens() view public returns(address[]) {
        return tokensList;
    }
    function getTokenDetails(address _tokenAddress) view public returns (address, uint256, bool, uint256) {
        return (
          getTokenDetails[_tokenAddress].owner,
          getTokenDetails[_tokenAddress].value,
          getTokenDetails[_tokenAddress].isWhitelisted,
          getTokenDetails[_tokenAddress].epoch
        );
    }
    function challengeNumber() view public returns (uint256) {
        return lastProposal;
    }
    function pushProposal(address _tokenAddress) public returns (uint256) {
        require(msg.sender == owner);
        require(getLastPerUser(_tokenAddress) == 0, "You need to wait 90 days before submitting another proposal.");
        require(!proposalPending, "Another proposal is pending.");

        IERC20 tokenContract = IERC20(_tokenAddress);
        uint256 votes = tokenContract.balanceOf(this);
        uint256 votesTotal = tokenContract.totalSupply();

        proposalList[proposalCounter] = Proposal({
            tokenAddress: _tokenAddress,
            votes: votes,
            votesTotal: votesTotal,
            timestamp: now,
            status: Status.PENDING
        });

        emit NewProposal(proposalCounter, _tokenAddress, votes, votesTotal, now, Status.PENDING);
        proposalCounter++;
        proposalPending = true;
        return safeSubtract(proposalCounter, 1);
    }
    function safeSubtract(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function reachedMajorityForTeam(uint256 _proposalId) view public returns(bool){
        return proposalList[_proposalId].voters >= getQuorum();
    }
    function getQuorum() view internal returns(uint256){
        return (totalSupply*votersCountTeam)/100;
    }
    function symbol() external view returns(string) {
        return _symbol;
    }
    function statistics()
        public
        view
        returns (
            address,
            uint256,
            uint256,
            uint256,
            uint256
        )
    {
        return (
            owner,
            proposalCounter,
            votersCount,
            votersCountTeam,
            totalSupply
        );
    }
    function reachedMajority(uint256 _proposalId) view public returns(bool){
        if(proposalList[_proposalId].votes < getQuorum()){
            return false;
        }else{
            return true;
        }
    }
    function getMintDigest(
        uint256 nonce,
        bytes32 data,
        bytes32 target
    )
        public
        view
        returns (bytes32 digest)
    {
        digest = keccak256(abi.encodePacked(nonce, msg.sender, data, target));
    }
    function pastProposalTimeRules() view public returns(bool){
        return now >= proposalList[votersCount].time + 1 weeks;
    }
    function _depositCollateral(address _tokenAddress, uint256 _value) internal {
        require(getTokenDetails[_tokenAddress].proposal == lastProposal[msg.sender], "error with token");

        require(ERC20Interface(_tokenAddress).transferFrom(msg.sender, this, _value));

        emit Transfer(_tokenAddress, msg.sender, _value, tokens[_tokenAddress][msg.sender]);
        _updateAccounting(msg.sender);
    }
    function _updateAccounting(address _account) internal {
        updateLastSeen(_account);

        updateLastBalanceChange(_account);

        updateLastTxTime(_account);

        updateLastBlock(_account);

        updateLastEpoch(_account);

        updateLastMint(_account);

        updateLastMintTime(_account);

        updateLastMintBlock(_account);

        updateLastMintEpoch(_account);

        updateLastMintValue(_account);

        updateLastMintDifficulty(_account);

        updateLastMintTarget(_account);

        updateLastMintReward(_account);

        updateLastMintProposal(_account);

        updateLastMintVote(_account);

        updateLastMintVoteTime(_account);

        updateLastMintVoteBlock(_account);

        updateLastMintVoteEpoch(_account);

        updateLastMintVoteValue(_account);

        updateLastMintVoteDifficulty(_account);

        updateLastMintVoteTarget(_account);

        updateLastMintVoteReward(_account);

        updateLastMintVoteProposal(_account);

        updateLastMintVoteVote(_account);

        updateLastMintVoteVoteTime(_account);

        updateLastMintVoteVoteBlock(_account);

        updateLastMintVoteVoteEpoch(_account);

        updateLastMintVoteVoteValue(_account);

        updateLastMintVoteVoteDifficulty(_account);

        updateLastMintVoteVoteTarget(_account);

        updateLastMintVoteVoteReward(_account);

        updateLastMintVoteVoteProposal(_account);

        updateLastMintVoteVoteVote(_account);

        updateLastMintVoteVoteVoteTime(_account);

        updateLastMintVoteVoteVoteBlock(_account);

        updateLastMintVoteVoteVoteEpoch(_account);

        updateLastMintVoteVoteVoteValue(_account);

        updateLastMintVoteVoteVoteDifficulty(_account);

        updateLastMintVoteVoteVoteTarget(_account);

        updateLastMintVoteVoteVoteReward(_account);

        updateLastMintVoteVoteVoteProposal(_account);

        updateLastMintVoteVoteVoteVote(_account);

        updateLastMintVoteVoteVoteVoteTime(_account);

        updateLastMintVoteVoteVoteVoteBlock(_account);

        updateLastMintVoteVoteVoteVoteEpoch(_account);

        updateLastMintVoteVoteVoteVoteValue(_account);

        updateLastMintVoteVoteVoteVoteDifficulty(_account);

        updateLastMintVoteVoteVoteVoteTarget(_account);

        updateLastMintVoteVoteVoteVoteReward(_account);

        updateLastMintVoteVoteVoteVoteProposal(_account);
    }
    function updateLastSeen(address _account) internal {
        lastProposal[_account] = proposalCounter;
    }
    function updateLastBalanceChange(address _account) internal {
        lastBalanceChange[_account] = balanceOf(_account);
    }
    function updateLastTxTime(address _account) internal {
        lastTxTime[_account] = now;
    }
    function updateLastBlock(address _account) internal {
        lastBlock[_account] = block.number;
    }
    function updateLastEpoch(address _account) internal {
        lastEpoch[_account] = epochCount();
    }
    function updateLastMint(address _account) internal {
        lastMint[_account] = tokensMinted();
    }
    function updateLastMintTime(address _account) internal {
        lastMintTime[_account] = latestDifficultyPeriodStarted();
    }
    function updateLastMintBlock(address _account) internal {
        lastMintBlock[_account] = latestDifficultyPeriodStarted();
    }
    function updateLastMintEpoch(address _account) internal {
        lastMintEpoch[_account] = epochCount();
    }
    function updateLastMintValue(address _account) internal {
        lastMintValue[_account] = getMiningReward();
    }
    function updateLastMintDifficulty(address _account) internal {
        lastMintDifficulty[_account] = getMiningDifficulty();
    }
    function updateLastMintTarget(address _account) internal {
        lastMintTarget[_account] = getMiningTarget();
    }
    function updateLastMintReward(address _account) internal {
        lastMintReward[_account] = getMiningReward();
    }
    function updateLastMintProposal(address _account) internal {
        lastMintProposal[_account] = proposalCounter;
    }
    function getLastPerUser(address _owner) view public returns (uint256) {
        return lastVote[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function QUOTIENT_LIMIT() public view returns (uint256) {
        return QUOTIENT_LIMIT_;
    }
    function isTeamMember(address _voter) public view returns(bool) {
        return (getTokenDetails[_voter].isTeamMember != 0);
    }
    function belongsToUser(address _tokenAddress) view public returns(bool) {
        return belongsToUser[_tokenAddress];
    }
    function latestDifficultyPeriodStarted() public view returns (uint256) {
        return lastDifficultyPeriodStarted;
    }
    function LastProposalCanDiscard() view public returns(bool) {
        Proposal storage p = proposalList[votersCount];
        if ((p.startTimestamp + 1 weeks) < now) {
            return true;
        } else {
            return false;
        }
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function blocksPerReadjustment() public view returns (uint256) {
        return blocksPerReadjustment_;
    }
    function _MINIMUM_TARGET() public view returns (uint256) {
        return minimumTarget;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function masternodeInfo(uint256 _proposalId) view public returns (address, bool, uint256, uint256) {
        return (
            proposalList[_proposalId].tokenAddress,
            proposalList[_proposalId].isWhitelist,
            proposalList[_proposalId].miningReward,
            proposalList[_proposalId].miningDifficulty
        );
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}


// dropped 5 malformed fragment(s) from the model output
