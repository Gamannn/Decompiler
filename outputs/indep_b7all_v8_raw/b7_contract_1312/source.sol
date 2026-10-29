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

contract RefundVault is Ownable {
    using SafeMath for uint256;

    enum State { Active, Refunding, Closed }

    address private wallet;

    State public state;

    mapping (address => uint256) public deposited;

    event Closed();
    event RefundsEnabled();
    event Refunded(address indexed beneficiary, uint256 weiAmount);

    function RefundVault(address _wallet) {
        require(_wallet != 0x0);
        wallet = _wallet;
        state = State.Active;
    }

    function deposit(address investor) onlyOwner payable {
        require(state == State.Active);
        deposited[investor] = deposited[investor].add(msg.value);
    }

    function close() onlyOwner {
        require(state == State.Active);
        state = State.Closed;
        Closed();
        wallet.transfer(this.balance);
    }

    function enableRefunds() onlyOwner {
        require(state == State.Active);
        state = State.Refunding;
        RefundsEnabled();
    }

    function refund(address investor) {
        require(state == State.Refunding);
        uint256 depositedValue = deposited[investor];
        deposited[investor] = 0;
        investor.transfer(depositedValue);
        Refunded(investor, depositedValue);
    }
}

contract BMPreIco {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    uint256 public MAX_INVESTMENTS_BEFORE_MULTISIG_CHANGE = 100;
    uint256 public minimumFundingGoal;
    Token public token;
    PricingStrategy public pricingStrategy;
    FinalizableState public finalizeAgent;
    address public multisigWallet;
    uint256 public startsAt;
    uint256 public endsAt;
    uint256 public tokensSold;
    uint256 public weiRaised;
    uint256 public presaleWeiRaised;
    uint256 public investorCount;
    uint256 public weiRefunded;
    uint256 public loadedRefund;
    bool public finalized;
    mapping (address => uint256) public investedAmountOf;
    mapping (address => uint256) public tokenAmountOf;
    mapping (address => bool) public earlyParticipantWhitelist;
    uint256 public ownerTestValue;
    RefundVault public vault;
    address public beneficiary;
    address public signerAddress;
    bool public isCrowdsale = true;
    bool public isPricingSane = true;
    bool public isFinalizerSane = true;
    bool public isCrowdsaleFull = false;
    bool public isMinimumGoalReached = false;
    event GoalReached(address recipient, uint totalAmountRaised);
    event NewContribution(address indexed holder, uint256 etherAmount, uint256 tokenAmount, uint256 newTotalInvested, uint256 newTotalTokens);
    event OwnerBalanceChanged(address _target, uint256 _oldBalance, uint256 _newBalance);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event CrowdsaleClosed(uint256 _crowdsaleCloseTime);
    event Finalized();
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require(!halted);
        _;
    }
    modifier onlyInEmergency {
        require(halted);
        _;
    }
    modifier onlyAfter(uint time) {
        require(now > time);
        _;
    }
}

contract FinalizableState is Ownable {

    bool public finalized = false;

    event Finalized();

    modifier notFinalized() {
        require(!finalized);
        _;
    }

    modifier onlyIfFinalized() {
        require(finalized);
        _;
    }

    function finalize() onlyOwner notFinalized {
        finalized = true;
        Finalized();
    }
}

contract PricingStrategy {

    function isPricingEnabled() constant returns(bool);

    function getNextPrice(uint256 tokensAlreadySold, uint256 detiredBuyerTokens, address buyer) constant returns(uint256 nextPriceInWei);

    function isAcceptingContributions() constant returns(bool);

    function isBreakingCap(uint256 tokensAlreadySold, uint256 additionalTokens, uint256 detiredBuyerTokens, address beneficiary) constant returns(bool);

    function isOvercap(uint256 tokensAlreadySold, uint256 additionalTokens, uint256 detiredBuyerTokens, address beneficiary) constant returns(bool);

    function isPresale() constant returns(bool);

    function validPurchase(uint256 tokensAlreadySold, uint256 additionalTokens, uint256 detiredBuyerTokens, address beneficiary) constant returns(bool);

    function applyDiscount(uint256 discountRate, uint256 detiredBuyerTokens, address buyer) returns(uint256 discountedPrice);

    function setOwner(BMPreIco _BMPreIco) returns(bool);
}

contract Token {
    string public name = "Bitmain Token";
    string public symbol = "BM";
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;

    function transfer(address _to, uint256 _value) returns (bool) {
        if (_value > 0 && balances[msg.sender] >= _value) {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            balances[_to] = balances[_to].add(_value);
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
        if (_value > 0 &&
            balances[_from] >= _value &&
            allowed[_from][msg.sender] >= _value) {
            balances[_to] = balances[_to].add(_value);
            balances[_from] = balances[_from].sub(_value);
            allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function approve(address _spender, uint256 _value) returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval (address _spender, uint _addedValue)
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
    returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setSignerAddress(address _signerAddress) onlyOwner {
        signerAddress = _signerAddress;
        SignerAddressChanged(signerAddress);
    }
    function getState() public constant returns (State) {
        if(finalized) return State.Finalized;
        else if(address(pricingStrategy) == 0x0) return State.Configuring;
        else if(address(token) == 0x0) return State.TokenAllocation;
        else if(now < startsAt) return State.InQueue;
        else if(now <= endsAt && !isCrowdsaleFull()) return State.CrowdsaleActive;
        else if(isMinimumGoalReached()) return State.Successful;
        else return State.Unsuccessful;
    }
    function setFinalizeAgent(FinalizableState _finalizeAgent) external onlyOwner {
        finalizeAgent = _finalizeAgent;
        if (!finalizeAgent.isFinalizerSane()) revert();
    }
    function investedAmountOf(address _investor) constant returns (uint256) {
        return investedAmountOf[_investor];
    }
    function finalize() external {
        require(getState() == StateType.Successful);
        require(msg.sender == owner);
        require(!finalized);
        require(finalizeAgent.isFinalizationSane());

        finalizeAgent.finalize();

        finalized = true;
    }
    function setPricingStrategy(PricingStrategy _pricingStrategy) external onlyOwner {
        token.setSaleAgent(0x0);
        token.setSaleAgent(_pricingStrategy);
        if (!_pricingStrategy.isSane()) throw;
        pricingStrategy = _pricingStrategy;
    }
    function refund() external {
        require(getState() == State.Refunding);
        uint256 depositedValue = investedAmountOf[msg.sender];
        investedAmountOf[msg.sender] = 0;
        loadedRefund = loadedRefund.sub(depositedValue);
        OwnerBalanceChanged(msg.sender, depositedValue, 0);
        msg.sender.transfer(depositedValue);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function setEndsAt(uint256 _endsAt) onlyOwner onlyAfter(startsAt) {
        require(endsAt <= _endsAt);
        endsAt = _endsAt;
        CrowdsaleClosed(endsAt);
    }
    function loadRefund() payable external {
        var state = getState();

        require(state == State.Refunding);

        require(msg.value > 0);

        loadedRefund = loadedRefund.add(msg.value);
    }
    function setOwnerTestValue(uint256 _testValue) external onlyOwner {
        ownerTestValue = _testValue;
    }
    function calculateTokens(uint256 _invested, uint256 _currentRate) constant returns (uint256) {
        return _invested.mul(10 ** token.decimals()).div(_currentRate);
    }
    function tokenAmountOf(address _owner) constant returns (uint256) {
        return tokenAmountOf[_owner];
    }
    function isBreakingCap(uint256 _tokenAmount, uint256 _currentInvested, uint256 _weiAmount, uint256 _currentBalance) constant returns(bool) {
        if (_currentInvested > MAX_INVESTMENTS_BEFORE_MULTISIG_CHANGE) {
            return true;
        }
        return false;
    }
    function earlyParticipantWhitelist(address _investor) public constant returns (bool) {
        return earlyParticipantWhitelist[_investor];
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function buyWithKYCData(bytes _data, uint8 _v, bytes32 _r, bytes32 _s) payable returns (uint256) {
        var payload = getKYCPayload(_data);
        return doPurchase(payload[0], payload[1], payload[2], payload[3]);
    }
    function getKYCPayload(bytes _data) constant returns (address, uint256, uint256, uint256) {
        require(_data.length == 132);

        address beneficiary;
        uint256 value;
        uint256 nonce;
        uint256 timestamp;

        assembly {
            beneficiary := mload(add(_data, 0x20))
            value := mload(add(_data, 0x40))
            nonce := mload(add(_data, 0x60))
            timestamp := mload(add(_data, 0x80))
        }

        require(ecrecover(sha3("\x19Ethereum Signed Message:\n32", _data), _v, _r, _s) == signerAddress);
        return (beneficiary, value, nonce, timestamp);
    }
    function doPurchase(
        address _beneficiary,
        uint256 _value,
        uint256 _nonce,
        uint256 _timestamp
    ) internal returns (uint256) {
        require(isValidPurchase(_beneficiary, _value));

        uint256 tokenAmount = 0;
        uint256 bonus = 0;
        uint256 nowTime = now;

        if (nowTime < startsAt) {
            bonus = 20;
        } else if (nowTime < startsAt + 1 weeks) {
            bonus = 15;
        } else if (nowTime < startsAt + 2 weeks) {
            bonus = 10;
        } else if (nowTime < startsAt + 3 weeks) {
            bonus = 5;
        }

        if (earlyParticipantWhitelist[_beneficiary]) {
            bonus += 5;
        }

        tokenAmount = calculateTokens(_value, bonus);

        if (tokenAmount == 0) revert();

        if (!validatePurchaseParameters(_beneficiary, _value, tokenAmount, _nonce, _timestamp)) revert();

        if (isBreakingCap(_value, tokenAmount, presaleWeiRaised, weiRaised)) revert();

        if (isBreakingCap(_value, tokenAmount, presaleWeiRaised + weiRaised, weiRaised + _value)) revert();

        if (isOvercap()) {
            bonus = 0;
            tokenAmount = calculateTokens(_value, bonus);
        }

        if (isFinalized()) revert();

        if (isMinimumGoalReached()) revert();

        if (isPurchasingAboveLimit(_value)) revert();

        if (isPurchaseAboveLimit(_value)) revert();

        if (isPurchaseBelowLimit(_value)) revert();

        if (isPurchaseDuringOpenPeriod(_timestamp)) revert();

        if (isPurchaseUnique(_beneficiary, _nonce)) revert();

        invest(_beneficiary, _value, tokenAmount);

        return tokenAmount;
    }
    function isValidPurchase(address _beneficiary, uint256 _value) constant returns (bool) {
        return _beneficiary != 0x0 && _value != 0;
    }
    function validatePurchaseParameters(address _beneficiary, uint256 _value, uint256 _amountOfTokens, uint256 _nonce, uint256 _timestamp) internal returns (bool) {
        return _beneficiary != 0x0
            && _value != 0
            && _amountOfTokens != 0
            && _nonce != 0
            && _timestamp != 0
            && _timestamp <= now
            && _timestamp.add(1 days) > now
            && _timestamp % 1 minutes == 0
            && _nonce % 1 minutes == 0
            && _value % 1 finney == 0
            && _amountOfTokens % 1 finney == 0
            && _beneficiary == ecrecover(sha3("\x19Ethereum Signed Message:\n32", _data), _v, _r, _s);
    }
    function isOvercap() constant returns (bool) {
        return weiRaised >= cap();
    }
    function isFinalized() constant returns (bool) {
        return finalized;
    }
    function isPurchasingAboveLimit(uint256 _value) constant returns (bool) {
        return investedAmountOf[msg.sender].add(_value) > getMaxInvestmentForUser();
    }
    function isPurchaseAboveLimit(uint256 _value) constant returns (bool) {
        return investedAmountOf[msg.sender].add(_value) > getMaxInvestmentPerTx();
    }
    function isPurchaseBelowLimit(uint256 _value) constant returns (bool) {
        return _value < getMinInvestmentPerTx();
    }
    function isPurchaseDuringOpenPeriod(uint256 _timestamp) constant returns (bool) {
        return _timestamp >= startsAt && _timestamp <= endsAt;
    }
    function isPurchaseUnique(address _beneficiary, uint256 _nonce) constant returns (bool) {
        return investedAmountOf[_beneficiary] == 0 || _nonce > investedAmountOf[_beneficiary];
    }
    function invest(address _investor, uint256 _eth, uint256 _tokens) internal {
        if (isPurchasable()) {
            investedAmountOf[_investor] = investedAmountOf[_investor].add(_eth);
            tokenAmountOf[_investor] = tokenAmountOf[_investor].add(_tokens);
            weiRaised = weiRaised.add(_eth);
            tokensSold = tokensSold.add(_tokens);
            if (investorCount < maxInvestors()) {
                investorCount++;
            }
            NewContribution(_investor, _eth, _tokens, investedAmountOf[_investor], tokenAmountOf[_investor]);
        }
    }
    function maximumPresaleCap() constant returns (uint256) {
        return 100000000 * 1 ether;
    }
    function cap() constant returns (uint256) {
        return 1000000000 * 1 ether;
    }
    function getMaxInvestmentForUser() constant returns (uint256) {
        return 100 * 1 ether;
    }
    function getMaxInvestmentPerTx() constant returns (uint256) {
        return 10 * 1 ether;
    }
    function getMinInvestmentPerTx() constant returns (uint256) {
        return 1 * 1 ether;
    }
    function maxInvestors() constant returns (uint256) {
        return 10000;
    }
    function isPurchasable() constant returns (bool) {
        return !finalized
            && !isFinalized()
            && !isCrowdsaleFull()
            && !isOvercap()
            && !isHalted();
    }
    function isHalted() constant returns (bool) {
        return halted;
    }
    function getTokensLeft() constant returns (uint256) {
        return token.totalSupply().sub(tokensSold);
    }
    function setEarlyParicipantWhitelist(address _holder, bool _include) onlyOwner {
        earlyParticipantWhitelist[_holder] = _include;
        EarlyContributorAdded(_holder, _include);
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setMultisig(address _multisigWallet) onlyOwner {
        require(presaleWeiRaised() <= MAX_INVESTMENTS_BEFORE_MULTISIG_CHANGE);
        multisigWallet = _multisigWallet;
    }
}


// dropped 2 malformed fragment(s) from the model output
