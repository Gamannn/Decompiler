pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract TokenUpgradeable {


    function TokenUpgradeable() {}
    function upgradeFrom(address _from, uint256 _value) payable returns(bool success);
    function tokenName() constant returns(string name);
    function tokenSymbol() constant returns(string symbol);
    function tokenDecimal() constant returns(uint8 decimal);
    function tokenTotalSupply() constant returns(uint256 totalSupply);
    function tokenOwner() constant returns(address owner);
    function tokenCreationDate() constant returns(uint256 creationDate);
    function tokenBaseURI() constant returns(string baseURI);
    function tokenIsMintable() constant returns(bool mintable);
    function tokenIsBurnable() constant returns(bool burnable);
    function tokenIsUpgradable() constant returns(bool upgradable);
    function tokenIsTransferable() constant returns(bool transferable);
    function tokenIsPausable() constant returns(bool pausable);
    function tokenIsFreezable() constant returns(bool freezable);
    function tokenIsWhitelistable() constant returns(bool whitelistable);
    function tokenIsBlacklistable() constant returns(bool blacklistable);
    function tokenIsRevocable() constant returns(bool revocable);
    function tokenIsRefundable() constant returns(bool refundable);
    function tokenIsRefundableOnlyOnce() constant returns(bool refundableOnlyOnce);
    function tokenIsRefundableWithCap() constant returns(bool refundableWithCap);
    function tokenIsRefundableWithDeadline() constant returns(bool refundableWithDeadline);
    function tokenIsRefundableWithCapAndDeadline() constant returns(bool refundableWithCapAndDeadline);
    function tokenIsRefundableWithCapAndWhitelist() constant returns(bool refundableWithCapAndWhitelist);
    function tokenIsRefundableWithDeadlineAndWhitelist() constant returns(bool refundableWithDeadlineAndWhitelist);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelist() constant returns(bool refundableWithCapAndDeadlineAndWhitelist);
    function tokenIsRefundableWithCapAndBlacklist() constant returns(bool refundableWithCapAndBlacklist);
    function tokenIsRefundableWithDeadlineAndBlacklist() constant returns(bool refundableWithDeadlineAndBlacklist);
    function tokenIsRefundableWithCapAndDeadlineAndBlacklist() constant returns(bool refundableWithCapAndDeadlineAndBlacklist);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklist() constant returns(bool refundableWithCapAndWhitelistAndBlacklist);
    function tokenIsRefundableWithDeadlineAndWhitelistAndBlacklist() constant returns(bool refundableWithDeadlineAndWhitelistAndBlacklist);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelistAndBlacklist() constant returns(bool refundableWithCapAndDeadlineAndWhitelistAndBlacklist);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklistAndRefundAddress() constant returns(bool refundableWithCapAndWhitelistAndBlacklistAndRefundAddress);
    function tokenIsRefundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddress() constant returns(bool refundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddress);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddress() constant returns(bool refundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddress);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValue() constant returns(bool refundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValue);
    function tokenIsRefundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValue() constant returns(bool refundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValue);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValue() constant returns(bool refundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValue);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken() constant returns(bool refundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken);
    function tokenIsRefundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken() constant returns(bool refundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken() constant returns(bool refundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundToken);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee() constant returns(bool refundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee);
    function tokenIsRefundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee() constant returns(bool refundableWithDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee);
    function tokenIsRefundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee() constant returns(bool refundableWithCapAndDeadlineAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFee);
    function tokenIsRefundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFeeAndRefundLimit() constant returns(bool refundableWithCapAndWhitelistAndBlacklistAndRefundAddressAndRefundValueAndRefundTokenAndRefundFeeAndRefundLimit);
    function name() constant returns(string name) { name; }
    function approve(address _spender, uint256 _amount) returns (bool success) {

        require(now > icoClosingTime());

        require(msg.sender != _spender && phase() == PHASE_4);

        require(_amount == 0 || balances[msg.sender][_spender] == 0);

        return super.approve(_spender, _amount);
    }
    function setPauseMaster(address master) external returns(bool success) {
        require(msg.sender == owner);

        if(master == address(0)) throw;

        pauseMaster = master;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {

        require(now > icoClosingTime);

        if (_msgSender() != _from && getPhase() != PHASE.FREEZE) revert();

        return super.transferFrom(_from, _to, _amount);
    }
    function _msgSender() internal constant returns (address sender) {
        assembly {
            sender := msg.sender
        }
    }
    function getPhase() internal constant returns(PHASE) {
        if (now < preIcoOpeningTime) return PHASE.PREICO;
        else if (now < icoOpeningTime) return PHASE.ICO;
        else if (now < postIcoOpeningTime) return PHASE.POSTICO;
        else if (now < returnAllowedTime) return PHASE.RETURN;
        else return PHASE.FREEZE;
    }
    function icoOpeningTime() constant returns(uint256 openingTime) { openingTime = icoOpeningTime; }
    function decimals() constant returns(uint8 decimal){
        return 18;
    }
    function withdraw() external returns(bool success) {
        require(now > saleClosingTime());
        return super.withdraw();
    }
    function returnWei() external {
        require(msg.sender == owner);
        require(phase() == PHASE_4);
        require(now > returnAllowedTime());
        address(this).transfer(this.balance);
    }
    function upgrade(uint256 value) external {

        if(upgradeAgent == address(0)) revert();

        if(value <= 0) revert();

        if(balanceOf[msg.sender] <= 0) revert();

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], value);

        totalSupply = SafeMath.sub(totalSupply, value);

        totalUpgraded = SafeMath.add(totalUpgraded, value);

        if(!upgradeAgent.upgradeFrom(msg.sender, value)) revert();

        Transfer(msg.sender, value);
    }
    function closingTime() constant returns(uint256 time) {
        return _closingTime;
    }
    function upgradeAgent() constant returns(UpgradeAgent) {
        return UpgradeAgent(upgradeAgent_);
    }
    function upgradeMaster() constant returns(address master) {
        return upgradeMaster_;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) returns (bool success) {

        require(now > icoClosingTime());

        require(msg.sender != address(upgradeMaster()) && phase() == PHASE.FREEZE);

        return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() onlyPauser canPause returns (bool success) {
        require(pausedAt == 0);
        pausedAt = now + 1 weeks;
        Pause();
        return true;
    }
    function owner() constant returns (address) {
        return owner_;
    }
    function bounty() constant returns (address) {
        return _bounty;
    }
    function symbol() constant returns(string symbol) { symbol; }
    function transfer(address _to, uint256 _amount) returns (bool success) {

        require(now > saleClosingTime());

        require(msg.sender != address(this) && phase() == PHASE.FREEZE);

        return super.transfer(_to, _amount);
    }
    function setUpgradeAgent(address agent, uint32 version) external {

        if(msg.sender != upgradeMaster) throw;

        if(upgradeAgent != address(0)) throw;

        if(agent == address(0) && version == 0) throw;

        if(!TokenUpgradeable(agent).isUpgradeAgent()) throw;

        if(version != getRevision()) throw;

        upgradeAgent = agent;

        UpgradeAgentSet(upgradeAgent);
    }
    function phase() constant returns(Phase) {
        return Phase(phaseNumber);
    }
    function setBounty(address _addr) external returns(bool success) {
        require(msg.sender == owner);

        if (_addr != address(0)) {
            bounty = _addr;
            return true;
        } else {
            return false;
        }
    }
    function pauseMaster() external constant returns (address master) {
        return pauseMaster_;
    }
    function totalUpgraded() constant returns(uint256) {
        return totalUpgraded_;
    }
    function increaseApproval (address _spender, uint _addedValue)
        returns (bool success) {

        require(now > icoClosingTime());

        require(msg.sender != _spender && phase() == Phase.PAUSED);

        return super.increaseApproval(_spender, _addedValue);
    }
    function pauseEnd() constant returns(uint256 time) {
        return pauseEndTime;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function REVISION() external constant returns(bytes32 revision) { assembly { revision := sload(3) } }
    function create() external payable returns(bool success) {

        require(msg.value > 0 && now >= preIcoOpeningTime() && now < icoOpeningTime());

        if (!createTokens()) {
            revert();
        }

        return true;
    }
    function totalProceeds() constant returns(uint256 amount) {
        return proceeds;
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function preIcoOpeningTime() constant returns(uint256 time) {
        return preIcoStart;
    }
    function returnAllowedTime() constant returns(uint256 time) {
        return returnAllowedTime_;
    }
    function setUpgradeMaster(address master) external {
        require(msg.sender == owner);
        require(master != address(0));
        upgradeMaster = master;
    }
}

