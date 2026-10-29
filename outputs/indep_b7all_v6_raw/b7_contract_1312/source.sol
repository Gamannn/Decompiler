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

contract PricingStrategy {
    function isPricingSane() constant returns(bool);
    function getPriceInWei(uint256 tokensWanted, address customer) constant returns(uint256);
    function isPurchaseAllowed(uint256 tokensWanted, address customer) constant returns(bool);
    function crowdsale() constant returns(Crowdsale);
}

contract FinalizableAgent {

    bool public finalized = false;

    function doFinalization() onlyIfNotFinalized canBeFinalized {
        finalize();
        finalized = true;
    }

    function isFinalizerSane() constant returns(bool) {
        return true;
    }

    modifier onlyIfNotFinalized {
        require(!finalized);
        _;
    }

    modifier canBeFinalized {
        require(isFinalizerSane());
        _;
    }

    function finalize() internal {
    }
}

contract RefundVault is Ownable {
    using SafeMath for uint256;

    enum State { Active, Refunding, Closed }

    mapping (address => uint256) public deposited;
    address public wallet;
    State public state;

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

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    uint256 public constant MAX_INVESTMENTS_BEFORE_MULTISIG_CHANGE = 10;
    uint256 public MAX_INVESTMENTS = 1000000000000000000000000000;
    uint256 public MIN_INVESTMENT = 1 finney;
    uint256 public MIN_TOKENS_PER_INVESMENT = 1;
}

contract KYCContractInterface {
    function isKycCompletedForUser(address user) constant returns (bool);
}

contract KYCInterface {
    function isKycCompletedFor(address _investor) constant returns(bool);
}

contract Token {
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    enum State { Unknown, Active, Finalizing, Closed, Refunding, Expired }

    function Token(
        uint256 _initialSupply,
        string _name,
        string _symbol,
        uint8 _decimals
    ) {
        totalSupply = _initialSupply;
        balanceOf[msg.sender] = _initialSupply;
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (_value > 0 && msg.sender != _to && balanceOf[msg.sender] >= _value && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        require((_value == 0) || (allowance[msg.sender][_spender] == 0));
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (_value > 0 &&
            _from != _to &&
            balanceOf[_from] >= _value &&
            balanceOf[_to] + _value > balanceOf[_to] &&
            allowance[_from][msg.sender] >= _value) {
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function burn(uint256 _value) returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function burnFrom(address _from, uint256 _value) returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);
        balanceOf[_from] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function tokenRecipient(address _from, uint256 _value, bytes _extraData) {
    }
    function ownerTestValue() constant returns(uint256) {
        return ownerTestValue_;
    }
    function setSignerAddress(address _signerAddress) external {
        require(msg.sender == owner);
        signerAddress = _signerAddress;
        SignerAddressChanged(signerAddress);
    }
    function isPricingSane() constant returns(bool) {
        return PricingStrategy(pricingStrategy).isPricingSane();
    }
    function endsAt() constant returns (uint256) {
        return endTime;
    }
    function minimumFundingGoal() constant returns(uint256) {
        return minTokensToRaise;
    }
    function getState() constant returns(State) {
        if (isFinalized()) {
            return State.Unknown;
        } else if (isClosed()) {
            return State.Closed;
        } else if (isFinalizing()) {
            return State.Finalizing;
        } else if (isRefunding()) {
            return State.Refunding;
        } else if (isExpired()) {
            return State.Expired;
        } else {
            return State.Active;
        }
    }
    function isFinalized() internal constant returns(bool) {
        return finalized;
    }
    function isClosed() internal constant returns(bool) {
        return state == State.Closed;
    }
    function isFinalizing() internal constant returns(bool) {
        return state == State.Finalizing;
    }
    function isRefunding() internal constant returns(bool) {
        return state == State.Refunding;
    }
    function isExpired() internal constant returns(bool) {
        return now > endsAt() && !isMinimumGoalReached();
    }
    function isMinimumGoalReached() internal constant returns (bool) {
        return weiRaised() >= minimumFundingGoal();
    }
    function setFinalizeAgent(FinalizableAgent agent) external {
        require(msg.sender == owner);
        FinalizableAgent(agent).doFinalization();
    }
    function investedAmountOf(address _investor) constant returns(uint256) {
        return invested[_investor];
    }
    function finalizeAgent() constant returns(address) {
        return finalizationAgent;
    }
    function beneficiary() constant returns (address) {
        return wallet;
    }
    function weiRaised() constant returns (uint256) {
        return weiRaised_;
    }
    function isCrowdsale() constant returns(bool) {
        return true;
    }
    function finalize() onlyOwner canBeFinalized external {
        super.doFinalization();
    }
    function setPricingStrategy(PricingStrategy _pricingStrategy) external {
        require(msg.sender == owner);
        PricingStrategy oldPricingStrategy = pricingStrategy;
        pricingStrategy = _pricingStrategy;
        if (!oldPricingStrategy.isPricingSane()) throw;
    }
    function tokensSold() constant returns(uint256) {
        return tokensSold_;
    }
    function refund() {
        require(getState() == State.Refunding);
        uint256 depositedValue = deposited[msg.sender];
        require(depositedValue != 0);
        deposited[msg.sender] = 0;
        vault.refund(msg.sender);
        Refunded(msg.sender, depositedValue);
        msg.sender.transfer(depositedValue);
    }
    function signerAddress() constant returns(address) {
        return signer;
    }
    function weiRefunded() constant returns (uint256) {
        return weiRefunded_;
    }
    function halt() external {
        require(msg.sender == owner);
        halted = true;
    }
    function setEndsAt(uint256 _endsAt) external {
        require(msg.sender == owner);
        require(now < _endsAt);
        require(presaleWeiRaised() <= _endsAt);

        endsAt = _endsAt;
        EndsAtUpdated(_endsAt);
    }
    function getKYCPayload(bytes kycData) constant returns (
        uint8 v,
        bytes32 r,
        bytes32 s,
        address signerAddress,
        address userAddress,
        uint256 timestamp,
        uint256 amount
    ) {
        KYCContractInterface kycContract = KYCContractInterface(signerAddress);
        require(kycContract.isKycCompletedForUser(userAddress));

        return super.getKYCPayload(kycData);
    }
    function pricingStrategy() constant returns(PricingStrategy) {
        return PricingStrategy(pricingStrategyContract);
    }
    function loadedRefund() constant returns(uint256) {
        return weiRaised();
    }
    function loadRefund() payable external {
        require(getState() == State.Purchasing);
        require(msg.value > 0);

        uint256 weiAmount = msg.value;

        vault.deposit.value(weiAmount)(msg.sender);
        weiRaised = weiRaised.add(weiAmount);
    }
    function setOwnerTestValue(uint256 _testValue) external {
        require(msg.sender == owner);
        ownerTestValue = _testValue;
    }
    function calculateTokens(uint256 _weiAmount, uint256 _tokensBeforeBonus) constant returns (uint256) {
        PricingStrategy strategy = PricingStrategy(pricingStrategy);
        var price = strategy.getPriceInWei(_tokensBeforeBonus, msg.sender);
        return _weiAmount.mul(1 ether).div(price);
    }
    function multisigWallet() constant returns(address) {
        return multisigWallet_;
    }
    function tokenAmountOf(address _owner) constant returns (uint256 amount) {
        return tokenBalanceLedger_[_owner];
    }
    function isBreakingCap(uint256 _tokensToSell, uint256 _currentInvestors, uint256 _newInvestors, uint256 _weiRaised) constant returns(bool) {
        return weiRaised().add(_weiRaised) > getMaxInvestment();
    }
    function getMaxInvestment() constant returns(uint256) {
        return MAX_INVESTMENTS;
    }
    function isFinalizerSane() constant returns(bool) {
        return PricingStrategy(finalizeAgent).isFinalizerSane();
    }
    function startsAt() constant returns (uint256) {
        return startsAt_;
    }
    function earlyParticipantWhitelist(address _participant) constant returns (bool) {
        return earlyParticipants[_participant];
    }
    function unhalt() external {
        require(msg.sender == owner);
        require(halted);
        halted = false;
    }
    function isCrowdsaleFull() constant returns(bool) {
        return weiRaised() >= MAX_INVESTMENTS;
    }
    function buyWithKYCData(bytes _data, uint8 v, bytes32 r, bytes32 s) payable returns (uint256) {
        require(getState() == State.InProgress);
        require(halted == false);

        var kycPayload = getKYCPayload(_data);
        var kycContract = KYCInterface(kycPayload.kycContract);
        var amount = msg.value;

        require(amount >= MIN_INVESTMENT);
        require(kycContract.isKycCompletedFor(msg.sender));

        var tokensBought = purchaseTokens(amount, msg.sender, kycPayload.tokensPerEth);

        if (tokensBought == 0) revert();

        return tokensBought;
    }
    function investorCount() constant returns(uint256) {
        return investors.length;
    }
    function getTokensLeft() constant returns(uint256) {
        return MAX_INVESTMENTS.sub(tokenAmountOf(owner));
    }
    function setEarlyParicipantWhitelist(address _participant, bool _flag) external {
        require(msg.sender == owner);
        earlyParticipantWhitelist[_participant] = _flag;
        EarlyParticipantWhitelistChanged(_participant, _flag);
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setMultisig(address _newMultiSig) external {
        require(msg.sender == owner);
        require(multisigWalletInvestments < MAX_INVESTMENTS_BEFORE_MULTISIG_CHANGE);
        multisigWallet = _newMultiSig;
    }
    function presaleWeiRaised() constant returns (uint256) {
        return presaleEthBalance;
    }
    function token() constant returns(Token) {
        return Token(tokenAddress);
    }
}

