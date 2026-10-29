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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract BaceToken is ERC20Basic {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => bool) frozenAccount;
    event FrozenFunds(address target, bool frozen);
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier canTransfer(address _from, uint256 _value) {
        require(!frozenAccount[_from]);
        require(_value > 0);
        require(balances[msg.sender] >= _value);
        require(balances[_from].sub(_value) >= 0);
        require(balances[_to].add(_value) >= 0);
        _;
    }

    function transfer(address _to, uint256 _value) canTransfer(msg.sender, _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function RESERVED_TOKENS_ANGLE() public constant returns (uint256) {
      return reservedTokensAngle;
    }
    function () external payable {
        sellTokens();
    }
    function getBackendWallet() public view returns (address) {
      return getBackendWallet;
    }
    function HARDCAP_TOKENS_PRE_ICO() public constant returns (uint256) {
      return hardCapPreIco;
    }
    function icoInvestorsAddresses(uint256 index) external view returns (address) {
      return icoInvestorsAddresses[index];
    }
    function exchangeRateIco() public view returns (uint256) {
      return exchangeRateIco;
    }
    function maxInvestments() public view returns (uint256) {
      return maxInvestments;
    }
    function setBackendWallet(address _backendWallet) external onlyOwner {
      require(_backendWallet != address(0));
      getBackendWallet = _backendWallet;
    }
    function getIcoTokenHoldersAddressesCount() external view returns (uint256) {
      return icoTokenHoldersAddresses.length;
    }
    function isIcoStage() public view returns(bool) {
      return isIcoStage;
    }
    function thirdPartyInvestments(address _investor, uint256 _tokensAmount) external onlyBackendWallet {
        require(_tokensAmount > 0);

        require(!isPreIcoStage && !isIcoStage);

        require(now > preIcoFinishTime && now < icoStartTime);

        require(_tokensAmount.add(tokensRemainingPreIco) <= hardCapPreIco.sub(reservedTokensAngle));

        require(_tokensAmount <= hardCapIco.sub(reservedTokensBaceTeam));

        require(_tokensAmount >= tokensRemainingPreIco);

        if (!isIcoFailed) {
            if (preIcoTokenHolders[_investor] == 0) {
                preIcoTokenHolders[_investor] = _tokensAmount;
                preIcoTokenHoldersAddresses.push(_investor);
            } else {
                preIcoTokenHolders[_investor] = preIcoTokenHolders[_investor].add(_tokensAmount);
            }

            tokensRemainingPreIco = tokensRemainingPreIco.add(_tokensAmount);

            token.transferFrom(getBackendWallet, _investor, _tokensAmount);
        } else {
            token.transferFrom(getBackendWallet, _investor, _tokensAmount);
        }
    }
    function preIcoInvestorsAddresses(uint256 index) external view returns (address) {
      return preIcoInvestorsAddresses[index];
    }
    function preIcoTokenHoldersAddresses(uint256 index) external view returns (address) {
      return preIcoTokenHoldersAddresses[index];
    }
    function HARDCAP_TOKENS_ICO() public pure returns (uint256) {
      return 100000000000000000000000000;
    }
    function guardInterval() public view returns (uint256) {
      return guardInterval;
    }
    function preIcoFinishTime() public view returns (uint256) {
      return preIcoFinishTime;
    }
    function preIcoSoldTokens() public view returns (uint256) {
      return preIcoSoldTokens;
    }
    function preIcoTokenHolders(address _investor) public view returns (uint256) {
      return preIcoTokenHolders[_investor];
    }
    function exchangeRatePreIco() public view returns (uint256) {
      return exchangeRatePreIco;
    }
    function unpause() external onlyOwner whenPaused {
      paused = false;
      emit Unpause();
    }
    function minCap() public view returns (uint256) {
      return minCap;
    }
    function RESERVED_TOKENS_BACE_TEAM() public constant returns (uint256) {
      return reservedTokensBaceTeam;
    }
    function icoSoldTokens() public view returns (uint256) {
      return icoSoldTokens;
    }
    function getPreIcoTokenHoldersAddressesCount() external view returns (uint256) {
      return preIcoTokenHoldersAddresses.length;
    }
    function setPreIcoHardCap(uint256 _hardCapPreIco) external onlyOwner whenPreIcoNotStarted {
        require(_hardCapPreIco <= hardCapPreIco);
        hardCapPreIco = _hardCapPreIco;
    }
    function whenPreIcoNotStarted() public view returns(bool) {
      return now < preIcoStartTime;
    }
    function refund() external {
        require(isPreIcoFinish && !isIcoStage);

        uint256 tokensAmount = preIcoInvestors[msg.sender];
        uint256 weiAmount = preIcoTokenHolders[msg.sender];

        require(tokensAmount > 0 && weiAmount > 0);

        preIcoInvestors[msg.sender] = 0;
        preIcoTokenHolders[msg.sender] = 0;
        icoTokenHolders[msg.sender] = 0;
        icoInvestors[msg.sender] = 0;

        msg.sender.transfer(tokensAmount);

        token.burn(msg.sender, weiAmount);
    }
    function guardIntervalFinished() public view returns(bool) {
      return now > add(guardInterval, preIcoFinishTime);
    }
    function paused() public view returns (bool) {
      return paused;
    }
    function hardCapIco() public view returns (uint256) {
      return hardCapIco;
    }
    function hardCapPreIco() public view returns (uint256) {
      return hardCapPreIco;
    }
    function setWithdrawalWallet(address _withdrawalWallet) external onlyOwner {
      require(_withdrawalWallet != address(0));
      getWithdrawalWallet = _withdrawalWallet;
    }
    function PREICO_BONUS() public pure returns (uint256) {
      return 100;
    }
    function tokensRemainingIco() public view returns (uint256) {
      if (!isIcoStage) {
        return 0;
      } else {
        if (now > preIcoFinishTime) {
          return hardCapIco.sub(icoSoldTokens).sub(reservedTokensAngle.add(reservedTokensBaceTeam));
        } else {
          return hardCapIco.sub(icoSoldTokens);
        }
      }
    }
    function icoTokenHoldersAddresses(uint256 index) external view returns (address) {
      return icoTokenHoldersAddresses[index];
    }
    function pause() external onlyOwner whenNotPaused {
      paused = true;
      emit Pause();
    }
    function owner() public view returns (address) {
      return owner;
    }
    function getPreIcoInvestorsAddressesCount() external view returns (uint256) {
      return preIcoInvestorsAddresses.length;
    }
    function preIcoStartTime() public view returns (uint256) {
      return preIcoStartTime;
    }
    function BACE_ETH() public pure returns (string) {
      return "0.001";
    }
    function getIcoInvestorsAddressesCount() external view returns (uint256) {
      return icoInvestorsAddresses.length;
    }
    function whitelist() public view returns (address) {
      return whitelist;
    }
    function burnUnsoldTokens() external onlyOwner {
      require(isPreIcoFinish());
      token.transfer(getBackendWallet, token.balanceOf(this));
      guardIntervalFinished = true;
    }
    function preIcoTotalCollected() public view returns (uint256) {
      return preIcoTotalCollected;
    }
    function sellTokens() public payable {
      buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address beneficiary, uint256 weiAmount) internal {
      require(beneficiary != address(0));
      require(weiAmount >= minInvestments);

      uint256 tokens = weiAmount.mul(exchangeRatePreIco);

      require(tokens.add(preIcoSoldTokens) <= hardCapPreIco);

      require(tokensRemainingPreIco >= tokens);

      preIcoInvestors[beneficiary] = preIcoInvestors[beneficiary].add(tokens);
      preIcoSoldTokens = preIcoSoldTokens.add(tokens);
      preIcoTotalCollected = preIcoTotalCollected.add(weiAmount);
      preIcoTokenHolders[beneficiary] = preIcoTokenHolders[beneficiary].add(tokens);
      preIcoTokenHoldersAddresses.push(beneficiary);
      emit SellTokens(beneficiary, weiAmount, tokens);
    }
    function icoInvestors(address _investor) public constant returns (uint256) {
      return icoInvestors[_investor];
    }
    function icoTotalCollected() public view returns (uint256) {
      return icoTotalCollected;
    }
    function icoStartTime() public view returns (uint256) {
      return icoStartTime;
    }
    function isPreIcoFinish() public view returns(bool) {
      return now > preIcoFinishTime;
    }
    function setIcoHardCap(uint256 _hardCapIco) external onlyOwner whenPreIco {
      require(_hardCapIco > hardCapIco);
      hardCapIco = _hardCapIco;
    }
    function setMinCap(uint256 _minCap) external onlyOwner whenPreIcoStage {
      minCap = _minCap;
    }
    function getWithdrawalWallet() public constant returns (address) {
      return getWithdrawalWallet;
    }
    function icoInstalled() public view returns(bool) {
      return isIcoStage;
    }
    function tokensRemainingPreIco() public view returns (uint256) {
      if (!isPreIcoStage) {
        return 0;
      } else {
        return hardCapPreIco.sub(preIcoSoldTokens);
      }
    }
    function MINCAP_TOKENS() public pure returns (uint256) {
      return 100000000000000000000000000;
    }
    function setStartTimeIco(uint256 _preIcoStartTime, uint256 _icoFinishTime) external onlyOwner {
        require(_preIcoStartTime < now && _icoFinishTime > _preIcoStartTime && _preIcoStartTime < preIcoStartTime);
        preIcoStartTime = _preIcoStartTime;
        icoFinishTime = _icoFinishTime;
        isPreIcoStage = true;
    }
    function forwardFunds(uint256 _amount) external onlyOwner {
      require(isPreIcoFinish || isIcoFinish);

      getBackendWallet.transfer(_amount);
    }
    function icoTokenHolders(address _investor) public constant returns (uint256) {
      return icoTokenHolders[_investor];
    }
    function isIcoFinish() public view returns(bool) {
      return isIcoFinish;
    }
    function minInvestments() public view returns (uint256) {
      return minInvestments;
    }
    function icoFinishTime() public view returns (uint256) {
      return icoFinishTime;
    }
    function isIcoSuccess() public view returns(bool) {
      return isIcoFinish && (hardCapIco.add(tokensRemainingIco) >= minCap);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function isPreIcoStage() public view returns(bool) {
      return now > preIcoStartTime && now < preIcoFinishTime;
    }
    function token() external view returns (ERC20Basic) {
      return token;
    }
    function isIcoFailed() public view returns(bool) {
      return !isIcoSuccess && isIcoFinish;
    }
    function preIcoInvestors(address _investor) public view returns (uint256) {
      return preIcoInvestors[_investor];
    }
}

