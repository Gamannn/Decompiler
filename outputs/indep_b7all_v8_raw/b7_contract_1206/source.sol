pragma solidity ^0.4.11;

contract BancorNetworkLibrary {
    address[] public smartTokens;

    function getSmartTokenCount() private constant returns (uint) {
        return smartTokens.length;
    }

    function getSmartTokenByIndex(uint _index) private constant returns (address) {
        return smartTokens[_index];
    }

    function getSmartTokenIndex(address _smartToken) private constant returns (uint) {
        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return i;
            }
        }

        return 0;
    }

    function getSmartTokenByAddress(address _smartToken) private constant returns (address) {
        if (msg.sender == _smartToken) {
            return msg.sender;
        }

        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return smartTokens[i];
            }
        }

        return 0;
    }
}

contract BancorFormula is BancorConstants {
    function BancorFormula() {
        require(MAX_AMOUNT <= MAX_VALUE && MIN_AMOUNT <= MAX_AMOUNT);
    }

    function calculatePurchaseReturn(uint _supply, uint _reserveBalance, uint _depositAmount, uint _fee) external constant returns (uint) {
        require(_depositAmount <= MAX_DEPOSIT_AMOUNT);
        require(_fee <= MAX_FEE);

        uint fee = mul(_depositAmount, _fee);
        uint depositAmountMinusFee = sub(_depositAmount, fee);

        uint numerator = mul(mul(_reserveBalance, _depositAmountMinusFee), MAX_FEE);
        uint denominator = add(mul(_supply, _depositAmount), mul(_reserveBalance, _fee));

        return div(numerator, denominator);
    }
}

interface BancorXUpgraderInterface {
    function addSmartToken(address _smartToken, bool _allow) external;
    function removeSmartToken(address _smartToken) external;
    function getSmartTokenCount() external constant returns (uint);
    function getSmartTokenByIndex(uint _index) external constant returns (address);
    function getSmartTokenIndex(address _smartToken) external constant returns (uint);
    function getSmartTokenByAddress(address _smartToken) external constant returns (address);
}

contract BancorConverter {
    function BancorConverter();
    function balanceFor(address _currency) external constant returns (uint);
    function convert(address _sourceCurrency, address _targetCurrency, uint _amount, uint _minReturn, address _owner) external returns (uint);
}

contract ERC20 {
    function totalSupply() constant returns (uint256 supply);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract ERC20Basic {
    uint public totalSupply;
    function balanceOf(address who) constant returns (uint);
    function transfer(address to, uint value) returns (bool);
    event Transfer(address indexed from, address indexed to, uint value);
}

contract BancorGasPriceLimit is BancorFormula {

    uint public constant GASPRICE_HARD_CAP = 50 * 10**9;
    uint public constant GASPRICE_SOFT_CAP = 20 * 10**9;

    function BancorGasPriceLimit() {
        require(GASPRICE_HARD_CAP >= GASPRICE_SOFT_CAP);
    }

    function getConversionCost(
        BancorContract _smartToken,
        address _sourceCurrency,
        address _targetCurrency,
        uint _amount,
        bool _forward
    )
        external
        constant
        returns (uint)
    {
        if (_sourceCurrency == _targetCurrency) {
            return 0;
        }

        uint conversionRate = getConversionRate(_smartToken, _sourceCurrency, _targetCurrency);

        if (_forward) {
            return mul(_amount, conversionRate);
        } else {
            return div(_amount, conversionRate);
        }
    }

    function getConversionRate(
        BancorContract _smartToken,
        address _sourceCurrency,
        address _targetCurrency
    )
        external
        constant
        returns (uint)
    {
        if (_sourceCurrency == _targetCurrency) {
            return 1;
        }

        uint sourceBalance = getBalance(_smartToken, _sourceCurrency);
        uint targetBalance = getBalance(_smartToken, _targetCurrency);

        if (sourceBalance == 0 || targetBalance == 0) {
            return 0;
        }

        return div(targetBalance, sourceBalance);
    }

    function getBalance(BancorContract _smartToken, address _currency) private constant returns (uint) {
        if (_currency == address(0)) {
            return this.balance;
        } else {
            return ERC20(_currency).balanceOf(_smartToken);
        }
    }

    function mul(uint a, uint b) private constant returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint a, uint b) private constant returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
}

contract BancorXUpgrader is BancorXUpgraderInterface {
    string public constant VERSION = "0.1";

    function BancorXUpgrader() {
        require(setSmartToken(msg.sender, true));
    }

    function addSmartToken(address _smartToken, bool _allow) external {
        require(isSmartToken(msg.sender));

        require(setSmartToken(_smartToken, _allow));
    }

    function removeSmartToken(address _smartToken) external {
        require(isSmartToken(msg.sender));

        require(setSmartToken(_smartToken, false));
    }

    function isSmartToken(address _smartToken) private constant returns (bool) {
        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return true;
            }
        }

        return false;
    }

    function setSmartToken(address _smartToken, bool _allow) private returns (bool) {
        if (_allow) {
            smartTokens.push(_smartToken);
        } else {
            for (uint i = 0; i < smartTokens.length; ++i) {
                if (smartTokens[i] == _smartToken) {
                    delete smartTokens[i];

                    while (i < smartTokens.length - 1) {
                        smartTokens[i] = smartTokens[i + 1];
                        ++i;
                    }

                    smartTokens.length--;
                    break;
                }
            }
        }

        return true;
    }

    function getSmartTokenCount() external constant returns (uint) {
        return smartTokens.length;
    }

    function getSmartTokenByIndex(uint _index) external constant returns (address) {
        return smartTokens[_index];
    }

    function getSmartTokenIndex(address _smartToken) external constant returns (uint) {
        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return i;
            }
        }

        return 0;
    }

    function getSmartTokenByAddress(address _smartToken) external constant returns (address) {
        if (msg.sender == _smartToken) {
            return msg.sender;
        }

        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return smartTokens[i];
            }
        }

        return 0;
    }
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint;

    mapping(address => uint) balances;

    function transfer(address _to, uint _value) returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) constant returns (uint balance) {
        return balances[_owner];
    }

}

contract StandardToken is BasicToken {

    mapping (address => mapping (address => uint)) allowed;

    function transferFrom(address _from, address _to, uint _value) returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = safeAdd(balances[_to], _value);
        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(_allowance, _value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint _value) returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }

    function increaseApproval (address _spender, uint _addedValue)
    returns (bool success) {
        allowed[msg.sender][_spender] = safeAdd(allowed[msg.sender][_spender], _addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function decreaseApproval (address _spender, uint _subtractedValue)
    returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = safeSub(oldValue, _subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }

    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }

    function assert(bool assertion) internal {
        if (!assertion) {
            throw;
        }
    }
}

contract BancorNetwork is BancorNetworkLibrary {
    string public constant VERSION = "0.1";
    mapping (address => bool) public allowedSmartTokens;
    modifier onlyAllowedSmartTokens() {
        require(msg.sender != address(this));
        require(allowedSmartTokens[msg.sender]);
        _;
    }

    function BancorNetwork() {
        require(setSmartToken(msg.sender, true));
    }
    function addSmartToken(address _smartToken, bool _allow) external {
        require(isSmartToken(msg.sender));

        require(setSmartToken(_smartToken, _allow));
    }
    function removeSmartToken(address _smartToken) external {
        require(isSmartToken(msg.sender));

        require(setSmartToken(_smartToken, false));
    }
    function isSmartToken(address _smartToken) private constant returns (bool) {
        return msg.sender == _smartToken || allowedSmartTokens[_smartToken];
    }
    function setSmartToken(address _smartToken, bool _allow) private returns (bool) {
        if (_allow) {
            if (!isSmartToken(_smartToken)) {
                return false;
            }

            smartTokens.push(_smartToken);
        } else {
            for (uint i = 0; i < smartTokens.length; ++i) {
                if (smartTokens[i] == _smartToken) {
                    delete smartTokens[i];

                    while (i < smartTokens.length - 1) {
                        smartTokens[i] = smartTokens[i + 1];
                        ++i;
                    }

                    smartTokens.length--;
                    break;
                }
            }
        }

        allowedSmartTokens[_smartToken] = _allow;
        return true;
    }
    function getSmartTokenCount() external constant returns (uint) {
        return smartTokens.length;
    }
    function getSmartTokenByIndex(uint _index) external constant returns (address) {
        return smartTokens[_index];
    }
    function getSmartTokenIndex(address _smartToken) external constant returns (uint) {
        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return i;
            }
        }

        return 0;
    }
    function getSmartTokenByAddress(address _smartToken) external constant returns (address) {
        if (msg.sender == _smartToken) {
            return msg.sender;
        }

        for (uint i = 0; i < smartTokens.length; ++i) {
            if (smartTokens[i] == _smartToken) {
                return smartTokens[i];
            }
        }

        return 0;
    }
    function bntConverter() external constant returns (address) {
        return BNT_CONVERTER;
    }
    function upgrade(address[] _upgrades) external {
        require(msg.sender == owner);

        BancorXUpgrader bancorXUpgrader = BancorXUpgrader(upgradeAddresses[0]);

        bancorXUpgrader.addSmartToken(msg.sender, true);

        for (uint i = 0; i < _upgrades.length; ++i) {
            bancorXUpgrader.addSmartToken(_upgrades[i], true);
        }

        finalizeUpgrade();
    }
    function finalizeUpgrade() private {
        require(msg.sender == owner);

        UpgradeCompleted(owner, upgradeAddresses[0]);
        owner = upgradeAddresses[0];
        upgradeAddresses[0] = 0;
    }
    function BANCOR_CONVERTER_UPGRADER() external constant returns (bytes32) { return "BancorConverterUpgrader"; }
    function prevLockLimit() external constant returns (uint) { return prevLockLimit_; }
    function getCurrentLockLimit() external constant returns (uint) {
        uint currentLimit = add(prevLockLimit_, mul(limitIncPerBlock_, safeSub(block.number, prevLockBlockNumber_)));
        return currentLimit > maxLockLimit_ ? maxLockLimit_ : currentLimit;
    }
    function safeSub(uint a, uint b) private constant returns (uint) {
        require(b <= a);
        return a - b;
    }
    function add(uint a, uint b) private constant returns (uint) {
        uint c = a + b;
        require(c >= a);
        return c;
    }
    function BNT_TOKEN() external constant returns (bytes32) { return "BNTToken"; }
    function getCurrentReleaseLimit() external constant returns (uint) {
        uint currentReleaseLimit = releaseLimit;
        if (safeSub(block.number, prevReleaseBlockNumber) >= lockDurationInBlocks) {
            currentReleaseLimit = maxReleaseLimit();
        }

        return currentReleaseLimit;
    }
    function minLimit() external constant returns (uint) { return minLimit_; }
    function allowRegistryUpdate() external constant returns (bool) { return allowRegistryUpdateFlag; }
    function CONTRACT_REGISTRY() external constant returns (string) { return "ContractRegistry"; }
    function reporters(address _reporter) external constant returns (bool) { return reporterWhiteList[_reporter]; }
    function xTransfer(bytes32 _transactionId, bytes32 _receiverTransactionId, uint _value, uint _releaseTime) external {
        require(xTransfersEnabled());

        uint currentReleaseLimit = getCurrentReleaseLimit();
        require(_value >= minLimit() && _value <= currentReleaseLimit);

        updatePrevReleaseLimit(currentReleaseLimit);
        prevReleaseLimit = add(prevReleaseLimit, _value);
        prevReleaseBlockNumber = block.number;

        Transaction memory txData = Transaction({
            transactionId: _transactionId,
            value: _value,
            receiverTransactionId: _receiverTransactionId,
            releaseTime: _releaseTime
        });

        transactions[txData.transactionId] = txData;
        emit XTransfer(txData.transactionId, txData.receiverTransactionId, txData.value, txData.releaseTime);
    }
    function updatePrevReleaseLimit(uint _currentReleaseLimit) private {
        if (_currentReleaseLimit > maxReleaseLimit()) {
            _currentReleaseLimit = maxReleaseLimit();
        }

        prevReleaseLimit = _currentReleaseLimit;
    }
    function xTransfer(bytes32 _transactionId, bytes32 _receiverTransactionId, uint _value) external {
        require(xTransfersEnabled());

        uint currentReleaseLimit = getCurrentReleaseLimit();
        require(_value >= minLimit() && _value <= currentReleaseLimit);

        updateCurrentReleaseLimit(currentReleaseLimit);

        txs[txCounter].id = _receiverTransactionId;
        txs[txCounter].value = _value;
        txs[txCounter].releaseBlockNumber = 0;

        TransactionAdded(msg.sender, _transactionId, _value, 0);

        txCounter++;
    }
    function updateCurrentReleaseLimit(uint _currentReleaseLimit) private {
        uint nextIncrement = getNextIncrement();

        if (_currentReleaseLimit + nextIncrement > maxReleaseLimit()) {
            _currentReleaseLimit = maxReleaseLimit();
        } else {
            _currentReleaseLimit += nextIncrement;
        }

        currentReleaseLimit = _currentReleaseLimit;
        releaseBlockNumber = block.number;
    }
    function getNextIncrement() private constant returns (uint) {
        return sub(block.number, releaseBlockNumber) * limitIncPerBlock;
    }
    function updateRegistry() external {
        require(registryUpdateEnabled() && msg.sender == owner);

        address newRegistry = CONTRACT_REGISTRY().getContract(CONTRACT_REGISTRY_ID_CONTRACT_REGISTRY);
        require(newRegistry != registry && newRegistry != 0);

        registry = newRegistry;
    }
    function acceptOwnership() external {
        require(msg.sender == newOwner);
        OwnershipChanged(owner, newOwner);
        owner = newOwner;
        newOwner = 0x0;
    }
    function registry() external constant returns (IContractRegistry) {
        return IContractRegistry(registryAddress);
    }
    function CONTRACT_FEATURES() external constant returns (bytes32) {
        return "ContractFeatures";
    }
    function reportedTxs(uint _transactionId, address _reporter) external constant returns (bool) {
        return txs[_transactionId].reported[_reporter];
    }
    function owner() external constant returns (address) {
        return _owner;
    }
    function BANCOR_NETWORK() external constant returns (bytes32) {
        return "BancorNetwork";
    }
    function BANCOR_GAS_PRICE_LIMIT() external constant returns (bytes32) {
        return "BancorGasPriceLimit";
    }
    function reportingEnabled() external constant returns (bool) {
        return _reportingEnabled;
    }
    function transactions(uint _id) external constant returns (
        bytes32 txId,
        uint blockNumber,
        address reporter,
        bool reported,
        bool finalized
    ) {
        txId = _transactions[_id].txId;
        blockNumber = _transactions[_id].blockNumber;
        reporter = _transactions[_id].reporter;
        reported = _reportedTxs[_id][_transactions[_id].reporter];
        finalized = _finalizedTxs[_id][_transactions[_id].reporter];
    }
    function setLimitIncPerBlock(uint _limitIncPerBlock) external {
        require(msg.sender == owner);
        limitIncPerBlock = _limitIncPerBlock;
    }
    function enableXTransfers(bool _enable) external {
        require(msg.sender == owner);
        xTransfersEnabled = _enable;
    }
    function maxLockLimit() external constant returns (uint) {
        return maxLockLimit_;
    }
    function getXTransferAmount(uint _transactionId, address _receiver) external constant returns (uint) {
        Transaction storage tx = transactions[_transactionId];
        require(tx.receiver == _receiver);
        return tx.amount;
    }
    function setMaxLockLimit(uint _maxLockLimit) external {
        require(msg.sender == owner);
        maxLockLimit_ = _maxLockLimit;
    }
    function bntToken() external constant returns (ERC20) {
        return BNT_TOKEN;
    }
    function restoreRegistry() external {
        require(msg.sender == owner);

        registry = prevRegistry;
        delete prevRegistry;
    }
    function setMaxReleaseLimit(uint _maxReleaseLimit) external {
        require(msg.sender == owner);
        maxReleaseLimit = _maxReleaseLimit;
    }
    function BANCOR_X() external constant returns (bytes32) {
        return "BancorX";
    }
    function minRequiredReports() external constant returns (uint) {
        return m_minRequiredReports;
    }
    function BANCOR_X_UPGRADER() constant returns (bytes32 name) { name = "BancorXUpgrader"; }
    function newOwner() constant returns (address) { return _newOwner; }
    function setMinRequiredReports(uint _minRequiredReports) external {
        require(msg.sender == owner);
        minRequiredReports = _minRequiredReports;
    }
    function setReporter(address _reporter, bool _add) external {
        require(msg.sender == owner);
        reporters[_reporter] = _add;
    }
    function transactionIds(uint _transactionId) constant returns (bytes32) { return txs[_transactionId].id; }
    function enableReporting(bool _enable) external {
        require(msg.sender == owner);

        reportingEnabled = _enable;
    }
    function transferOwnership(address _newOwner) external {
        require(msg.sender == owner);
        require(_newOwner != owner);

        newOwner = _newOwner;
    }
    function prevReleaseLimit() external constant returns (uint) {
        return prevReleaseLimit_;
    }
    function disableRegistryUpdate(bool _disable) external {
        require(msg.sender == owner);

        updateRegistryDisabled = _disable;
    }
    function xTransfersEnabled() external constant returns (bool) {
        return xTransfersEnabledFlag;
    }
}


// dropped 3 malformed fragment(s) from the model output
