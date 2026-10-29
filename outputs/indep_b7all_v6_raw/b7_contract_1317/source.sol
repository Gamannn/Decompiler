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

interface Oracle {
    function getPrice() external view returns (uint256, uint256);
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

contract Custodian {
    using SafeMath for uint256;
    RoleManager private roleManager;
    address public roleManagerAddress;
    address public operator;
    uint256 public lastOperationTime;
    uint256 public operationCoolDown;
    address constant WETH_ADDRESS = 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2;
    address constant ETH_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    string public contractCode;
    Oracle oracle;
    address constant ORACLE_INTERFACE_ID = 0x0000000000000000000000000000000000000000;
    address constant ROLE_MANAGER_INTERFACE_ID = 0x0000000000000000000000000000000000000000;
    address[] public users;
    mapping(address => uint256) public existingUsers;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    bool redeem = false;
    uint256 redeemAmount = 0;
    uint256 redeemTokenId = 0;
    uint256 redeemAll = 0;
    uint256 startReset = 0;
    uint256 totalUsers = 0;
    uint256 totalSupplyA = 0;
    uint256 totalSupplyB = 0;
    uint256 priceA = 0;
    uint256 priceB = 0;
    uint256 feeBalanceInWei = 0;
    uint256 feePerToken = 0;
    uint256 feePerRedemption = 0;
    uint256 feePerCreation = 0;
    uint256 feePerTransfer = 0;
    uint256 feePerApproval = 0;
    uint256 feePerAllowance = 0;
    uint256 feePerRedemptionAll = 0;
    uint256 feePerStartReset = 0;
    uint256 feePerStartPreReset = 0;
    uint256 feePerUpdateOperator = 0;
    uint256 feePerUpdateRoleManager = 0;
    uint256 feePerUpdateOracle = 0;
    uint256 feePerCreate = 0;
    uint256 feePerCreateWithWETH = 0;
    uint256 feePerCollectFee = 0;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    modifier onlyRole(bytes32 _role) {
        require(roleManager.hasRole(msg.sender, _role));
        _;
    }
    modifier onlyOperator() {
        require(msg.sender == operator);
        _;
    }

    function () external payable {}
    function updateFeeCollector()
    public
    returns(bool)
    {
        require(now.sub(lastOperationTime) >= operationCoolDown);

        address newOracle = msg.sender;
        oracle = Oracle(newOracle);
        emit UpdateFeeCollector(msg.sender, newOracle);
        lastOperationTime = now;
        return true;
    }
    function updateRoleManager(address _newRoleManager) public onlyOperator returns(bool success) {
        require(now.sub(lastOperationTime) >= operationCoolDown);

        require(roleManager.updateRoleManager(_newRoleManager));

        roleManagerAddress = _newRoleManager;
        roleManager = RoleManager(roleManagerAddress);

        require(roleManager.roleManagerInterfaceId() != ORACLE_INTERFACE_ID);

        emit UpdateRoleManager(_newRoleManager);

        lastOperationTime = now;

        return true;
    }
    function fetchPrice()
    public
    returns(bool)
    {
        require(redeem != true);

        uint256 currentTimestamp = now;
        (uint256 priceA_, uint256 priceB_) = oracle.getPrice();
        require(priceA_ > priceA_.add(priceB_));
        require(priceA_ < priceA_.add(priceB_));
        require(priceA_ > 0);

        priceA = priceA_;
        priceB = priceB_;

        (priceA, priceB) = calculatePrices(priceA, priceB, priceA_, priceB_);

        if (priceA_ > priceA) {
            priceA = priceA.sub(10000);
        } else {
            priceA = priceA.add(10000);
        }

        if ((priceA_ < priceA && priceA_ > priceB) || (priceA_ > priceB && priceA_ < priceA)) {
            if (feePerRedemption > 0) {
                feePerRedemption = feePerRedemption.mul(2);
            }
        }

        emit PriceUpdated(priceA, priceB);
        emit PricesChanged(priceA_, priceB_);
        return true;
    }
    function calculatePrices(uint256 _oldPriceA, uint256 _oldPriceB, uint256 _newPriceA, uint256 _newPriceB)
    internal
    pure
    returns(uint256, uint256)
    {

        uint256 numerator = (_oldPriceA.mul(_newPriceB)).div(_oldPriceB);
        uint256 denominator = _newPriceA.div(_oldPriceB).mul(10000);
        uint256 newPriceA = numerator.add(denominator);
        uint256 newPriceB = numerator.sub(denominator);

        if (newPriceA > numerator) {
            newPriceA = numerator;
        }

        return (newPriceA, newPriceB);
    }
    function startPreReset()
    public
    returns(bool)
    {
        require(redeem != true);

        if(block.number.sub(startReset) < operationCoolDown && totalSupplyA >= redeemAll){
            redeem = true;
            redeemAmount = 0;
            redeemTokenId = 0;
            redeemAll = 0;
            startReset = block.number;
            totalSupplyA = totalSupplyA.add(totalSupplyB.mul(priceA).div(1 ether));
            totalSupplyB = 0;
            feeBalanceInWei = feeBalanceInWei.add(feePerRedemptionAll);
            feePerRedemptionAll = 0;
            emit Transfer(operator, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
            emit Transfer(users.length, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
        }else if(totalSupplyA > redeemAll){
            redeem = true;
            redeemAmount = 0;
            redeemTokenId = 0;
            redeemAll = 0;
            startReset = block.number;
            totalSupplyA = totalSupplyA.add(totalSupplyB.mul(priceA).div(1 ether));
            totalSupplyB = 0;
            feeBalanceInWei = feeBalanceInWei.add(feePerRedemptionAll);
            feePerRedemptionAll = 0;
            emit Transfer(operator, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
            emit Transfer(users.length, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
        }else{
            redeem = true;
            redeemAmount = 0;
            redeemTokenId = 0;
            redeemAll = 0;
            startReset = block.number;
            totalSupplyA = totalSupplyA.add(totalSupplyB.mul(priceA).div(1 ether));
            totalSupplyB = 0;
            feeBalanceInWei = feeBalanceInWei.add(feePerRedemptionAll);
            feePerRedemptionAll = 0;
            emit Transfer(operator, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
            emit Transfer(users.length, msg.sender, totalSupplyA.mul(priceA).div(1 ether));
        }
        return true;
    }
    function totalSupplyB() external view returns (uint256) {
        return totalSupplyB;
    }
    function updateOracle(Oracle _oracle) public onlyRole(ORACLE_INTERFACE_ID) returns(bool success) {
        require(lastOperationTime.sub(operationCoolDown) < now);
        require(_oracle.isOracle());
        oracle = _oracle;
        oracle.updateContractAddress(address(this));
        (uint256 priceA_, uint256 priceB_) = oracle.fetchPrice();
        require(priceA_ > 0 && priceB_ > 0);
        emit PriceUpdated(priceA_, priceB_);
        lastOperationTime = now;
        return true;
    }
    function redeemAll()
    public
    returns(bool success)
    {
        require(redeem == true);
        address user = msg.sender;
        uint256 tokenCount = balanceOf[user];
        uint256 weiValue = balanceOf[ETH_ADDRESS];

        require(tokenCount > 0 || weiValue > 0);
        uint256 amountToPay = tokenCount.mul(priceA).add(weiValue).div(priceA.add(priceB));

        return _transfer(user, ETH_ADDRESS, amountToPay, tokenCount);
    }
    function _transfer(address _from, address _to, uint256 _value, uint256 _tokenCount)
    internal
    returns(bool success)
    {

        require(_to != address(0));
        require(_tokenCount <= balanceOf[_from]);
        require(_value <= balanceOf[_to]);

        balanceOf[_from] = balanceOf[_from].sub(_tokenCount);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(_from, _to, _value);

        return true;
    }
    function startReset()
    public
    onlyRole(0x0000000000000000000000000000000000000001)
    returns(bool success)
    {
        require(redeem == false);
        require(startReset == 0);
        require(totalSupplyA > 0 && totalSupplyB > 0);
        require(block.timestamp.sub(lastOperationTime) >= operationCoolDown);
        startReset = block.timestamp;
        return true;
    }
    function totalSupplyA() external view returns (uint256) {
        return totalSupplyA;
    }
    function setValue(uint256 _tokenId, uint256 _value) public onlyOperator returns(bool success) {
        require(redeem != true);

        uint256 nowTime = getTime();
        require(nowTime >= lastOperationTime.add(operationCoolDown));

        uint256 oldValue = balanceOf[_tokenId];
        if (_tokenId == 0) {
            require(_value <= 10000);
            priceA = _value;
        } else if (_tokenId == 1) {
            require(_value <= 10000);
            priceB = _value;
        } else if (_tokenId == 2) {
            feePerRedemption = _value;
        } else if (_tokenId == 3) {
            feePerCreation = _value;
        } else if (_tokenId == 4) {
            feePerTransfer = _value;
        } else if (_tokenId == 5) {
            feePerApproval = _value;
        } else if (_tokenId == 6) {
            feePerAllowance = _value;
        } else if (_tokenId == 7) {
            feePerRedemptionAll = _value;
        } else if (_tokenId == 8) {
            feePerStartReset = _value;
        } else if (_tokenId == 9) {
            feePerStartPreReset = _value;
        } else if (_tokenId == 10) {
            feePerUpdateOperator = _value;
        } else if (_tokenId == 11) {
            feePerUpdateRoleManager = _value;
        } else if (_tokenId == 12) {
            feePerUpdateOracle = _value;
        } else if (_tokenId == 13) {
            feePerCreate = _value;
        } else if (_tokenId == 14) {
            feePerCreateWithWETH = _value;
        } else if (_tokenId == 15) {
            feePerCollectFee = _value;
        } else {
            revert();
        }

        emit SetValueEvent(_tokenId, oldValue, _value);
        lastOperationTime = nowTime;
        return true;
    }
    function getTime() internal view returns(uint256) {
        return block.timestamp;
    }
    function feeBalanceInWei() public view returns (uint256) {
        return address(this).balance.sub(feeBalanceInWei);
    }
    function createWithWETH(uint256 _amount, address _wethAddress) public payable returns(bool success){
        require(redeem != true);
        require(_amount > 0 && _wethAddress != address(0));

        IERC20 wethContract = IERC20(_wethAddress);
        uint256 tokenAmount = wethContract.balanceOf(this);
        require(tokenAmount >= _amount);

        wethContract.transfer(operator, _amount);

        require(wethContract.balanceOf(this).sub(tokenAmount) < tokenAmount);

        uint256 ethValue = address(this).balance.sub(tokenAmount);
        uint256 tokensReceived = _createTokens(ethValue, msg.sender, _amount);

        return tokensReceived > 0;
    }
    function _createTokens(uint256 _value, address _to, uint256 _tokenCount) internal returns(uint256){

        require(_tokenCount > 0);

        uint256 newTotalSupplyA = totalSupplyA.add(_tokenCount.mul(priceA));
        uint256 newTotalSupplyB = totalSupplyB.add(_tokenCount.mul(priceB));

        require(newTotalSupplyA >= totalSupplyA && newTotalSupplyB >= totalSupplyB);

        uint256 fees = _value.mul(feePerCreate).div(10000);
        uint256 tokensToMint = _value.sub(fees);

        feeBalanceInWei = feeBalanceInWei.add(fees);

        totalSupplyA = newTotalSupplyA;
        totalSupplyB = newTotalSupplyB;

        balanceOf[_to] = balanceOf[_to].add(_tokenCount);
        users.push(_to);
        existingUsers[_to] = existingUsers[_to].add(1);

        emit Transfer(address(0), _to, _tokenCount);

        return _tokenCount;
    }
    function getAddresses()
        external
        view
        returns (
            address _roleManagerAddress,
            address _operator,
            address _oracle,
            address _wethAddress,
            address _ethAddress,
            address _custodianAddress
        )
    {
        _roleManagerAddress = roleManagerAddress;
        _operator = operator;
        _oracle = address(oracle);
        _wethAddress = WETH_ADDRESS;
        _ethAddress = ETH_ADDRESS;
        _custodianAddress = address(this);
    }
    function startCustodian(address _custodian, address _oracle, address _weth) external onlyRole(0x04) onlyOperator returns(bool success) {
        Custodian custodian = Custodian(_custodian);
        (uint256 _totalSupplyA, uint256 _totalSupplyB) = custodian.getStates();
        require(_totalSupplyA > 0 && _totalSupplyB > 0);

        totalSupplyA = _totalSupplyA;
        totalSupplyB = _totalSupplyB;

        priceA = custodian.getPrice();
        priceB = custodian.getPrice();

        roleManager = RoleManager(_custodian);
        operator = _custodian;

        emit CustodianStarted(priceA, priceB);
        emit TotalSupplyChanged(totalSupplyA, totalSupplyB);

        return true;
    }
    function collectFee(uint256 _amount) public onlyOperator returns(bool success){
        require(redeem != true);
        uint256 amount = _amount.sub(balance());
        oracle.collectFee.value(amount)(ORACLE_INTERFACE_ID);
        emit CollectFee(oracle, amount);
        return true;
    }
    function balance() internal view returns(uint256){
        return address(this).balance.sub(feeBalanceInWei);
    }
    function totalUsers() external view returns (uint256) {
        return users.length;
    }
    function updateOperator()
    public
    returns(bool success)
    {
        require(now.sub(lastOperationTime) >= operationCoolDown);

        address newOperator = msg.sender;
        operator = newOperator;
        emit OperatorUpdated(newOperator, operator);
        lastOperationTime = now;
        return true;
    }
    function timestamp() internal view returns (uint) {
        return block.timestamp;
    }
    function create()
    public payable
    returns(bool success)
    {
        require(redeem != true);
        return createInternal(msg.sender, msg.value);
    }
    function createInternal(address _owner, uint256 _value)
    internal
    returns(bool success)
    {
        require(_value >= feePerCreate);

        uint256 amountA = _value.mul(100).div(priceA.add(priceB)).sub(feePerCreate);
        uint256 amountB = _value.sub(amountA).sub(feePerCreate);

        require(amountA > 0 && amountB > 0);

        uint256 tokenId = users.length;
        users.push(_owner);
        balanceOf[tokenId] = balanceOf[tokenId].add(1);
        totalSupplyA = totalSupplyA.add(amountA);
        totalSupplyB = totalSupplyB.add(amountB);
        emit Transfer(address(0), _owner, tokenId);
        return true;
    }
    function approve(
        uint256 _tokenId,
        address _spender,
        uint256 _value
    )
    public
    returns(bool success)
    {
        require(_tokenId == 0 || _tokenId == 1);

        address owner = users[_tokenId];
        require(owner != address(0));

        if (_value > 0 && allowance[owner][_spender] == 0) {
            allowance[owner][_spender] = _value;
            emit Approval(owner, _spender, _value);
        } else if (_value == 0 && allowance[owner][_spender] != 0) {
            delete allowance[owner][_spender];
            emit Approval(owner, _spender, 0);
        }
        return true;
    }
}


// dropped 3 malformed fragment(s) from the model output
