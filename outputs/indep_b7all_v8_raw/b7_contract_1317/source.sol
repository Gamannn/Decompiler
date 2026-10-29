pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface IOracle {
    function price() external view returns (uint256);
    function timestamp() external view returns (uint256);
}

interface IWETH {
    function deposit() external payable;
    function withdraw(uint256 amount) external;
}

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IWETHExchange {
    function ethToTokenSwapInput(uint256 eth_sold, uint256 min_tokens, address to) external payable returns (uint256 tokens_bought);

    function tokenToEthSwapInput(uint256 tokens_sold, uint256 min_eth, address to) external returns (uint256 eth_bought);
}

interface IWETHExchangeRouter {
    function trade(
        address tokenBuy,
        uint256 amountBuy,
        address tokenSell,
        uint256 amountSell,
        address input,
        bool validate,
        address to
    ) external;

    function tradeBalances(
        address tokenBuy,
        uint256 amountBuy,
        address tokenSell,
        uint256 amountSell,
        address input,
        bool validate,
        address to
    ) external payable;
}

contract Custodian {
    using SafeMath for uint256;
    address public roleManagerAddress;
    address public operator;
    address private newOperator;
    uint256 public lastOperationTime;
    uint256 public operationCoolDown;
    address private newRoleManagerAddress;
    address private newContractCode;
    address private newOracle;
    string public contractCode;
    address private newFeeCollector;
    address private newWETH;
    address private newWETHInterface;
    address private newWETHExchange;
    address private newWETHExchangeRouter;
    mapping (address => uint256[2]) balances;
    mapping (address => uint256) nonces;
    mapping (address => mapping (address => uint256[2])) allowed;
    address[] public users;
    mapping (address => uint256) public existingUsers;
    State state;
    enum State { Normal, PreReset, Resetting, CustodianshipTransfering, Redeeming, Paused }
    uint256 public totalUsers;
    uint256 public totalSupplyA;
    uint256 public totalSupplyB;
    uint256 public redeem;
    uint256 public redeemAll;
    uint256 public startReset;
    uint256 public operationStartTime;
    uint256 public operationEndTime;
    uint256 public operationInterval;
    uint256 public operationCount;
    uint256 public operationMaxCount;
    uint256 public operationMinAmount;
    uint256 public operationMaxAmount;
    uint256 public operationFee;
    uint256 public operationFeePerToken;
    uint256 public operationFeePerTokenLimit;
    uint256 public operationFeePerTokenLimitTime;
    uint256 public operationFeePerTokenLimitCount;
    uint256 public operationFeePerTokenLimitTotal;
    uint256 public operationFeePerTokenLimitTotalLimit;
    uint256 public operationFeePerTokenLimitTotalLimitTime;
    uint256 public operationFeePerTokenLimitTotalLimitCount;
    uint256 public operationFeePerTokenLimitTotalLimitTotal;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimit;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitCount;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotal;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimit;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitCount;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotal;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotalLimit;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotalLimitCount;
    uint256 public operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotalLimitTotal;
    event RoleUpdated(address indexed _old, address indexed _new);
    event OperatorUpdated(address indexed _old, address indexed _new);
    event ContractCodeUpdated(address indexed _old, address indexed _new);
    event OracleUpdated(address indexed _old, address indexed _new);
    event FeeCollectorUpdated(address indexed _old, address indexed _new);
    event WETHUpdated(address indexed _old, address indexed _new);
    event WETHInterfaceUpdated(address indexed _old, address indexed _new);
    event WETHExchangeUpdated(address indexed _old, address indexed _new);
    event WETHExchangeRouterUpdated(address indexed _old, address indexed _new);
    modifier onlyRole(bytes32 _role) {
        require(HasRole.has(roleManagerAddress, msg.sender, _role));
        _;
    }
    modifier onlyOperator() {
        require(msg.sender == operator);
        _;
    }
    modifier onlyNewOperator() {
        require(msg.sender == newOperator);
        _;
    }
    modifier onlyState(State _state) {
        require(state == _state);
        _;
    }
    modifier onlyNormalOrPaused() {
        require(state == State.Normal || state == State.Paused);
        _;
    }
    modifier onlyNormal() {
        require(state == State.Normal);
        _;
    }
    modifier onlyPreReset() {
        require(state == State.PreReset);
        _;
    }
    modifier onlyResetting() {
        require(state == State.Resetting);
        _;
    }
    modifier onlyCustodianshipTransfering() {
        require(state == State.CustodianshipTransfering);
        _;
    }
    modifier onlyRedeeming() {
        require(state == State.Redeeming);
        _;
    }
    modifier onlyPaused() {
        require(state == State.Paused);
        _;
    }

    function () external payable {}
    function updateFeeCollector() public onlyNormalOrPaused returns (bool success) {
        address _feeCollector = HasRole.getRoleAddress(roleManagerAddress, msg.sender);

        require(_feeCollector != newFeeCollector);

        emit FeeCollectorUpdated(newFeeCollector, _feeCollector);

        newFeeCollector = _feeCollector;

        lastOperationTime = now;

        return true;
    }
    function allowance(uint256 _id, address _owner, address _spender) external view returns (uint256 remaining) {
        return allowed[_owner][_spender][_id];
    }
    function updateRoleManager(address _newRoleManagerAddress) external onlyNormalOrPaused returns (bool success) {
        require(now.sub(lastOperationTime) >= operationCoolDown);
        require(HasRole.isZeroAddress(_newRoleManagerAddress) == false);

        newRoleManagerAddress = _newRoleManagerAddress;
        roleManagerAddress = newRoleManagerAddress;

        emit RoleUpdated(address(0), newRoleManagerAddress);

        lastOperationTime = now;
        return true;
    }
    function fetchPrice()
        public
        onlyPreReset
        returns (bool)
    {
        uint256 currentPrice = IOracle(newOracle).price();
        require(currentPrice > operationMinAmount && currentPrice <= operationMaxAmount);

        uint256 currentTime = now;
        uint256 currentTimestamp = IOracle(newOracle).timestamp();

        require(currentTimestamp > operationStartTime && currentTimestamp <= operationEndTime);

        operationFeePerToken = currentPrice.mul(operationMaxCount).div(totalSupplyA.add(totalSupplyB)).mul(1 ether);
        operationFeePerTokenLimit = operationFeePerToken.mul(operationFeePerTokenLimitTime).div(operationInterval);
        operationFeePerTokenLimitTotal = operationFeePerToken.mul(operationFeePerTokenLimitCount);
        operationFeePerTokenLimitTotalLimit = operationFeePerToken.mul(operationFeePerTokenLimitTotalLimitTime).div(operationInterval);
        operationFeePerTokenLimitTotalLimitTotal = operationFeePerToken.mul(operationFeePerTokenLimitTotalLimitCount);

        if (operationFeePerTokenLimit > 0 && operationFeePerToken < operationFeePerTokenLimit) {
            state = State.Normal;
            emit OperationStarted(block.number);
        } else if (operationFeePerToken >= operationFeePerTokenLimit && operationFeePerToken <= operationFeePerTokenLimitTotal) {
            if (operationFeePerTokenLimitTotalLimit > 0 && operationFeePerTokenLimitTotal < operationFeePerTokenLimitTotalLimit) {
                state = State.Normal;
                emit OperationStarted(block.number);
            } else {
                state = State.Paused;
                emit OperationPaused(block.number);
            }
        }

        emit OperationFeePerTokenChanged(operationFeePerToken, operationFeePerTokenLimit);
        emit OperationFeePerTokenLimitChanged(operationFeePerTokenLimit, operationFeePerTokenLimitTotal, operationFeePerTokenLimitTotalLimit);
        return true;
    }
    function startPreReset()
        external
        onlyNormal
        returns (bool)
    {
        if ((block.number - startReset) < operationInterval && operationCount < operationMaxCount) {
            state = State.PreReset;
            operationStartTime = block.timestamp;
            operationEndTime = block.timestamp.add(operationInterval);
            operationCount = 0;
            emit OperationStarted(totalSupplyA, totalSupplyB);

            return true;
        } else if (operationCount > operationMaxCount) {
            state = State.PreReset;
            operationStartTime = block.timestamp;
            operationEndTime = block.timestamp.add(operationInterval);
            operationCount = 0;
            operationMaxCount = 0;
            operationMaxAmount = 0;
            operationFee = 0;
            operationFeePerToken = 0;
            operationFeePerTokenLimit = 0;
            operationFeePerTokenLimitTime = 0;
            operationFeePerTokenLimitCount = 0;
            operationFeePerTokenLimitTotal = 0;
            operationFeePerTokenLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTime = 0;
            operationFeePerTokenLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotal = 0;
            operationFeePerTokenLimitTotalLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotal = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotal = 0;
            emit OperationStarted(totalSupplyA, totalSupplyB);

            return true;
        } else {
            state = State.PreReset;
            operationStartTime = block.timestamp;
            operationEndTime = block.timestamp.add(operationInterval);
            operationCount = 0;
            operationMaxCount = 0;
            operationMaxAmount = 0;
            operationFee = 0;
            operationFeePerToken = 0;
            operationFeePerTokenLimit = 0;
            operationFeePerTokenLimitTime = 0;
            operationFeePerTokenLimitCount = 0;
            operationFeePerTokenLimitTotal = 0;
            operationFeePerTokenLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTime = 0;
            operationFeePerTokenLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotal = 0;
            operationFeePerTokenLimitTotalLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotal = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimit = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitCount = 0;
            operationFeePerTokenLimitTotalLimitTotalLimitTotalLimitTotal = 0;
            emit OperationStarted(totalSupplyA, totalSupplyB);

            return true;
        }
    }
    function balanceOf(uint256 _id, address _owner) external view returns (uint256) {
        return balances[_owner][_id];
    }
    function setValue(uint256 _index, uint256 _value) public onlyOperator onlyPreReset returns (bool) {
        require(now.sub(lastOperationTime) >= operationCoolDown);

        uint256 oldValue = 0;
        if (_index == 0) {
            require(_value != 0);
            require(_value <= 10000);
            oldValue = operationFeePerToken;
            operationFeePerToken = _value;
        } else if (_index == 1) {
            require(_value != 0);
            require(_value <= 10000);
            oldValue = operationFeePerTokenLimit;
            operationFeePerTokenLimit = _value;
        } else if (_index == 2) {
            oldValue = operationFeePerTokenLimitTime;
            operationFeePerTokenLimitTime = _value;
        } else if (_index == 3) {
            oldValue = operationFeePerTokenLimitCount;
            operationFeePerTokenLimitCount = _value;
        } else {
            revert();
        }

        emit ValueSet(_index, oldValue, _value);

        lastOperationTime = now;

        return true;
    }
    function feeBalanceInWei() external view returns (uint256) {
        return address(this).balance.sub(operationFee.mul(startReset));
    }
    function createWithWETH(uint256 _value, address _to) public onlyNormal returns (bool success) {
        require(_value > 0 && _to != address(0));

        uint256 price = fetchPrice();
        uint256 wethBalanceBefore = IWETH(newWETH).balanceOf(address(this));

        IERC20(newWETH).transferFrom(msg.sender, address(this), _value);

        require(IWETH(newWETH).balanceOf(address(this)) >= wethBalanceBefore);

        uint256 ethBalanceBefore = address(this).balance.sub(wethBalanceBefore);

        require(price >= wethBalanceBefore);

        bool result = createInternal(_value, _to, price.sub(wethBalanceBefore), ethBalanceBefore);

        return result;
    }
    function createInternal(uint256 _value, address _to, uint256 _price, uint256 _fee) internal returns (bool success) {
        require(_value > 0 && _to != address(0));

        uint256 nonce = nonces[msg.sender];
        require(nonce < 2**256 - 1);
        nonces[msg.sender]++;

        uint256 tokenA = balances[msg.sender][0].add(_value.mul(_price).div(1 ether));
        uint256 tokenB = balances[msg.sender][1].add(_value.mul(_price).mul(operationFeePerToken).div(1 ether).div(100));

        balances[msg.sender][0] = tokenA;
        balances[msg.sender][1] = tokenB;

        balances[_to][0] = balances[_to][0].add(tokenA);
        balances[_to][1] = balances[_to][1].add(tokenB);

        allowed[_to][msg.sender][0] = allowed[_to][msg.sender][0].add(tokenA);
        allowed[_to][msg.sender][1] = allowed[_to][msg.sender][1].add(tokenB);

        emit Transfer(msg.sender, _to, _value, _price, _fee);

        return true;
    }
    function getAddresses() external view returns (address[6] _addresses) {
        _addresses = [
            operator,
            newOperator,
            newRoleManagerAddress,
            newContractCode,
            newOracle,
            newFeeCollector
        ];
    }
    function collectFee(uint256 _amount) external onlyFeeCollector onlyPreReset returns (bool) {
        _amount = _amount.sub(feeBalanceInWei());
        newFeeCollector.transfer(_amount);

        emit CollectFee(newFeeCollector, _amount, feeBalanceInWei());

        return true;
    }
    function updateOperator()
        external
        onlyNormalOrPaused
        returns (bool)
    {
        address _operator = msg.sender;
        require(now.sub(lastOperationTime) >= operationCoolDown);

        emit OperatorUpdated(operator, _operator);
        operator = _operator;
        lastOperationTime = now;
        return true;
    }
    function create()
        public
        payable
        onlyPreReset
        returns (bool)
    {
        return doCreate(msg.value, msg.sender);
    }
    function doCreate(uint256 _value, address _owner)
        private
        returns (bool)
    {
        require(_value > 0);

        uint256 price = fetchPrice();
        uint256 amountA = _value.mul(price).div(operationMaxAmount);
        uint256 amountB = _value.sub(amountA);

        balances[_owner][0] = balances[_owner][0].add(amountA);
        balances[_owner][1] = balances[_owner][1].add(amountB);

        totalSupplyA = totalSupplyA.add(amountA);
        totalSupplyB = totalSupplyB.add(amountB);

        if (existingUsers[_owner] == 0) {
            users.push(_owner);
            existingUsers[_owner] = users.length;
            totalUsers++;
        }

        emit Transfer(address(this), _owner, _value);
        return true;
    }
    function approve(uint256 _type, address _spender, address _owner, uint256 _value) public returns (bool success) {
        require(_type == 0 || _type == 1);

        address spender = _spender == address(0) ? msg.sender : _spender;

        allowed[_owner][spender][_type] = _value;
        emit Approval(_owner, spender, _type, _value);
        return true;
    }
}


// dropped 3 malformed fragment(s) from the model output
