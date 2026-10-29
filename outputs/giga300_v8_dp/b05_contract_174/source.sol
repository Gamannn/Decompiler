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

contract Whitelist is Ownable {
    modifier onlyOwner() { _; }
    modifier Ownable() { _; }
    using SafeERC20 for ERC20Basic;

    struct WhitelistedUser {
        bool whitelisted;
        uint256 amount;
    }

    mapping (address => WhitelistedUser) users;

    event UserAddedToWhitelist(address indexed userAddress, uint256 amount);

    event UserRemovedFromWhitelist(address indexed userAddress);

    function addUserToWhitelist(address _userAddress, uint256 _amount) external onlyOwner {
        require(_userAddress != address(0));
        require(_amount > 0);

        users[_userAddress].whitelisted = true;
        users[_userAddress].amount = _amount;

        UserAddedToWhitelist(_userAddress, _amount);
    }

    function removeUserFromWhitelist(address _userAddress) external onlyOwner {
        require(_userAddress != address(0));

        delete users[_userAddress];

        UserRemovedFromWhitelist(_userAddress);
    }

    function getUserAmount(address _userAddress) external view returns (uint256) {
        return users[_userAddress].amount;
    }

    function isUserWhitelisted(address _userAddress) external view returns (bool) {
        return users[_userAddress].whitelisted;
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeERC20 {
    function safeTransfer(ERC20Basic token, address to, uint256 value) internal {
        assert(token.transfer(to, value));
    }

    function safeTransferFrom(
        ERC20Basic token,
        address from,
        address to,
        uint256 value
    )
        internal
    {
        assert(token.transferFrom(from, to, value));
    }

    function safeApprove(ERC20Basic token, address spender, uint256 value) internal {
        assert(token.approve(spender, value));
    }
}

contract PreIco {
    using SafeMath for uint256;
    using SafeERC20 for ERC20Basic;
    address public owner;
    bool public paused = false;
    Whitelist public whitelist;
    uint256 public maxInvestments = 1000 ether;
    uint256 public minInvestments = 1 ether;
    ERC20Basic public token;
    address public getBackendWallet;
    uint256 public preIcoStartTime;
    uint256 public preIcoFinishTime;
    uint256 public guardInterval;
    bool public icoInstalled = false;
    address public getWithdrawalWallet;
    uint256 public preIcoTotalCollected;
    uint256 public preIcoSoldTokens;
    uint256 public hardCapPreIco;
    mapping (address => uint256) public preIcoInvestors;
    address[] public preIcoInvestorsAddresses;
    uint256 constant public HARDCAP_TOKENS_PRE_ICO = 1000000000000000000000000000;
    uint256 constant public PREICO_BONUS = 20;
    uint256 public preIcoStartTimeIco = 1521340800;
    uint256 public preIcoFinishTimeIco = 1521945600;
    uint256 public preIcoTotalCollectedIco;
    uint256 public preIcoSoldTokensIco;
    uint256 public hardCapPreIcoIco;
    uint256 public exchangeRatePreIco = 1000;
    uint256 public preIcoFinishTimeIcoGuardInterval = 1521945600;
    uint256 public preIcoFinishTimeIcoGuardIntervalFinished = 1521945600;
    bool public isPreIcoFinish = false;
    bool public isPreIcoStage = false;
    bool public isPreIcoFinishIco = false;
    bool public isPreIcoStageIco = false;
    bool public isPreIcoFinishIcoGuardInterval = false;
    bool public isPreIcoFinishIcoGuardIntervalFinished = false;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }

    function RESERVED_TOKENS_ANGLE() public pure returns (uint256) {
        return 1000000000000000000000000000;
    }
    function () payable public {
        forwardFunds(msg.value);
    }
    function icoInvestorsAddresses(uint256 _index) external view returns (address) {
        return preIcoInvestorsAddresses[_index];
    }
    function exchangeRateIco() public view returns (uint256) {
        return exchangeRatePreIco;
    }
    function setBackendWallet(address _getBackendWallet) public onlyOwner {
        require(_getBackendWallet != address(0));
        getBackendWallet = _getBackendWallet;
    }
    function getIcoTokenHoldersAddressesCount() external view returns (uint256) {
        return icoTokenHoldersAddresses.length;
    }
    function isIcoStage () public view returns (bool) {
        return icoInstalled && now > preIcoFinishTime && now < preIcoFinishTimeIco;
    }
    function thirdPartyInvestments(address _investorAddress, uint256 _tokensAmount) public whenNotPaused {
        require(whitelist.isUserWhitelisted(_investorAddress));
        require(_investorAddress != address(0));
        require(_tokensAmount > 0);
        require(isPreIcoStage || isPreIcoStageIco);
        require(preIcoTotalCollected < maxInvestments && preIcoTotalCollectedIco < maxInvestments);
        require(preIcoSoldTokens < HARDCAP_TOKENS_PRE_ICO && preIcoSoldTokensIco < HARDCAP_TOKENS_PRE_ICO);
        require(_tokensAmount >= minInvestments);
        uint256 bonus = 0;
        if (isPreIcoStage) {
            bonus = _tokensAmount.mul(PREICO_BONUS).div(100);
            require(preIcoTotalCollected.add(_tokensAmount).add(bonus) <= maxInvestments);
        } else if (isPreIcoStageIco) {
            require(_tokensAmount >= minInvestments);
            require(preIcoTotalCollectedIco.add(_tokensAmount).add(bonus) <= maxInvestments);
        }
        if (isPreIcoStage) {
            preIcoTotalCollected = preIcoTotalCollected.add(_tokensAmount).add(bonus);
            preIcoSoldTokens = preIcoSoldTokens.add(_tokensAmount).add(bonus);
        } else if (isPreIcoStageIco) {
            preIcoTotalCollectedIco = preIcoTotalCollectedIco.add(_tokensAmount).add(bonus);
            preIcoSoldTokensIco = preIcoSoldTokensIco.add(_tokensAmount).add(bonus);
        }
        token.safeTransfer(_investorAddress, _tokensAmount);
    }
    function preIcoTokenHoldersAddresses(uint256 _index) external view returns (address) {
        return preIcoTokenHoldersAddresses[_index];
    }
    function HARDCAP_TOKENS_ICO() public pure returns (uint256) {
        return 1000000000000000000000000000;
    }
    function preIcoTokenHolders(address _investorAddress) external view returns (uint256) {
        return preIcoInvestors[_investorAddress];
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpause();
    }
    function minCap() public view returns (uint256) {
        return minCap;
    }
    function RESERVED_TOKENS_BACE_TEAM() public pure returns (uint256) {
        return 1000000000000000000000000000;
    }
    function icoSoldTokens() public view returns (uint256) {
        return icoSoldTokens;
    }
    function getPreIcoTokenHoldersAddressesCount() public view returns (uint256) {
        return preIcoTokenHoldersAddresses.length;
    }
    function setPreIcoHardCap(uint256 _hardCapPreIco) public onlyOwner {
        require(icoInstalled);
        require(now < preIcoStartTime);
        require(hardCapPreIco <= hardCapPreIcoIco);

        hardCapPreIco = _hardCapPreIco;
    }
    function refund () public {
        require((isIcoFail()) && (!(isIcoFinish())));
        uint256 collectedTokens = preIcoSoldTokens.add(preIcoSoldTokensIco);
        uint256 collectedEth = preIcoTotalCollected.add(preIcoTotalCollectedIco);
        uint256 refundTokens = collectedTokens.sub(hardCapPreIco).sub(hardCapPreIcoIco);
        uint256 refundEth = collectedEth.sub(hardCapPreIco).sub(hardCapPreIcoIco);
        require(refundTokens > 0 && refundEth > 0);
        preIcoInvestors[msg.sender] = 0;
        preIcoInvestorsAddresses.length = 0;
        preIcoSoldTokens = 0;
        preIcoSoldTokensIco = 0;
        preIcoTotalCollected = 0;
        preIcoTotalCollectedIco = 0;
        msg.sender.transfer(refundEth);
        token.safeTransfer(getBackendWallet, refundTokens);
    }
    function guardIntervalFinished() public view returns(bool) {
        return now > preIcoFinishTime.add(guardInterval);
    }
    function hardCapIco() public view returns(uint256) {
        return hardCapPreIco;
    }
    function setWithdrawalWallet(address _getWithdrawalWallet) public onlyOwner {
        require(_getWithdrawalWallet != address(0));
        getWithdrawalWallet = _getWithdrawalWallet;
    }
    function tokensRemainingIco () public view returns (uint256) {
        if(isPreIcoFinish) {
            return 0;
        } else if (isPreIcoStage) {
            return HARDCAP_TOKENS_PRE_ICO.sub(preIcoSoldTokens).sub(preIcoSoldTokensIco);
        } else {
            return HARDCAP_TOKENS_PRE_ICO.sub(preIcoSoldTokens);
        }
    }
    function icoTokenHoldersAddresses(uint256 _index) external view returns (address) {
        return icoTokenHoldersAddresses[_index];
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function getPreIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function BACE_ETH() public pure returns (string) { return "BACE_ETH"; }
    function getIcoInvestorsAddressesCount() external view returns (uint256) {
        return preIcoInvestorsAddresses.length;
    }
    function burnUnsoldTokens () public onlyOwner {
        require(isIcoFail());
        token.burn(HARDCAP_TOKENS_PRE_ICO.sub(preIcoSoldTokens));
        isPreIcoFinish = true;
    }
    function sellTokens () payable public {
        invest(msg.sender, msg.value);
    }
    function invest(address _investor, uint256 _weiAmount) internal {
        require(_weiAmount >= minInvestments && _weiAmount <= maxInvestments);
        require(now >= preIcoStartTime && now <= preIcoFinishTime);
        require(_investor != address(0));
        require(_weiAmount.add(preIcoInvestors[msg.sender]) <= whitelist.getUserAmount(_investor));

        uint256 bonus = (_weiAmount.mul(PREICO_BONUS)) / 100;
        uint256 tokens = _weiAmount.mul(exchangeRatePreIco).div(1 ether);
        uint256 tokensWithBonus = tokens.add(bonus);

        preIcoInvestors[msg.sender] = preIcoInvestors[msg.sender].add(tokensWithBonus);
        preIcoTotalCollected = preIcoTotalCollected.add(_weiAmount);
        preIcoSoldTokens = preIcoSoldTokens.add(tokensWithBonus);

        token.mint(_investor, tokensWithBonus);
        token.mint(getBackendWallet, tokensWithBonus.div(10));

        preIcoInvestorsAddresses.push(_investor);
        preIcoTokenHolders[_investor] = preIcoTokenHolders[_investor].add(1);
        preIcoTokenHoldersAddresses.push(_investor);
    }
    function icoInvestors (address _investor) public view returns (uint256) {
        return preIcoInvestors[_investor];
    }
    function icoTotalCollected() external view returns (uint256) {
        return preIcoTotalCollectedIco;
    }
    function icoStartTime() external view returns (uint256) {
        return preIcoStartTimeIco;
    }
    function setIcoHardCap(uint256 _hardCapIco) public onlyOwner {
        require(icoInstalled);
        require(now < preIcoStartTime);
        require(_hardCapIco > hardCapPreIcoIco);

        hardCapPreIcoIco = _hardCapIco;
    }
    function setMinCap(uint256 _minCap) public onlyOwner {
        require(icoInstalled);
        require(now < preIcoStartTime);

        minCap = _minCap;
    }
    function tokensRemainingPreIco () public view returns (uint256) {
        if (isPreIcoFinish()) {
            return 0;
        } else {
            return HARDCAP_TOKENS_PRE_ICO.sub(preIcoSoldTokens);
        }
    }
    function MINCAP_TOKENS() public pure returns (uint256) {
        return 1000000000000000000000000000;
    }
    function setStartTimeIco (uint256 _preIcoStartTime, uint256 _preIcoFinishTime) public onlyOwner {
        require(now < _preIcoStartTime && _preIcoFinishTime > _preIcoStartTime && _preIcoStartTime > preIcoStartTime);
        preIcoStartTime = _preIcoStartTime;
        preIcoFinishTime = _preIcoFinishTime;
        icoInstalled = true;
    }
    function forwardFunds(uint256 _forwardedValue) public onlyOwner {
        require((isPreIcoStage || isPreIcoFinish) && !isIcoFinish());

        getWithdrawalWallet.transfer(_forwardedValue);
    }
    function icoTokenHolders(address _investorAddress) external view returns (uint256) {
        return preIcoTokenHolders[_investorAddress];
    }
    function isIcoFinish() public view returns(bool) {
        return icoInstalled && now > icoFinishTime;
    }
    function icoFinishTime() public view returns(uint256) {
        return icoFinishTime;
    }
    function isIcoSuccess() public view returns(bool) {
        return isIcoFinish() && (preIcoSoldTokens.add(preIcoSoldTokensIco) >= hardCapPreIco);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function isIcoFailed () public view returns (bool) {
        if (isIcoFinish()) {
            return preIcoSoldTokens.add(preIcoSoldTokensIco) < HARDCAP_TOKENS_PRE_ICO;
        } else {
            return super.isIcoFailed();
        }
    }
}

