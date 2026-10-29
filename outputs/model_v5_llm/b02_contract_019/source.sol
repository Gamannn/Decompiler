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

contract UpgradeAgent {
  uint256 public originalTotalSupply;
  function upgradeFrom(uint256 sourceAmount) public payable returns (uint256);
  function isUpgradeAgent() public constant returns (bool) {
    return true;
  }
  function getOriginalSupply() public constant returns (uint256);
}

contract IUpgradeAgent {
  uint256 public originalTotalSupply;
  function upgradeFrom(uint256 _value, address _from) public;
  function isUpgradeAgent() public constant returns (bool) {
    return true;
  }
  function getOriginalSupply() public constant returns (uint256);
}

contract IUpgradeMaster {
  function upgrade(IUpgradeAgent agent, uint256 value) public;
}

contract Decompiled {


    function approve(address _spender, uint256 _value) returns (bool success) {
      require(pauseEnd < now);

      require(msg.sender != owner || phase() > PHASE.BOUNTY);

      require((_value == 0) || (allowed[msg.sender][_spender] == 0));

      return super.approve(_spender, _value);
    }
    function setPauseMaster(address _pauseMaster) public returns (bool) {
      require(msg.sender == owner);
      require(_pauseMaster != address(0));

      pauseMaster = _pauseMaster;
      return true;
    }
    function totalSupply() constant returns (uint256 totalSupply) {}
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
    	require(now > pauseEnd);
    	require(msg.sender != owner && phase() == PHASE.FINAL);

    	return super.transferFrom(_from, _to, _value);
    }
    function icoOpeningTime() constant returns (uint256) {
    	return pauseEnd;
    }
    function decimals() constant returns (uint8 _decimals) {
      return decimals;
    }
    function withdraw() returns (bool success) {
        require(pauseEnd < now);

        return super.withdraw();
    }
    function returnWei() external {
      require(msg.sender == owner);

      _returnAllow();
    }
    function _returnAllow() internal {
      var currentPhase = phase();

      require(currentPhase == PHASE.FINAL_REDUCTION);

      require(now > TOTAL_CREATION_FINAL_REDUCTION_TIME);

      if (!owner.send(this.balance)) revert();
    }
    function upgrade(uint256 value) external {
      require(upgradeAgent != 0);
      require(value > 0);
      require(balances[msg.sender] > 0);

      var fromBalance = balances[msg.sender];
      balances[msg.sender] = fromBalance.sub(value);
      totalSupply = totalSupply.sub(value);
      totalUpgraded = totalUpgraded.add(value);
      UpgradeAgent upgradeAgentInst = UpgradeAgent(upgradeAgent);
      upgradeAgentInst.upgradeFrom.value(0)(value);
      BalanUpgrade(msg.sender, upgradeAgent, value);
    }
    function BalanUpgrade(address indexed _from, address indexed _agent, uint256 _value) private {
      UpgradeAgent agent = UpgradeAgent(_agent);
      require(agent.isUpgradeAgent());
      require(agent.getOriginalSupply() == originalTotalSupply);
      require(agent.originalTotalSupply().add(_value) == agent.totalSupply());

      BalanUpgrade(_from, _agent, _value);
    }
    function closingTime() public constant returns (uint256) {
      return pauseEnd;
    }
    function upgradeAgent() public constant returns (UpgradeAgent) {
      return UpgradeAgent(upgradeAgent);
    }
    function upgradeMaster() public constant returns (address master) {
      return upgradeMaster;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
      returns (bool success) {
      require(now > pauseEnd);
      require(msg.sender == owner && (REVISION > 4));
      return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
      return balances[_owner];
    }
    function pause() public returns (bool) {
      require(msg.sender == pauseMaster);
      require(pauseEnd == 0);

      pauseEnd = now + 1 days;
      Pause();
      return true;
    }
    function owner() public constant returns (address owner) {
      return owner;
    }
    function bounty() constant returns (address) {
      return upgradeMaster;
    }
    function symbol() public constant returns (string) { return symbol; }
    function transfer(address _to, uint256 _value) returns (bool success) {
    	require(now > pauseEnd);

    	require(msg.sender == owner && phase() == 4);

    	return super.transfer(_to, _value);
    }
    function setUpgradeAgent(address _agent, uint32 revision) external {
      require(msg.sender == upgradeMaster);
      require(upgradeAgent == 0x0);

      require(_agent != 0x0 && revision != 0);

      if (_upgradeAgentImplementation(_agent).revNumber() == revision) {
        revert();
      } else if (_upgradeAgentImplementation(_agent).revNumber() != revision) {
        revert();
      } else if (totalSupply != _upgradeAgentImplementation(_agent).totalSupply()) {
        revert();
      } else {
        upgradeAgent = _agent;
        UpgradeAgentSet(upgradeAgent);
      }
    }
    function _upgradeAgentImplementation(address agent) internal returns (UpgradeAgent) {
      return UpgradeAgent(agent);
    }
    function phase() constant returns (Phase) {
      Phase p;
      if (now < preIcoOpeningTime) p = Phase.PREICO;
      else if (now < icoOpeningTime) p = Phase.ICO;
      else if (now < pauseEnd) p = Phase.PAUSED;
      else if (now < returnAllowedTime) p = Phase.FINAL;
      else if (now < returnAllowedTime+1 weeks) p = Phase.RETURN1;
      else if (now < returnAllowedTime+2 weeks) p = Phase.RETURN2;
      else if (now < returnAllowedTime+3 weeks) p = Phase.RETURN3;
      else if (now < returnAllowedTime+4 weeks) p = Phase.RETURN4;
      else if (now < returnAllowedTime+5 weeks) p = Phase.RETURN5;
      else if (now < returnAllowedTime+6 weeks) p = Phase.RETURN6;
      else if (now < returnAllowedTime+7 weeks) p = Phase.RETURN7;
      else if (now < returnAllowedTime+8 weeks) p = Phase.RETURN8;
      else if (now < returnAllowedTime+9 weeks) p = Phase.RETURN9;
      else if (now < returnAllowedTime+10 weeks) p = Phase.RETURN10;
      else if (now < returnAllowedTime+11 weeks) p = Phase.RETURN11;
      else if (now < returnAllowedTime+12 weeks) p = Phase.RETURN12;
      else if (now < returnAllowedTime+13 weeks) p = Phase.RETURN13;
      else if (now < returnAllowedTime+14 weeks) p = Phase.RETURN14;
      else if (now < returnAllowedTime+15 weeks) p = Phase.RETURN15;
      else if (now < returnAllowedTime+16 weeks) p = Phase.RETURN16;
      else if (now < returnAllowedTime+17 weeks) p = Phase.RETURN17;
      else if (now < returnAllowedTime+18 weeks) p = Phase.RETURN18;
      else if (now < returnAllowedTime+19 weeks) p = Phase.RETURN19;
      else if (now < returnAllowedTime+20 weeks) p = Phase.RETURN20;
      else if (now < returnAllowedTime+21 weeks) p = Phase.RETURN21;
      else if (now < returnAllowedTime+22 weeks) p = Phase.RETURN22;
      else if (now < returnAllowedTime+23 weeks) p = Phase.RETURN23;
      else if (now < returnAllowedTime+24 weeks) p = Phase.RETURN24;
      else throw;
      return p;
    }
    function setBounty(address _bountyAddress) public returns (bool) {
      require(msg.sender == owner);

      require(_bountyAddress != 0x0);

      bounty = _bountyAddress;

      return true;
    }
    function pauseMaster () constant returns (address) {
      return pauseMaster;
    }
    function totalUpgraded() public constant returns (uint256) {
      return totalUpgraded;
    }
    function increaseApproval (address _spender, uint _addedValue)
       returns (bool success) {
           require(now > pauseEnd);
           require(msg.sender == owner && REVISION == 4);

           return super.increaseApproval(_spender, _addedValue);
    }
    function pauseEnd() public constant returns (uint256) {
      return pauseEnd;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function REVISION() constant returns (uint32) {
      return REVISION;
    }
    function totalProceeds() public constant returns (uint256) {
      return totalProceeds;
    }
    function transferOwnership(address newOwner) onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function preIcoOpeningTime() constant returns (uint256) {
    	return preIcoOpeningTime_;
    }
    function returnAllowedTime() constant returns (uint256) {
      return pauseEnd;
    }
    function setUpgradeMaster(address _upgradeMaster) {
      require(msg.sender == owner);
      require(_upgradeMaster != 0x0);

      upgradeMaster = _upgradeMaster;
    }
}

// dropped 2 malformed fragment(s) from the model output
