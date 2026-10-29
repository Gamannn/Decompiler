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
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract PreIco {
    using SafeMath for uint256;
    address public owner;
    bool public paused = false;
    ERC20BasicInterface public whitelist;
    uint256 public maxInvestments;
    uint256 public minInvestments;
    bool public icoInstalled = false;
    address public getBackendWallet;
    address public getWithdrawalWallet;
    uint256 public preIcoStartTime;
    uint256 public preIcoFinishTime;
    uint256 public guardInterval;
    bool public guardIntervalFinished = false;
    bool public isPreIcoStage = true;
    bool public isPreIcoFinish = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    uint256 constant public PREICO_BONUS = 20;
    uint256 constant public BACE_ETH = 708;
    uint256 constant public HARDCAP_TOKENS_PRE_ICO = 1000000000000000000000000000;
    uint256 constant public MINCAP_TOKENS = 100000000000000000000000000;
    uint256 constant public HARDCAP_TOKENS_ICO = 400000000000000000000000000;
    uint256 constant public RESERVED_TOKENS_ANGLE = 200000000000000000000000000;
    uint256 constant public RESERVED_TOKENS_BACE_TEAM = 50000000000000000000000000;
    ERC20BasicInterface public token;
    mapping(address => uint256) public preIcoInvestors;
    address[] public preIcoInvestorsAddresses;
    uint256 public preIcoTotalCollected;
    uint256 public preIcoSoldTokens;
    mapping(address => uint256) public preIcoTokenHolders;
    address[] public preIcoTokenHoldersAddresses;
    uint256 public hardCapPreIco;
    uint256 public preIcoStartTime;
    uint256 public preIcoFinishTime;
    uint256 public exchangeRatePreIco;
    uint256 public tokensRemainingPreIco;
    uint256 public preIcoTotalCollectedEth;
    uint256 public preIcoTotalCollectedUsd;
    uint256 public preIcoTotalCollectedBace;
    uint256 public preIcoTotalCollectedAngle;
    uint256 public preIcoTotalCollectedBaceTeam;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoSuccess = false;
    bool public isPreIcoFailed = false;
    bool public isPreIcoFinish = false;

    function () external payable {
        forwardFunds(msg.value);
    }
    function icoInvestorsAddresses(uint index) external view returns (address) {
        return preIcoInvestorsAddresses[index];
    }
    function exchangeRateIco() public view returns (uint256) {
        return exchangeRatePreIco;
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
    function preIcoTokenHolders(address _investorAddress) public view returns (uint256) {
        return preIcoTokenHolders[_investorAddress];
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpaused();
    }
    function minCap() public view returns (uint256) {
        return MINCAP_TOKENS;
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
    function hardCapIco() public view returns (uint256) {
        return hardCapPreIco;
    }
    function setWithdrawalWallet(address _getWithdrawalWallet) external {
        require(msg.sender == owner);
        require(_getWithdrawalWallet != address(0));
        getWithdrawalWallet = _getWithdrawalWallet;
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
    function getPreIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function getIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function burnUnsoldTokens () external {
        require(msg.sender == owner);
        require(isIcoFinish());
        token.transfer(getBackendWallet, token.balanceOf(this));
        isPreIcoSuccess = true;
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
