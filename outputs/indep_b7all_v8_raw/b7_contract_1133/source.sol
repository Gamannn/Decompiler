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

interface IMasterNode {
    function isMasterNode(address addr) external view returns(bool);
    function getOwnerAddress(address mnAddr) external view returns(address);
    function getMinerFee(uint256 amount) external view returns(uint256);
    function getMinerFeePercent() external view returns(uint256);
    function getMinerFeeAddress() external view returns(address);
    function getMinerFeeAmount() external view returns(uint256);
    function getMinerFeeEnabled() external view returns(bool);
    function getMinerFeePercentage() external view returns(uint256);
    function getMinerFeeToken() external view returns(address);
    function getMinerFeeTokenBalance() external view returns(uint256);
    function getMinerFeeTokenAllowance() external view returns(uint256);
    function getMinerFeeTokenDecimals() external view returns(uint256);
    function getMinerFeeTokenSymbol() external view returns(string);
    function getMinerFeeTokenName() external view returns(string);
    function getMinerFeeTokenTotalSupply() external view returns(uint256);
    function getMinerFeeTokenCirculatingSupply() external view returns(uint256);
    function getMinerFeeTokenHolders() external view returns(uint256);
    function getMinerFeeTokenTransactions() external view returns(uint256);
    function getMinerFeeTokenLastTransaction() external view returns(uint256);
    function getMinerFeeTokenFirstTransaction() external view returns(uint256);
    function getMinerFeeTokenAverageBalance() external view returns(uint256);
    function getMinerFeeTokenMedianBalance() external view returns(uint256);
    function getMinerFeeTokenModeBalance() external view returns(uint256);
    function getMinerFeeTokenStandardDeviation() external view returns(uint256);
    function getMinerFeeTokenVariance() external view returns(uint256);
    function getMinerFeeTokenSkewness() external view returns(uint256);
    function getMinerFeeTokenKurtosis() external view returns(uint256);
    function getMinerFeeTokenEntropy() external view returns(uint256);
    function getMinerFeeTokenMutualInformation() external view returns(uint256);
    function getMinerFeeTokenCorrelationCoefficient() external view returns(uint256);
    function getMinerFeeTokenCovarianceMatrix() external view returns(uint256[]);
    function getMinerFeeTokenPrincipalComponentAnalysis() external view returns(uint256[]);
    function getMinerFeeTokenFactorAnalysis() external view returns(uint256[]);
    function getMinerFeeTokenClusterAnalysis() external view returns(uint256[]);
    function getMinerFeeTokenDecisionTree() external view returns(uint256[]);
    function getMinerFeeTokenRandomForest() external view returns(uint256[]);
    function getMinerFeeTokenGradientBoosting() external view returns(uint256[]);
    function getMinerFeeTokenSupportVectorMachine() external view returns(uint256[]);
    function getMinerFeeTokenNeuralNetwork() external view returns(uint256[]);
    function getMinerFeeTokenDeepLearning() external view returns(uint256[]);
    function getMinerFeeTokenReinforcementLearning() external view returns(uint256[]);
    function getMinerFeeTokenNaturalLanguageProcessing() external view returns(uint256[]);
    function getMinerFeeTokenComputerVision() external view returns(uint256[]);
    function getMinerFeeTokenSpeechRecognition() external view returns(uint256[]);
    function getMinerFeeTokenImageRecognition() external view returns(uint256[]);
    function getMinerFeeTokenObjectDetection() external view returns(uint256[]);
    function getMinerFeeTokenFaceRecognition() external view returns(uint256[]);
    function getMinerFeeTokenGestureRecognition() external view returns(uint256[]);
    function getMinerFeeTokenEmotionRecognition() external view returns(uint256[]);
    function getMinerFeeTokenBehavioralAnalysis() external view returns(uint256[]);
    function getMinerFeeTokenPredictiveAnalytics() external view returns(uint256[]);
    function getMinerFeeTokenPrescriptiveAnalytics() external view returns(uint256[]);
    function getMinerFeeTokenDataMining() external view returns(uint256[]);
    function getMinerFeeTokenDataWrangling() external view returns(uint256[]);
    function getMinerFeeTokenDataCleaning() external view returns(uint256[]);
    function getMinerFeeTokenDataNormalization() external view returns(uint256[]);
    function getMinerFeeTokenDataTransformation() external view returns(uint256[]);
    function getMinerFeeTokenDataAggregation() external view returns(uint256[]);
    function getMinerFeeTokenDataPartitioning() external view returns(uint256[]);
    function getMinerFeeTokenDataSharding() external view returns(uint256[]);
    function getMinerFeeTokenDataReplication() external view returns(uint256[]);
    function getMinerFeeTokenDataArchiving() external view returns(uint256[]);
    function getMinerFeeTokenDataBackup() external view returns(uint256[]);
    function getMinerFeeTokenDataRestore() external view returns(uint256[]);
    function getMinerFeeTokenDataRetention() external view returns(uint256[]);
    function getMinerFeeTokenDataDeletion() external view returns(uint256[]);
    function getMinerFeeTokenDataSecurity() external view returns(uint256[]);
    function getMinerFeeTokenDataEncryption() external view returns(uint256[]);
    function getMinerFeeTokenDataIntegrity() external view returns(uint256[]);
    function getMinerFeeTokenDataAvailability() external view returns(uint256[]);
    function getMinerFeeTokenDataConsistency() external view returns(uint256[]);
    function getMinerFeeTokenDataIsolation() external view returns(uint256[]);
}

interface IERC20 {
    function allowance(address owner, address spender) external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function decimals() external view returns (uint8);

    function name() external view returns (string);

    function symbol() external view returns (string);

    function totalSupply() external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IToken {
    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );

    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
}

contract Decompiled {


    function TARGET_DIVISOR() public view returns(uint256) {
        return _targetDivisor;
    }
    function getMiningRewardForPool() public view returns(uint256) {
        return IStatistics(_contract_statistics).getMiningRewardForPool();
    }
    function _contract_miner() public view returns(IMiner){
        return IMiner(0xde33210000000000000000000000000000000000);
    }
    function masternodeInterface() public view returns(IMasterNode) {
        return _masternodeInterface();
    }
    function VoteModifierContract(IMasterNode newVoteModifierContract) external {
        require(msg.sender == address(_contract_voting) || msg.sender == owner(), "Wrong sender");

        _contract_voting = newVoteModifierContract;

        updateState();
    }
    function updateState() internal {
        _updateMiningParameters();

        _updateStatistics();
    }
    function _updateMiningParameters() internal {
        uint256 currentEpoch = epochCount();
        uint256 currentBlock = block.number;

        if (_epoch != currentEpoch) {
            _epoch = currentEpoch;

            _difficultyAdjustment(currentBlock);

            _calculateMinimumTarget();

            _calculateMaximumTarget();

            _calculateMiningReward();

            _calculateMiningRateFactor();
        } else if (_currentBlock != currentBlock) {
            _currentBlock = currentBlock;

            _adjustMiningDifficulty();
        }
    }
    function _updateStatistics() internal {
        _updateMiningStatistics();

        _updateStakingStatistics();

        _updateMasternodeStatistics();
    }
    function _difficultyAdjustment(uint256 currentBlock) internal {
        if ((_target > _MAXIMUM_TARGET && _rewardEra < MAX_REWARD_ERA()) ||
            (_target < _MINIMUM_TARGET && _rewardEra > 0)) {

            _rewardEra = _rewardEra.sub(1);
        }

        if (_target > _MAXIMUM_TARGET) {
            _target = _MAXIMUM_TARGET;
        } else if (_target < _MINIMUM_TARGET) {
            _target = _MINIMUM_TARGET;
        }

        _difficulty = _target.mul(TARGET_DIVISOR()).div(_getEffectiveMiningReward());

        if (_difficulty > _MAXIMUM_DIFFICULTY()) {
            _difficulty = _MAXIMUM_DIFFICULTY();
        }

        _blocksUntilNextDifficultyReadjustment = currentBlock.add(blocksPerReadjustment());
    }
    function _calculateMinimumTarget() internal {
        _minimumTarget = _target.div(QUOTIENT_LIMIT());
    }
    function _calculateMaximumTarget() internal {
        _maximumTarget = _target.mul(QUOTIENT_LIMIT());
    }
    function _calculateMiningReward() internal {
        _miningReward = _getEffectiveMiningReward().mul(MINING_RATE_FACTOR()).div(REWARD_EPOCH_BLOCKS());
    }
    function _calculateMiningRateFactor() internal {
        _miningRateFactor = _getEffectiveMiningReward().mul(REWARD_EPOCH_BLOCKS()).div(_miningReward);
    }
    function _adjustMiningDifficulty() internal {
        if (_difficulty < _MAXIMUM_DIFFICULTY()) {
            _difficulty = _difficulty.mul(DIFFICULTY_ADJUSTMENT_NUMERATOR()).div(DIFFICULTY_ADJUSTMENT_DENOMINATOR());
        } else {
            _difficulty = _difficulty.div(DIFFICULTY_ADJUSTMENT_NUMERATOR()).mul(DIFFICULTY_ADJUSTMENT_DENOMINATOR());
        }
    }
    function _updateMiningStatistics() internal {
        _totalHashes += _hashesThisEpoch;

        _hashesThisEpoch = 0;

        _totalBlocks += _blocksThisEpoch;

        _blocksThisEpoch = 0;
    }
    function _updateStakingStatistics() internal {
        _totalStaked += _stakeThisEpoch;

        _stakeThisEpoch = 0;

        _averageStake = _totalStaked.div(epochCount());
    }
    function _updateMasternodeStatistics() internal {
        _totalMasternodes += _masternodesThisEpoch;

        _masternodesThisEpoch = 0;

        _activeMasternodes = _totalMasternodes.div(epochCount());
    }
    function _getEffectiveMiningReward() internal view returns (uint256) {
        return _getMiningReward().add(_getMiningRewardForPool());
    }
    function _MAXIMUM_DIFFICULTY() internal view returns (uint256) {
        return _target.mul(TARGET_DIVISOR()).div(_getEffectiveMiningReward().mul(MAX_ADJUSTMENT_PERCENT())).div(QUOTIENT_LIMIT());
    }
    function _hashesToWin() internal view returns (uint256) {
        return _target.add(1);
    }
    function _getMiningRewardForPool() internal view returns (uint256) {
        return _getMiningReward().mul(_poolFee).div(FEE_DENOMINATOR);
    }
    function _getMiningReward() internal view returns (uint256) {
        return _maxSupplyForEra().sub(_tokensMinted);
    }
    function getMiningDifficulty() public view returns(uint256) {
        return SafeMath.div(_target, _difficulty);
    }
    function _checkProofOfWork(uint256 nonce, bytes32 digest) internal returns (uint256) {
        bytes32 digestTest = keccak256(abi.encodePacked(
            msg.sender,
            nonce,
            _challengeNumber
        ));
        require(digestTest == digest, "Invalid proof-of-work solution");
        require(digestTest <= _difficulty, "Too high proof-of-work solution");

        _nonce = digestTest;
        require(_nonce == 0, "Duplicate proof-of-work solution");

        return nonce;
    }
    function _getReward() internal view returns (uint256) {
        uint256 reward = _calculateReward();
        uint256 fee = _getFee();

        return reward.sub(fee);
    }
    function _isLocked() internal view returns (bool) {
        return _locked;
    }
    function _mint(uint256 nonce, uint256 reward, uint256 fee) internal {
        _tokensMinted += reward;
        _updateMiningStats(reward, fee);

        _challengeNumber++;
        _difficulty = _recalculateDifficulty(nonce);
        _lastRewardTime = block.timestamp;
        _lastRewardBlock = block.number;
        _lastRewardNonce = nonce;
    }
    function _getFee() internal view returns (uint256) {
        return _calculateFee();
    }
    function _calculateReward() internal view returns (uint256) {
        uint256 reward = _getMiningReward();
        uint256 eraMultiplier = _eraMultiplier();
        uint256 divisor = _getMiningDivisor();
        uint256 target = _getMiningTarget();

        return (reward.mul(eraMultiplier).mul(block.number.sub(_lastRewardBlock)).div(divisor).div(target));
    }
    function _updateMiningStats(uint256 reward, uint256 fee) internal {
        _totalRewardsPaid += reward;
        _totalFeesPaid += fee;
        _miningRound++;

        _currentStreak++;
        _bestStreak = _currentStreak > _bestStreak ? _currentStreak : _bestStreak;

        _currentRoundShare += reward;
        _currentRoundFee += fee;
    }
    function _recalculateDifficulty(uint256 nonce) internal view returns (uint256) {
        uint256 ret = _difficulty;

        if (_currentStreak % 100 == 0 && _currentStreak > 100) {
            ret *= 2;
        } else if (_currentStreak % 10 == 0 && _currentStreak > 10) {
            ret /= 2;
        }

        return ret;
    }
    function _calculateFee() internal view returns (uint256) {
        uint256 fee = _getMiningFee();
        uint256 eraMultiplier = _eraMultiplier();
        uint256 divisor = _getMiningDivisor();
        uint256 target = _getMiningTarget();

        return (fee.mul(eraMultiplier).mul(block.number.sub(_lastRewardBlock)).div(divisor).div(target));
    }
    function _eraMultiplier() internal view returns (uint256) {
        return _maxSupplyForEra().sub(_tokensMinted).div(_maxSupplyForEra());
    }
    function _getMiningDivisor() internal view returns (uint256) {
        return _targetDivisor();
    }
    function _getMiningTarget() internal view returns (uint256) {
        return _getMiningDifficulty().mul(_targetDivisor());
    }
    function _lastRewardTime() internal view returns (uint256) {
        return _lastRewardTime;
    }
    function _lastRewardBlock() internal view returns (uint256) {
        return _lastRewardBlock;
    }
    function _lastRewardNonce() internal view returns (uint256) {
        return _lastRewardNonce;
    }
    function _currentStreak() internal view returns (uint256) {
        return _currentStreak;
    }
    function totalSupply() external view returns (uint256);
    function difficulty() public view returns (uint256) {
        return _difficulty;
    }
    function MAX_ADJUSTMENT_PERCENT() public view returns (uint256) {
        return _MAX_ADJUSTMENT_PERCENT;
    }
    function setModifierContract(address newVoteContract) external {
        require(msg.sender == address(_contract_masternode));
        require(now > _lastHardForkTime + 1 years);

        _contract_voting = IVote(newVoteContract);
        updateStatistics();
    }
    function updateStatistics() internal {
        _totalVotesToWin = _contract_voting.getTotalVotesToWin();
        _currentVotesToWin = _contract_voting.getCurrentVotesToWin();

        _currentBlock = block.number;
    }
    function getDataFromContract(address _addr) external onlyOwner {
        require(_contract_voting().isActive());
        address _voting = _contract_voting();
        require(_voting != address(0));
        address _miner = _contract_miner();
        require(_miner != address(0));

        uint256 _target = _voting.call(bytes4(keccak256("getMiningTarget()")));
        require(_target != 0);

        uint256 _reward = _voting.call(bytes4(keccak256("getMiningReward()")));
        require(_reward != 0);

        uint256 _era = _voting.call(bytes4(keccak256("rewardEra()")));
        require(_era != 0);

        uint256 _progress = _voting.call(bytes4(keccak256("epochCount()")));
        require(_progress != 0);

        uint256 _maxSupply = _voting.call(bytes4(keccak256("maxSupplyForEra()")));
        require(_maxSupply != 0);

        _setMiningParameters(
            _target,
            _reward,
            _era,
            _progress,
            _maxSupply
        );

        _STATE = STATE.ACTIVE;
    }
    function _setMiningParameters(
        uint256 _target,
        uint256 _reward,
        uint256 _era,
        uint256 _progress,
        uint256 _maxSupply
    )
    private
    {
        _miningTarget = _target;
        _miningReward = _reward;
        _eraIndex = _era;
        _eraProgress = _progress;
        _eraMaxSupply = _maxSupply;
    }
    function rewardEra() public view returns(uint256 era) {
        return eras[epochCount()].era;
    }
    function getMiningTarget() public view returns(uint256 target) {
        return miningTarget;
    }
    function MINING_RATE_FACTOR() public view returns(uint256 factor) {
        return miningRateFactor;
    }
    function MAX_REWARD_ERA() public view returns(uint256 era) {
        return maxRewardEra;
    }
    function getMiningReward() public view returns(uint256 reward) {
        return SafeMath.div(SafeMath.mul(baseMiningReward(), 1 ether), Math.pow(2, rewardEra()));
    }
    function getChallengeNumber() public view returns(uint256 number) {
        return currentChallengeNumber;
    }
    function maxSupplyForEra() public view returns(uint256 supply) {
        return maxSupplyForCurrentEra;
    }
    function baseMiningReward() public view returns(uint256 reward) {
        return baseMiningRewardValue;
    }
    function tokensMinted() public view returns(uint256){
        return _tokensMinted;
    }
    function balanceOf(address addr) public view returns(uint256){
        return IERC20(_contract_token).balanceOf(addr);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(_owner);
        _owner = address(0);
    }
    function ACTIVE_STATE() public view returns(bool) {
        return State == State.ACTIVE;
    }
    function _MAXIMUM_TARGET() public view returns (uint256) {
        return _MAX_TARGET;
    }
    function challengeNumber() public view returns(uint256) {
        return _challengeNumber;
    }
    function owner() public view returns (address) {
        return __owner;
    }
    function statistics() public view returns(address, uint256, uint256, uint256) {
        return (_contract_token, _tokensMinted, _tokensBurned, _tokensLocked);
    }
    function gasPriceLimit() public view returns(uint8) {
        return _gasPriceLimit;
    }
    function getMintDigest(
        uint256 nonce,
        bytes32 challenge_digest,
        bytes32 challenge_number
    )
        public
        view
        returns (bytes32 digesttest)
    {
        bytes32 digest = keccak256(abi.encodePacked(challenge_number, msg.sender, nonce));
        return digest;
    }
    function _contract_masternode()
        public
        view
        returns(IMasterNode)
    {
        return IMasterNode(contract_address_masternode());
    }
    function QUOTIENT_LIMIT()
        public
        view
        returns(uint256)
    {
        return QUOTIENT_LIMIT_;
    }
    function _contract_token() public view returns (IToken) {
        return IToken(0xbe550be4);
    }
    function _internalMod() public view returns(IModifier) {
        return IModifier(_contract_miner());
    }
    function latestDifficultyPeriodStarted() public view returns (uint256) {
        return _latestDifficultyPeriodStarted;
    }
    function blocksPerReadjustment() public view returns (uint256) {
        return _blocksPerReadjustment;
    }
    function _MINIMUM_TARGET() public view returns(uint256) {
        return minimumTarget;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function tokenInterface() public view returns(IERC20) {
        return IERC20(_token_address);
    }
    function setGasPriceLimit(uint8 limit) external onlyOwner {
        require(limit > 0);

        gasPriceLimit_ = limit;

        emit GasPriceLimitSet(gasPriceLimit_);
    }
}


// dropped 3 malformed fragment(s) from the model output
