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

interface TokenInterface {
    function balanceOf(address _owner) external view returns (uint256 balance);
    function transfer(address to, uint256 value) external returns (bool success);
    function transferFrom(address from, address to, uint256 value) external returns (bool success);
    function approve(address spender, uint256 value) external returns (bool success);
    function allowance(address owner, address spender) external view returns (uint256 remaining);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface MasternodeInterface {
    function isOperator(address addr) external view returns(bool);
    function isRegistered(address addr) external view returns(bool);
    function getOperatorAddress(address nodeAddr) external view returns(address);
    function getMinersByNode(address nodeAddr) external view returns(address[]);
    function getMinersByOperator(address operatorAddr) external view returns(address[]);
    function getMinersLengthByNode(address nodeAddr) external view returns(uint);
    function getMinersLengthByOperator(address operatorAddr) external view returns(uint);
    function getMinerIndexByNodeAndMiner(address nodeAddr, address minerAddr) external view returns(uint);
    function getMinerIndexByOperatorAndMiner(address operatorAddr, address minerAddr) external view returns(uint);
    function getMinerByNodeAndIndex(address nodeAddr, uint index) external view returns(address);
    function getMinerByOperatorAndIndex(address operatorAddr, uint index) external view returns(address);
    function getOperatorByMiner(address minerAddr) external view returns(address);
    function getNodeByMiner(address minerAddr) external view returns(address);
    function getOperatorBalance(address operatorAddr) external view returns(uint);
    function getMinerBalance(address minerAddr) external view returns(uint);
    function getOperatorStake(address operatorAddr) external view returns(uint);
    function getMinerStake(address minerAddr) external view returns(uint);
    function getOperatorStakePercent(address operatorAddr) external view returns(uint);
    function getMinerStakePercent(address minerAddr) external view returns(uint);
    function getOperatorStakePercentByMiner(address minerAddr) external view returns(uint);
    function getMinerStakePercentByOperator(address operatorAddr) external view returns(uint);
    function getOperatorStakePercentByNode(address nodeAddr) external view returns(uint);
    function getMinerStakePercentByNode(address nodeAddr) external view returns(uint);
    function getOperatorStakePercentByOperatorAndMiner(address operatorAddr, address minerAddr) external view returns(uint);
    function getMinerStakePercentByOperatorAndNode(address operatorAddr, address nodeAddr) external view returns(uint);
    function getOperatorStakePercentByMinerAndNode(address minerAddr, address nodeAddr) external view returns(uint);
    function getOperatorStakePercentByMinerAndOperator(address minerAddr, address operatorAddr) external view returns(uint);
    function getOperatorStakePercentByNodeAndOperator(address nodeAddr, address operatorAddr) external view returns(uint);
    function getOperatorStakePercentByNodeAndMiner(address nodeAddr, address minerAddr) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperator(address nodeAddr, address minerAddr, address operatorAddr) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMiner(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperator(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMiner(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperator(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3, address operatorAddr4) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMiner(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3, address operatorAddr4, address minerAddr5) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperator(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3, address operatorAddr4, address minerAddr5, address operatorAddr6) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMiner(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3, address operatorAddr4, address minerAddr5, address operatorAddr6, address minerAddr7) external view returns(uint);
    function getOperatorStakePercentByNodeAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperatorAndMinerAndOperator(address nodeAddr, address minerAddr, address operatorAddr, address minerAddr2, address operatorAddr2, address minerAddr3, address operatorAddr4, address minerAddr5, address operatorAddr6, address minerAddr7, address operatorAddr8) external view returns(uint);
}

contract Decompiled {


    function TARGET_DIVISOR() public view returns(uint) {
        return targetDivisor;
    }
    function getMiningRewardForPool() public view returns(uint) {
        return _contract_miner().getMiningReward();
    }
    function _contract_miner() public view returns(MinerInterface) {
        return MinerInterface(0xde33210);
    }
    function masternodeInterface() public view returns(MasternodeInterface) {
        return MasternodeInterface(masternode_address_);
    }
    function getMiningDifficulty() public view returns(uint) {
        return SafeMath.div(_target, _difficulty);
    }
    function mint(uint256 nonce, bytes32 digest) public returns (bool success) {
        require(tx.gasprice < gasPriceLimit() * 10**9, "Gas above gwei limit!");
        require(_isVotingActive(), "Voting must be active!");

        uint256 reward = _getMiningReward(nonce, digest);
        _mint(reward);

        return true;
    }
    function _isVotingActive() internal view returns(bool) {
        return VotingInterface(_contract_voting()).isActive();
    }
    function _getMiningReward(uint256 nonce, bytes32 digest) internal view returns (uint256) {
        uint256 target = getMiningTarget();

        uint256 quotient = _getQuotient(digest, target);
        uint256 numerator = SafeMath.mul(quotient, getMiningReward());
        uint256 reward = SafeMath.div(numerator, target);

        return reward;
    }
    function _mint(uint256 reward) internal returns (bool) {
        uint256 currentReward = getMiningReward();
        uint256 newTotalSupply = SafeMath.add(totalSupply(), reward);
        uint256 newTokensLeftInEpoch = SafeMath.sub(maxSupplyForEra(), newTotalSupply);

        if (newTokensLeftInEpoch > 0 && tokensLeftInEra() < MAX_REWARD_ERA()) {
            tokensLeftInEra(tokensLeftInEra() + 1);
        }

        uint256 newBaseMiningReward = SafeMath.div(currentReward, 2);
        baseMiningReward(newBaseMiningReward);

        bytes32 newChallengeNumber = blockhash(block.number - 1);
        challengeNumber(newChallengeNumber);

        emit Mint(msg.sender, reward, newTotalSupply, newTokensLeftInEpoch, newBaseMiningReward, newChallengeNumber, block.number, now);

        return true;
    }
    function _getQuotient(bytes32 digest, uint256 target) internal view returns (uint256) {
        uint256 exponent = SafeMath.sub(target, digest);
        return SafeMath.pow(2, exponent);
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function difficulty() public view returns(uint256) {
        return currentDifficulty;
    }
    function MAX_ADJUSTMENT_PERCENT() public view returns(uint) {
        return _maxAdjustmentPercent;
    }
    function getDataFromContract(address contractAddr) external onlyOwner {
        require(state != STATE_READJUSTING);
        uint newDifficulty = getMiningDifficulty();
        require(newDifficulty != 0);
        uint newRewardEra = rewardEra();
        require(newRewardEra != 0);
        uint newMaxSupply = maxSupplyForEra();
        require(newMaxSupply != 0);
        uint newTokensMinted = tokensMinted();
        require(newTokensMinted != 0);
        uint newEpochCount = epochCount();
        require(newEpochCount != 0);
        uint newBaseMiningReward = baseMiningReward();
        require(newBaseMiningReward != 0);
        state = STATE_READJUSTING;
    }
    function rewardEra() public view returns(uint256) {
        return eras[era].rewardEra;
    }
    function getMiningTarget() public view returns(uint256) {
        return miningTarget;
    }
    function MINING_RATE_FACTOR() public view returns(uint) { return miningRateFactor; }
    function MAX_REWARD_ERA() public view returns(uint) {
        return _max_reward_era;
    }
    function getMiningReward() public view returns(uint) {
        return SafeMath.div(baseMiningReward(), 2 ** miningDifficulty());
    }
    function getChallengeNumber() public view returns(uint256) {
        return challengeNumber;
    }
    function maxSupplyForEra() public view returns(uint256) {
        return _maxSupplyForEra;
    }
    function baseMiningReward() public view returns(uint) {
        return _baseMiningReward;
    }
    function tokensMinted() public view returns(uint256) {
        return _tokensMinted;
    }
    function balanceOf(address who) public view returns (uint256) {
        return TokenInterface(_contract_token).balanceOf(who);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(_owner);
        _owner = address(0);
    }
    function contractProgress() public view returns(
        uint progress,
        uint currentBlock,
        uint nextAdjustment,
        uint currentRate,
        uint nextRate,
        uint currentTarget,
        uint nextTarget,
        uint currentDifficulty,
        uint nextDifficulty
    ){
        progress = epochCount();
        currentBlock = latestDifficultyPeriodStarted();
        nextAdjustment = currentBlock + blocksPerReadjustment();

        currentRate = getMiningReward();
        nextRate = getMiningRewardForPool();

        currentTarget = getMiningTarget();
        nextTarget = getMiningTarget();

        currentDifficulty = getMiningDifficulty();
        nextDifficulty = getMiningDifficulty();
    }
    function checkMintSolution(
        uint256 nonce,
        bytes32 digest,
        bytes32 newDigest,
        uint256 target
    )
        public
        view
        returns (bool)
    {
        require(nonce > block.timestamp);
        return keccak256(abi.encodePacked(nonce, msg.sender, digest)) <= target;
    }
    function _contract_voting() public view returns(VotingInterface) {
        return VotingInterface(contract_address_voting());
    }
    function epochCount() public view returns (uint) {
        return epochCounter;
    }
    function ACTIVE_STATE() public view returns(bool) {
        return STATE_ACTIVE == state;
    }
    function _MAXIMUM_TARGET() public view returns (uint) {
        return maximumTarget;
    }
    function challengeNumber() public view returns(uint) {
        return _challengeNumber;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function statistics()
        public
        view
        returns (
            address,
            uint,
            uint,
            uint
        )
    {
        return (
            _contract_token(),
            _tokensMinted,
            _maxSupply,
            _eraMaxSupply
        );
    }
    function gasPriceLimit() public view returns(uint) {
        return gasPriceLimit_;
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
        bytes memory read_and_write = abi.encodePacked(challenge_number, msg.sender, nonce);
        bytes32 digest = keccak256(read_and_write);
        return digest;
    }
    function _contract_masternode() public view returns(MasternodeInterface) {
        return MasternodeInterface(contract_masternode);
    }
    function QUOTIENT_LIMIT() public view returns(uint) {
        return _QUOTIENT_LIMIT;
    }
    function _contract_token() public view returns(TokenInterface) {
        return TokenInterface(contractToken);
    }
    function _internalMod() public view returns(MasternodeInterface) {
        return MasternodeInterface(_contract_masternode);
    }
    function latestDifficultyPeriodStarted() public view returns (uint256) {
        return progress.epoch;
    }
    function blocksPerReadjustment() public view returns (uint) {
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
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
    function tokenInterface() public view returns(TokenInterface) {
        return TokenInterface(_contract_token);
    }
    function setGasPriceLimit(uint8 limit_) public {
        require(msg.sender == owner);
        require(limit_ > 0);
        gasPriceLimit_ = limit_;
        emit GasPriceLimitSet(gasPriceLimit_);
    }
}


// dropped 4 malformed fragment(s) from the model output
