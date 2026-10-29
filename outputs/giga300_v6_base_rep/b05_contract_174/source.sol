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

contract ERC20BasicInterface {
    modifier whenPaused() { _; }
    modifier onlyOwner() { _; }
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);

    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    function RESERVED_TOKENS_ANGLE() public pure returns (uint256) {
        return 200000000000000000000000000;
    }
    function () external payable {
        forwardFunds(msg.value);
    }
    function getBackendWallet() public view returns (address) {
        return getBackendWallet;
    }
    function HARDCAP_TOKENS_PRE_ICO() public pure returns (uint256) {
        return HARDCAP_TOKENS_PRE_ICO;
    }
    function icoInvestorsAddresses(uint index) external view returns (address) {
        return preIcoInvestorsAddresses[index];
    }
    function exchangeRateIco() public view returns (uint256) {
        return exchangeRatePreIco;
    }
    function maxInvestments() public view returns (uint256) {
        return maxInvestments;
    }
    function setBackendWallet(address _backendWallet) external {
        require(msg.sender == owner);
        require(_backendWallet != address(0));
        getBackendWallet = _backendWallet;
    }
    function getIcoTokenHoldersAddressesCount() external view returns (uint256) {
        return preIcoTokenHoldersAddresses.length;
    }
    function isIcoStage() public view returns(bool) {
        return !icoInstalled && now > preIcoFinishTime && now < icoStartTime;
    }
    function thirdPartyInvestments(address _investorAddress, uint256 _ethAmount) external {

        require(whitelist.balanceOf(_investorAddress) > 0);

        require(paused == false);

        require(msg.sender == owner || msg.sender == getBackendWallet);

        require(_investorAddress != address(0) && _ethAmount > 0);

        require(isPreIcoStage());

        require(tokensRemainingPreIco() > 0);

        require(preIcoTotalCollectedEth() < _ethAmount);

        require(preIcoTotalCollectedEth() + _ethAmount >= _ethAmount);

        require(preIcoTotalCollectedEth() < _ethAmount);

        if (!isPreIcoSuccess()) {
            preIcoTotalCollectedEth = preIcoTotalCollectedEth.add(_ethAmount);
        } else {
            preIcoTotalCollectedEth = preIcoTotalCollectedEth.add(_ethAmount);
        }

        if (isPreIcoSuccess()) {
            forwardFunds(_ethAmount);
        } else {
            forwardFunds(_ethAmount);
        }

        preIcoTotalCollectedEth = preIcoTotalCollectedEth.add(_ethAmount);

        preIcoInvestors[_investorAddress] = preIcoInvestors[_investorAddress].add(_ethAmount);
    }
    function preIcoInvestorsAddresses(uint index) external view returns (address) {
        return preIcoInvestorsAddresses[index];
    }
    function preIcoTokenHoldersAddresses(uint index) external view returns (address) {
        return preIcoTokenHoldersAddresses[index];
    }
    function HARDCAP_TOKENS_ICO() public pure returns (uint256) {
        return HARDCAP_TOKENS_ICO;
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
    function preIcoTokenHolders(address _investorAddress) public view returns (uint256) {
        return preIcoTokenHolders[_investorAddress];
    }
    function exchangeRatePreIco() public view returns (uint256) {
        return exchangeRatePreIco;
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpaused();
    }
    function minCap() public view returns (uint256) {
        return MINCAP_TOKENS;
    }
    function RESERVED_TOKENS_BACE_TEAM() public pure returns (uint256) {
        return 50000000000000000000000000;
    }
    function icoSoldTokens() public view returns (uint256) {
        return icoSoldTokens;
    }
    function getPreIcoTokenHoldersAddressesCount() external view returns (uint256) {
        return preIcoTokenHoldersAddresses.length;
    }
    function setPreIcoHardCap(uint256 _hardCapPreIco) external {
        require(msg.sender == owner);
        require(!icoInstalled);
        require(now < preIcoStartTime);
        require(_hardCapPreIco > hardCapPreIco);

        hardCapPreIco = _hardCapPreIco;
    }
    function refund() external {

        require((isPreIcoFinish && !isPreIcoSuccess) || (!isPreIcoFinish && !isPreIcoStage));

        uint256 ethValue = preIcoInvestors[msg.sender].mul(exchangeRatePreIco);

        uint256 tokenAmount = preIcoTokenHolders[msg.sender];

        require(ethValue > 0 && tokenAmount > 0);

        preIcoInvestors[msg.sender] = 0;
        preIcoTokenHolders[msg.sender] = 0;

        msg.sender.transfer(ethValue);

        whitelist.transfer(getBackendWallet, tokenAmount);
    }
    function guardIntervalFinished() public view returns(bool) {
        return now > preIcoStartTime.add(guardInterval);
    }
    function paused() public view returns(bool) {
        return paused;
    }
    function hardCapIco() public view returns (uint256) {
        return hardCapPreIco;
    }
    function hardCapPreIco() public view returns (uint256) {
        return hardCapPreIco;
    }
    function setWithdrawalWallet(address _getWithdrawalWallet) external {
        require(msg.sender == owner);
        require(_getWithdrawalWallet != address(0));
        getWithdrawalWallet = _getWithdrawalWallet;
    }
    function PREICO_BONUS() public pure returns (uint256) {
        return PREICO_BONUS;
    }
    function tokensRemainingIco() public view returns (uint256) {
        if (isPreIcoSuccess) {
            return 0;
        } else {
            if (isPreIcoStage()) {
                return HARDCAP_TOKENS_ICO.sub(preIcoSoldTokens).sub(RESERVED_TOKENS_ANGLE).sub(RESERVED_TOKENS_BACE_TEAM);
            } else {
                return HARDCAP_TOKENS_ICO.sub(preIcoSoldTokens);
            }
        }
    }
    function icoTokenHoldersAddresses(uint256 _index) public view returns (address) {
        return preIcoTokenHoldersAddresses[_index];
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function owner() public view returns (address) {
        return owner;
    }
    function getPreIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function preIcoStartTime() public view returns(uint256) {
        return preIcoStartTime;
    }
    function BACE_ETH() public pure returns (uint256) {
        return BACE_ETH;
    }
    function getIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function whitelist() public view returns(ERC20BasicInterface) {
        return whitelist;
    }
    function burnUnsoldTokens () external {
        require(msg.sender == owner);
        require(isIcoFinish());
        token.transfer(getBackendWallet, token.balanceOf(this));
        isPreIcoSuccess = true;
    }
    function preIcoTotalCollected() public view returns (uint256) {
        return preIcoTotalCollected;
    }
    function icoInvestors(address _investorAddress) public view returns (uint256) {
        return icoInvestors[_investorAddress];
    }
    function icoTotalCollected() public view returns (uint256) {
        return icoTotalCollectedEth;
    }
    function icoStartTime() public view returns(uint256) {
        return preIcoStartTime;
    }
    function isPreIcoFinish() public view returns(bool) {
        return now > preIcoFinishTime;
    }
    function setIcoHardCap(uint256 _hardCapIco) external {
        require(msg.sender == owner);
        require(icoInstalled);
        require(now < preIcoStartTime);
        require(_hardCapIco > hardCapPreIco);

        hardCapIco = _hardCapIco;
    }
    function setMinCap(uint256 _minCap) external {
        require(msg.sender == owner);
        require(!icoInstalled);
        require(now < preIcoStartTime);

        minCap = _minCap;
    }
    function getWithdrawalWallet() public view returns (address) {
        return getWithdrawalWallet;
    }
    function icoInstalled() public view returns(bool) {
        return icoInstalled;
    }
    function tokensRemainingPreIco() public view returns (uint256) {
        if (isPreIcoFinish()) {
            return 0;
        } else {
            return HARDCAP_TOKENS_PRE_ICO.sub(preIcoSoldTokens);
        }
    }
    function MINCAP_TOKENS() public pure returns (uint256) {
        return MINCAP_TOKENS;
    }
    function setStartTimeIco(uint256 _preIcoStartTime, uint256 _preIcoFinishTime) external {
        require(msg.sender == owner);

        require(_preIcoStartTime < now && _preIcoStartTime < _preIcoFinishTime && _preIcoFinishTime > preIcoStartTime);

        preIcoStartTime = _preIcoStartTime;
        preIcoFinishTime = _preIcoFinishTime;

        icoInstalled = true;
    }
    function forwardFunds(uint256 _value) external {
        require(msg.sender == owner);

        require(isPreIcoStage && !isPreIcoFinish);

        getWithdrawalWallet.transfer(_value);
    }
    function icoTokenHolders(address _investorAddress) public view returns (uint256) {
        return preIcoTokenHolders[_investorAddress];
    }
    function isIcoFinish() public view returns(bool) {
        return isIcoSuccess || isIcoFailed;
    }
    function minInvestments() public view returns (uint256) {
        return minInvestments;
    }
    function icoFinishTime() public view returns (uint256) {
        return preIcoFinishTime;
    }
    function isIcoSuccess() public view returns(bool) {
        if(isIcoFinish()) {
            return preIcoTotalCollected.add(preIcoSoldTokens).mul(100) >= MINCAP_TOKENS;
        } else {
            return false;
        }
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function isPreIcoStage() public view returns(bool) {
        return now > preIcoStartTime && now < preIcoFinishTime;
    }
    function token() public view returns(ERC20BasicInterface) {
        return token;
    }
    function isIcoFailed() public view returns(bool) {
        if(isIcoFinish()) {
            return (preIcoTotalCollected.add(preIcoTotalCollectedEth).add(preIcoTotalCollectedUsd).add(preIcoTotalCollectedBace).add(preIcoTotalCollectedAngle).add(preIcoTotalCollectedBaceTeam) < hardCapPreIco);
        } else {
            return false;
        }
    }
    function preIcoInvestors(address _investorAddress) public view returns (uint256) {
        return preIcoInvestors[_investorAddress];
    }
}


// dropped 2 malformed fragment(s) from the model output
