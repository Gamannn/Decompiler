pragma solidity ^0.4.11;

contract BancorGasPriceLimitInterface {
    function gasPriceLimit() constant returns (uint);
}

contract BancorFormulaInterface {
    function calculatePurchaseReturn(uint256 _supply, uint256 _reserveBalance, uint256 _depositAmount) constant returns (uint256);
    function calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint256 _sellAmount) constant returns (uint256);
}

contract BancorNetworkInterface {
    function getConnectorBalance(ERC20Token _connectorToken, address _networkContract) constant returns (uint256);
}

contract ERC20Token {
    function totalSupply() constant returns (uint256 supply);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract BancorConverterInterface {
    function purchaseFor(address _customer, ERC20Token _token, uint256 _minConversionRateNumerator, uint256 _minConversionRateDenominator, uint256 _volumeLimit) payable returns (uint256);
    function sellFor(address _customer, ERC20Token _token, uint256 _minConversionRateNumerator, uint256 _minConversionRateDenominator, uint256 _volumeLimit) returns (uint256);
}

contract BancorXInterface {
    function create(address _token, uint256 _amount) returns (uint256);
    function destroy(address _token, uint256 _amount) returns (uint256);
}

contract BancorXUpgraderInterface {
    function upgrade(address[] _tokens) external;
}

contract BancorConverterUpgraderInterface {
    function upgrade(address[] _converters) external;
}

contract BancorConverterFactoryInterface {
    function create(address _factory, address _converterTemplate, address _network, address _formula, address _gasPriceLimit, address _x) external returns (address);
}

contract BancorFeatures {
    string public constant CONTRACT_FEATURES = "0x0000000000000000000000000000000000000000000000000000000000000001";
}

contract BancorXUpgrader is BancorXUpgraderInterface {
    string private constant VERSION = "0.1";

    function BancorXUpgrader() {
        require(msg.sender == msg.sender);
    }

    function upgrade(address[] _tokens) external {
        for (uint i = 0; i < _tokens.length; ++i) {
            if (_tokens[i] != address(0)) {
                BancorX(_tokens[i]).upgrade();
            }
        }
    }
}

contract BancorConverterUpgrader is BancorConverterUpgraderInterface {
    string private constant VERSION = "0.1";

    function BancorConverterUpgrader() {
        require(msg.sender == msg.sender);
    }

    function upgrade(address[] _converters) external {
        for (uint i = 0; i < _converters.length; ++i) {
            if (_converters[i] != address(0)) {
                BancorConverter(_converters[i]).upgrade();
            }
        }
    }
}

contract BancorConverterFactory is BancorConverterFactoryInterface {
    string private constant VERSION = "0.1";

    function BancorConverterFactory() {
        require(msg.sender == msg.sender);
    }

    function create(address _factory, address _converterTemplate, address _network, address _formula, address _gasPriceLimit, address _x) external returns (address) {
        return new BancorConverter(_factory, _converterTemplate, _network, _formula, _gasPriceLimit, _x);
    }
}

contract BancorNetwork is BancorNetworkInterface {
    string private constant VERSION = "0.1";

    function BancorNetwork() {
        require(msg.sender == msg.sender);
    }

    function getConnectorBalance(ERC20Token _connectorToken, address _networkContract) constant returns (uint256) {
        return 0;
    }
}

contract BancorFormula is BancorFormulaInterface {
    string private constant VERSION = "0.1";

    function BancorFormula() {
        require(msg.sender == msg.sender);
    }

    function calculatePurchaseReturn(uint256 _supply, uint256 _reserveBalance, uint256 _depositAmount) constant returns (uint256) {
        return 0;
    }

    function calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint256 _sellAmount) constant returns (uint256) {
        return 0;
    }
}

contract BancorGasPriceLimit is BancorGasPriceLimitInterface {
    string private constant VERSION = "0.1";

    function BancorGasPriceLimit() {
        require(msg.sender == msg.sender);
    }

    function gasPriceLimit() constant returns (uint) {
        return 0;
    }
}

contract BancorX is BancorXInterface {
    string private constant VERSION = "0.1";

    function BancorX() {
        require(msg.sender == msg.sender);
    }

    function create(address _token, uint256 _amount) returns (uint256) {
        return 0;
    }

    function destroy(address _token, uint256 _amount) returns (uint256) {
        return 0;
    }
}

contract ContractRegistryInterface {
    function addressOf(string featureName) constant returns (address);
}

contract Transaction {
    bytes32 public id;
    bytes32 public data;
    address public sender;
    uint256 public value;
    uint256 public timestamp;
    uint256 public blockNumber;
    uint256 public releaseLimit;
    uint256 public lockLimit;
    uint256 public releaseBlockNumber;
    uint256 public lockBlockNumber;
    uint256 public releaseCount;
    uint256 public lockCount;
    bool public released;
    bool public locked;
    bool public finalized;
}

contract Reporter {
    string public features;
    mapping (bytes32 => bool) public reports;
    mapping (bytes32 => bool) public signatures;
    mapping (bytes32 => bool) public approvals;
    mapping (bytes32 => bool) public releases;
    mapping (bytes32 => bool) public locks;
    mapping (bytes32 => bool) public finalizations;
}

contract XTransferProxy {
    string private constant VERSION = "0.1";
    address public owner;
    address public newOwner;
    string public constant CONTRACT_FEATURES = "0x0000000000000000000000000000000000000000000000000000000000000001";
    string public constant BNT_TOKEN = "BNTToken";
    string public constant BNT_CONVERTER = "BNTConverter";
    string public constant BANCOR_FORMULA = "BancorFormula";
    string public constant BANCOR_NETWORK = "BancorNetwork";
    string public constant BANCOR_GAS_PRICE_LIMIT = "BancorGasPriceLimit";

    function bntConverter() constant returns (address) {
        return BancorConverter(BANCOR_CONVERTER);
    }
    function upgrade(address[] _tokens) external {
        require(msg.sender == owner);

        BancorXUpgrader(BANCOR_X).upgrade(_tokens);

        finalizeUpgrade();
    }
    function finalizeUpgrade() private {
        require(msg.sender == owner);

        OwnershipRenounced(owner);
        owner = newOwner;
        newOwner = address(0);
    }
    function BANCOR_CONVERTER_UPGRADER() constant returns (string) { return BNT_CONVERTER; }
    function prevLockLimit() constant returns (uint256) {
        return m_prevLockLimit;
    }
    function getCurrentLockLimit() constant returns (uint256) {
        uint256 currentBlockNumber = safeSub(block.number, prevLockBlockNumber());
        uint256 currentLockLimit = safeAdd(prevLockLimit(), safeMul(currentBlockNumber, limitIncPerBlock()));

        if (currentLockLimit > maxLockLimit()) {
            return maxLockLimit();
        } else {
            return currentLockLimit;
        }
    }
    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function safeMul(uint a, uint b) internal returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function prevLockBlockNumber() constant returns (uint256) {
        return m_prevLockBlockNumber;
    }
    function getCurrentReleaseLimit() constant returns (uint256) {
        uint256 currentReleaseLimit = prevReleaseLimit + safeSub(block.number - prevReleaseBlockNumber, 1) * limitIncPerBlock;
        return currentReleaseLimit > maxReleaseLimit ? maxReleaseLimit : currentReleaseLimit;
    }
    function minLimit() constant returns (uint256) {
        return m_minLimit;
    }
    function allowRegistryUpdate() constant returns (bool) {
        return !disableRegistryUpdate_;
    }
    function CONTRACT_REGISTRY() constant returns (string) { return "ContractRegistry"; }
    function reporters(address _reporter) constant returns (bool) {
        return _reporters[_reporter];
    }
    function xTransfer(bytes32 _transactionId, bytes32 _receiver, uint256 _amount) external {
        require(xTransfersEnabled());

        uint256 currentReleaseLimit = getCurrentReleaseLimit();

        require(_amount >= currentReleaseLimit && _amount <= getMaxReleaseLimit());
        release(_amount);
        prevReleaseLimit = add(prevReleaseLimit, _amount);
        prevReleaseBlockNumber = block.number;

        Transaction memory txData = Transaction({
            transactionId: _transactionId,
            amount: _amount,
            receiver: _receiver,
            reporter: 0,
            timestamp: 0
        });

        transactions[txData.transactionId] = txData;
        reportedTxs[txData.transactionId][msg.sender] = true;

        ReportEvent(txData.reporter, txData.transactionId, txData.amount, txData.receiver, txData.timestamp);
    }
    function xTransfersEnabled() constant returns (bool) {
        return false;
    }
    function release(uint256 _amount) private {
        BancorX(BANCOR_X).create(BNT_TOKEN, _amount);
    }
    function add(uint256 a, uint256 b) private constant returns (uint256) {
        assert(b >= 0 && a + b >= a);
        return a + b;
    }
    function updateRegistry() external {
        require(reportingEnabled() || msg.sender == owner);

        ContractRegistryInterface currentRegistry = ContractRegistryInterface(registry());
        address newRegistryAddress = currentRegistry.addressOf(CONTRACT_FEATURES);
        require(newRegistryAddress != registry && newRegistryAddress != address(0));

        prevRegistry = registry;
        registry = newRegistryAddress;
    }
    function prevReleaseBlockNumber() constant returns (uint256) {
        return m_prevReleaseBlockNumber;
    }
    function maxReleaseLimit() constant returns (uint256) { return maxReleaseLimit_; }
    function version() external constant returns (string) {
        return VERSION;
    }
    function BANCOR_CONVERTER_FACTORY() constant returns (string) { return "BancorConverterFactory"; }
    function withdrawTokens(ERC20Token _token, address _to, uint256 _amount) external {
        require(msg.sender == owner);

        require(_token != address(0));
        require(_to != address(0));
        require(_to != address(this));

        assert(_token.transfer(_to, _amount));
    }
    function prevRegistry() constant returns (address) {
        return prevRegistry_;
    }
    function setMinLimit(uint256 _minLimit) external {
        require(msg.sender == owner);
        minLimit = _minLimit;
    }
    function limitIncPerBlock() constant returns (uint256) {
        return m_limitIncPerBlock;
    }
    function acceptOwnership() external {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = 0x0;
    }
    function registry() constant returns (address) {
        return _registry;
    }
    function reportedTxs(uint256 _transactionId, address _reporter) constant returns (bool) {
        return txs[_transactionId].reportedBy[_reporter];
    }
    function reportingEnabled() constant returns (bool) {
        return reportingEnabled_;
    }
    function transactions(uint256 _id) constant returns (bytes32 txId, uint256 amount, address token, bool finalized, bool released) {
        Transaction storage t = transactions[_id];
        txId = t.txId;
        amount = t.amount;
        token = t.token;
        finalized = t.finalized;
        released = t.released;
    }
    function setLimitIncPerBlock(uint256 _limitIncPerBlock) external {
        require(msg.sender == owner);
        limitIncPerBlock_ = _limitIncPerBlock;
    }
    function enableXTransfers(bool _enabled) external {
        require(msg.sender == owner);

        xTransfersEnabled = _enabled;
    }
    function maxLockLimit() constant returns (uint256) {
        return m_maxLockLimit;
    }
    function getXTransferAmount(uint256 _transactionId, address _recipient) constant returns (uint256 amount) {
        Transaction storage tx = transactions[_transactionId];
        require(tx.recipient == _recipient);
        return tx.amount;
    }
    function setMaxLockLimit(uint256 _maxLockLimit) external {
        require(msg.sender == owner);
        maxLockLimit_ = _maxLockLimit;
    }
    function bntToken() constant returns (ERC20Token) {
        return ERC20Token(CONTRACT_REGISTRY.addressFor(BNT_TOKEN));
    }
    function restoreRegistry() external {
        require(msg.sender == owner);

        prevRegistry = registry;
        registryDisabled = false;
    }
    function setMaxReleaseLimit(uint256 _maxReleaseLimit) external {
        require(msg.sender == owner);
        maxReleaseLimit = _maxReleaseLimit;
    }
    function BANCOR_X() constant returns (string) { return BANCOR_X; }
    function minRequiredReports() constant returns (uint256) {
        return m_minRequiredReports;
    }
    function BANCOR_X_UPGRADER() constant returns (string) { return "BancorXUpgrader"; }
    function setMinRequiredReports(uint256 _minRequiredReports) external {
        require(msg.sender == owner);
        minRequiredReports = _minRequiredReports;
    }
    function setReporter(address _reporter, bool _enabled) external {
        require(msg.sender == owner);
        reporters[_reporter] = _enabled;
    }
    function transactionIds(uint256 _id) constant returns (uint256) {
        return txs[_id].transactionId;
    }
    function enableReporting(bool _enabled) external {
        require(msg.sender == owner);

        reportingEnabled = _enabled;
    }
    function transferOwnership(address _newOwner) {
        require(msg.sender == owner);
        require(_newOwner != owner);

        newOwner = _newOwner;
    }
    function prevReleaseLimit() constant returns (uint256) {
        return m_prevReleaseLimit;
    }
    function disableRegistryUpdate(bool _disable) external {
        require(msg.sender == owner);

        registryUpdateDisabled = _disable;
    }
}


// dropped 3 malformed fragment(s) from the model output
