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

contract Decompiled {


    function name() public constant returns (string) {
        return "Coined Token";
    }
    function approve(address _spender, uint256 _value) whenPaused returns (bool success) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        return super.approve(_spender, _value);
    }
    function setPauseMaster(address newPauseMaster) onlyPauseMaster returns (bool success) {
        if (newPauseMaster == 0x0) throw;
        pauseMaster = newPauseMaster;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) whenPaused returns (bool success) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function icoOpeningTime() constant returns (uint256) {
        return icoStart;
    }
    function decimals() constant returns (uint8 _decimals) {
        return 18;
    }
    function withdraw() external returns(bool success) {
        require(now > pauseEnd);

        return super.withdraw();
    }
    function returnWei() external onlyPauseMaster {
        require(phase() == Phase.Finalized);
        require(now > pauseEnd);

        pauseMaster.transfer(this.balance);
    }
    function upgrade(uint256 value) external {
        if (upgradeAgent == 0) throw;
        if (value <= 0) throw;
        if (balanceOf[msg.sender] <= 0) throw;
        balanceOf[msg.sender] = SafeMath.sub(balanceOf[msg.sender], value);
        totalSupply = SafeMath.add(totalSupply, value);
        totalUpgraded = SafeMath.add(totalUpgraded, value);
        upgradeAgent.upgradeFrom(msg.sender, value);
        Transfer(msg.sender, this, value);
    }
    function closingTime() constant returns (uint256) {
        return pauseEnd;
    }
    function upgradeAgent() public constant returns (UpgradeAgent) {
        return UpgradeAgent(upgradeMaster);
    }
    function upgradeMaster() external constant returns (UpgradeMaster) {
        return UpgradeMaster(upgradeMaster);
    }
    function decreaseApproval (
        address _spender,
        uint256 _subtractedValue
    )
        public
        whenNotPaused
        returns (bool success)
    {
        return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() onlyPauseMaster whenNotPaused returns (bool) {
        pauseEnd = now + 1 weeks;
        Pause();
        return true;
    }
    function owner() public constant returns (address owner) {
        return pauseMaster;
    }
    function bounty() public constant returns (address) {
        return bountyAddress;
    }
    function symbol() constant returns (string) {
        return "CTD";
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(now > pauseEnd);

        if (msg.sender == pauseMaster && phase() == Phase.Finalize) {
            return super.transfer(_to, _value);
        } else {
            return super.transfer(_to, _value);
        }
    }
    function setUpgradeAgent(address agent, uint32 releaseTime) external onlyUpgradeMaster {
        if (upgradeAgent()) throw;
        if (agent == 0x0 || releaseTime == 0) throw;
        if (releaseTime > now) throw;
        if (UpgradeAgent(agent).isOwner() != true) throw;
        if (totalSupply() != UpgradeAgent(agent).totalUpgraded()) throw;
        upgradeAgent = UpgradeAgent(agent);
        AgentReleased(upgradeAgent);

    }
    function phase() constant returns (Phase) {
        return Phase(currentPhase);
    }
    function setBounty(address beneficiary) onlyPauseMaster returns (bool success) {
        require(beneficiary != 0x0);

        bounty = beneficiary;
        return true;
    }
    function pauseMaster() external constant returns (address) {
        return pauseMaster;
    }
    function totalUpgraded() external constant returns (uint256) {
        return totalUpgraded_;
    }
    function increaseApproval (
        address _spender,
        uint _addedValue
    )
        whenNotPaused
        returns (bool success)
    {
        require(phase > 4);

        return super.increaseApproval(_spender, _addedValue);
    }
    function pauseEnd() external constant returns (uint256) {
        return pauseEnd;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function REVISION() external constant returns (string) { return pauseMaster; }
    function create() onlyOwner returns(bool success) {
        require(now > preIcoOpeningTime && now < preIcoClosingTime);

        uint256 tokensToCreate = 0;
        uint256 weiAmount = msg.value;

        if (now >= preIcoOpeningTime && now < preIcoClosingTime) {
            tokensToCreate = preIcoTokensPerEth.mul(weiAmount);
        } else {
            throw;
        }

        if (tokensToCreate == 0) throw;

        if (this.balance < tokensToCreate) throw;

        if (preIcoBonusAddress.send(msg.value)) {
            createTokens(preIcoBonusAddress, tokensToCreate);
        } else {
            throw;
        }

        return true;
    }
    function totalProceeds() external constant returns (uint256) {
        return totalSupply;
    }
    function transferOwnership(address newOwner) onlyPauseMaster {
        require(newOwner != address(0));
        OwnershipTransferred(pauseMaster, newOwner);
        pauseMaster = newOwner;
    }
    function preIcoOpeningTime() constant returns (uint256) {
        return preIcoStart;
    }
    function returnAllowedTime() external constant returns (uint256) {
        return returnEnd;
    }
    function setUpgradeMaster(address master) external onlyPauseMaster {
        if (master == 0x0) throw;
        upgradeMaster = master;
    }
}


// dropped 1 malformed fragment(s) from the model output
