pragma solidity ^0.4.18;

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

contract Decompiled {


    function name() public view returns(string) {
      return "Contract Token";
    }
    function approve(address _spender, uint256 _value) public duringIcoOnly returns (bool) {
      require(super.approve(_spender, _value));
      return true;
    }
    function setPauseMaster(address _pauseMaster) external onlyOwner returns (bool) {
      require(_pauseMaster != address(0));
      pauseMaster = _pauseMaster;
      return true;
    }
    function totalSupply() public view returns (uint256) {
      return _totalSupply;
    }
    function icoOpeningTime() public view returns (uint256) {
      return icoOpeningTime;
    }
    function decimals() public view returns (uint8) {
      return DECIMALS;
    }
    function withdraw() external returns(bool success) {
      require(now > pauseEnd);

      return super.withdraw();
    }
    function returnWei() external onlyOwnerOrPauseMasterOrUpgradeMasterOrUpgradeAgent onlyReturnAllowedTime {
      owner.transfer(this.balance);
    }
    function upgrade(uint256 _value) external {
      require(upgradeMaster != address(0));
      require(_value > 0);
      require(balances[msg.sender] > 0);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      _totalSupply = _totalSupply.sub(_value);
      totalUpgraded = totalUpgraded.add(_value);
      Upgrade(msg.sender, upgradeAgent, _value);
    }
    function closingTime() public view returns (uint256) {
      return closingTime;
    }
    function upgradeAgent() public view returns (address agent) {
      return upgradeAgent;
    }
    function upgradeMaster() public view returns (address) {
      return upgradeMaster;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
      return balances[_owner];
    }
    function pause() onlyOwnerOrPauseMaster returns (bool) {
      require(upgradeAgent == address(0));
      pauseEnd = now + 1 weeks;
      Pause();
      return true;
    }
    function owner() public view returns (address) {
      return super.owner();
    }
    function bounty() public view returns (uint256) {
      return bounty;
    }
    function symbol() public view returns(string) {
      return SYMBOL;
    }
    function phase() public view returns (string) {
      if (now < preIcoOpeningTime) {
        return 'PREICO';
      } else if (now >= preIcoOpeningTime && now < icoOpeningTime) {
        return 'PREICO_OPENING';
      } else if (now >= icoOpeningTime && now < returnAllowedTime) {
        return 'ICO';
      } else if (now >= returnAllowedTime && now < pauseEnd) {
        return 'RETURN_ALLOWED';
      } else if (now >= pauseEnd) {
        return 'PAUSE_END';
      } else {
        revert();
      }
    }
    function setBounty(address _addr) external onlyOwner returns (bool success) {
      require(_addr != address(0));
      bounty = _addr;
      return true;
    }
    function pauseMaster() public view returns (address) {
      return pauseMaster;
    }
    function totalUpgraded() public view returns (uint256) {
      return totalUpgraded;
    }
    function increaseApproval (address _spender, uint _addedValue) public whenNotPaused returns (bool success) {
      require(now > pauseEnd);

      require((msg.sender != owner) || (REVISION <= 4));

      return super.increaseApproval(_spender, _addedValue);
    }
    function pauseEnd() public view returns (uint256) {
      return pauseEnd;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function REVISION() public view returns (string) {
      return "v1.0.0";
    }
    function create() external onlyPreIcoOpenningTime returns (bool success) {
      uint256 amount = 100000000000000000000000000;
      require(amount <= _totalSupply);

      balances[msg.sender] += amount;
      _totalSupply -= amount;

      Create(msg.sender, amount);

      return true;
    }
    function totalProceeds() public view returns (uint256) {
      return totalProceeds;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      super.transferOwnership(newOwner);
    }
    function preIcoOpeningTime() public view returns (uint256) {
      return preIcoOpeningTime;
    }
    function returnAllowedTime() public view returns (uint256) {
      return returnAllowedTime;
    }
    function setUpgradeMaster(address _upgradeMaster) external onlyOwner {
      require(_upgradeMaster != address(0));
      upgradeMaster = _upgradeMaster;
    }
}

// dropped 5 malformed fragment(s) from the model output
