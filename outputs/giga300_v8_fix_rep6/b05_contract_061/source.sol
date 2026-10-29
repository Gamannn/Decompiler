pragma solidity ^0.4.11;

contract owned {
    address public owner;
    function owned() {
        owner = msg.sender;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
}

contract Token is owned {

    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }

    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }

}

contract CrowdSale is owned {
    uint256 public startBlock;
    uint256 public startTime;
    uint256 public endBlock;
    uint256 public endTime;
    uint256 public rate;
    uint256 public weiRaised;
    uint256 public tokenRaised;
    uint256 public cap;
    uint256 public minContrib;
    bool public saleClosed;
    bool public crowdsaleClosed;
    bool public saleSuccessful;
    bool public crowdsaleSuccessful;
    bool public saleRefunded;
    bool public crowdsaleRefunded;
    bool public saleFailed;
    bool public crowdsaleFailed;
    bool public salePaused;
    bool public crowdsalePaused;
    bool public saleResumed;
    bool public crowdsaleResumed;
    bool public saleCompleted;
    bool public crowdsaleCompleted;
    bool public saleStarted;
    bool public crowdsaleStarted;
    bool public saleEnded;
    bool public crowdsaleEnded;
    bool public saleInitialized;
    bool public crowdsaleInitialized;
    bool public saleFinalized;
    bool public crowdsaleFinalized;
    bool public saleRefundEnabled;
    bool public crowdsaleRefundEnabled;
    bool public saleRefundDisabled;
    bool public crowdsaleRefundDisabled;
    bool public saleRefundClaimed;
    bool public crowdsaleRefundClaimed;
    bool public saleRefundNotClaimed;
    bool public crowdsaleRefundNotClaimed;
    bool public saleRefundClaimable;
    bool public crowdsaleRefundClaimable;
    bool public saleRefundUnclaimable;
    bool public crowdsaleRefundUnclaimable;
    bool public saleRefundClaiming;
    bool public crowdsaleRefundClaiming;
    bool public saleRefundClaimedSuccessfully;
    bool public crowdsaleRefundClaimedSuccessfully;
    bool public saleRefundClaimedUnsuccessfully;
    bool public crowdsaleRefundClaimedUnsuccessfully;
    bool public saleRefundClaimingFailed;
    bool public crowdsaleRefundClaimingFailed;
    bool public saleRefundClaimingSucceeded;
    bool public crowdsaleRefundClaimingSucceeded;
    bool public saleRefundClaimingPending;
    bool public crowdsaleRefundClaimingPending;
    bool public saleRefundClaimingCompleted;
    bool public crowdsaleRefundClaimingCompleted;
    bool public saleRefundClaimingInitiated;
    bool public crowdsaleRefundClaimingInitiated;
    bool public saleRefundClaimingCancelled;
    bool public crowdsaleRefundClaimingCancelled;
    bool public saleRefundClaimingAborted;
    bool public crowdsaleRefundClaimingAborted;
    bool public saleRefundClaimingReverted;
    bool public crowdsaleRefundClaimingReverted;
    bool public saleRefundClaimingRestored;
    bool public crowdsaleRefundClaimingRestored;
    bool public saleRefundClaimingRecovered;
    bool public crowdsaleRefundClaimingRecovered;
    bool public saleRefundClaimingCompensated;
    bool public crowdsaleRefundClaimingCompensated;
    bool public saleRefundClaimingPenalized;
    bool public crowdsaleRefundClaimingPenalized;
    bool public saleRefundClaimingExempted;
    bool public crowdsaleRefundClaimingExempted;
    bool public saleRefundClaimingWhitelisted;
    bool public crowdsaleRefundClaimingWhitelisted;
    bool public saleRefundClaimingBlacklisted;
    bool public crowdsaleRefundClaimingBlacklisted;
    bool public saleRefundClaimingRestricted;
    bool public crowdsaleRefundClaimingRestricted;
    bool public saleRefundClaimingApproved;
    bool public crowdsaleRefundClaimingApproved;
    bool public saleRefundClaimingRejected;
    bool public crowdsaleRefundClaimingRejected;
    bool public saleRefundClaimingGranted;
    bool public crowdsaleRefundClaimingGranted;
    bool public saleRefundClaimingRevoked;
    bool public crowdsaleRefundClaimingRevoked;
    bool public saleRefundClaimingExpired;
    bool public crowdsaleRefundClaimingExpired;
    bool public saleRefundClaimingValid;
    bool public crowdsaleRefundClaimingValid;
    bool public saleRefundClaimingInvalid;
    bool public crowdsaleRefundClaimingInvalid;
    bool public saleRefundClaimingPendingApproval;
    bool public crowdsaleRefundClaimingPendingApproval;
    bool public saleRefundClaimingPendingDisapproval;
    bool public crowdsaleRefundClaimingPendingDisapproval;
    bool public saleRefundClaimingPendingExecution;
    bool public crowdsaleRefundClaimingPendingExecution;
    bool public saleRefundClaimingPendingCancellation;
    bool public crowdsaleRefundClaimingPendingCancellation;
    bool public saleRefundClaimingPendingRecovery;

    function icoStartBlock() constant returns (uint256 blockNumber) {
        return startTime;
    }
    function changePurchaseCap(uint256 newCap) {
        require((msg.sender == executor) || (msg.sender == owner));
        cap = newCap;
        ChangePurchaseCap(newCap);
    }
    function withdrawTokens(Token token) onlyOwner {
        uint256 amount = token.balanceOf(this);
        require(token.transfer(owner, amount));
        WithdrawTokens(amount);
    }
    function changeCrowdSale(address newCrowdSale) {
        require((msg.sender == executor) || (msg.sender == owner));
        crowdSale = newCrowdSale;
        CrowdSaleChanged(crowdSale);
    }
    function withdrawEther() onlyOwner {
        require(this.balance != 0);
        owner.transfer(this.balance);
        EtherWithdrawn(this.balance);
    }
    function crowdSale() constant returns (address) { return crowdSale; }
    function changeICOStartTime(uint256 newICOStartTime) {
        require((msg.sender == executor) || (msg.sender == owner));
        startTime = newICOStartTime;
        ChangeICOStartTime(startTime);
    }
    function ChangeICOStartTime(uint256 newICOStartTime) external;
    function changeMinimumContribution(uint256 newMinContrib) {
        require((msg.sender == executor) || (msg.sender == owner));
        minContrib = newMinContrib;
        ChangeMinimumContribution(minContrib);
    }
    function ChangeMinimumContribution(uint256 newMinContrib) external;
    function minimumContribution() constant returns (uint256 amount) {
        return minContrib;
    }
    function changeExecutor(address newExecutor) onlyOwner {
        executor = newExecutor;
        ChangeExecutor(executor);
    }
    function ChangeExecutor(address newExecutor) external;
    function icoStartTime() constant returns (uint256 time) {
        return startTime;
    }
    function purchaseCap() constant returns (uint256 amount) {
        return cap;
    }
    function executor() constant returns (address) {
        return executor_;
    }
    function buyICO() external {
        if ((startTime == 0 || block.number < getBlockNumber()) && (endTime == 0 || block.timestamp < getTimestamp())) {
            return;
        }
        if (this.balance < weiRaised) {
            return;
        }
        uint256 amount = safeSub(this.balance, weiRaised);
        weiRaised = safeAdd(weiRaised, amount);
        Token(token).transfer(executor_, amount);
        Transfer(this, executor_, amount);
    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x < y) throw;
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x > -y) throw;
        return x + y;
    }
    function getBlockNumber() constant internal returns (uint256) {
        return block.number;
    }
    function getTimestamp() constant internal returns (uint256) {
        return block.timestamp;
    }
    function changeICOStartBlock(uint256 newICOStartBlock) {
        require(msg.sender == executor_ || msg.sender == owner);
        startTime = newICOStartBlock;
        ChangeICOStartBlock(startTime);
    }
    function ChangeICOStartBlock(uint256 newICOStartBlock) private {
        startTime = newICOStartBlock;
        LogChangeICOStartBlock(newICOStartBlock);
    }
    function LogChangeICOStartBlock(uint256 newICOStartBlock) private;
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

