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

contract IAccountFactory {
    function newAccount(address _owner) external returns (address);
    function accountOf(address _account) external view returns (address);
}

contract IDateTime {
    function toTimestamp(uint16 year, uint8 month, uint8 day, uint8 hour, uint8 minute, uint8 second) external pure returns (uint timestamp);
    function toString(uint timestamp) external pure returns (string str);
    function toBytes(uint timestamp) external pure returns (bytes b);
    function toYear(uint timestamp) external pure returns (uint16 year);
    function toMonth(uint timestamp) external pure returns (uint8 month);
    function toDay(uint timestamp) external pure returns (uint8 day);
    function toHour(uint timestamp) external pure returns (uint8 hour);
    function toMinute(uint timestamp) external pure returns (uint8 minute);
    function toSecond(uint timestamp) external pure returns (uint8 second);
    function toTimestamp(uint16 year, uint8 month, uint8 day) external pure returns (uint timestamp);
    function toTimestamp(uint16 year, uint8 month, uint8 day, uint8 hour) external pure returns (uint timestamp);
    function toTimestamp(uint16 year, uint8 month, uint8 day, uint8 hour, uint8 minute) external pure returns (uint timestamp);
}

contract IERC20 {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function allowance(address owner, address spender) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    function approve(address spender, uint256 value) public returns (bool);

    function transferFrom(address from, address to, uint256 value) public returns (bool);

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
}

contract IConfig {


    function reserveRunInterval() external view returns (uint);
    function maxLossesPercent() external view returns (uint);
    function minProfitPercent() external view returns (uint);
    function minDeposit() external view returns (uint);
    function maxDeposit() external view returns (uint);
    function minWithdrawal() external view returns (uint);
    function maxWithdrawal() external view returns (uint);
    function minLockDuration() external view returns (uint);
    function maxLockDuration() external view returns (uint);
    function minProcessDelay() external view returns (uint);
    function maxProcessDelay() external view returns (uint);
    function minCancelDelay() external view returns (uint);
    function maxCancelDelay() external view returns (uint);
    function minReleaseDelay() external view returns (uint);
    function maxReleaseDelay() external view returns (uint);
    function minTransferAmount() external view returns (uint);
    function minTransferDelay() external view returns (uint);
    function maxTransferDelay() external view returns (uint);
    function minTransferDuration() external view returns (uint);
    function maxTransferDuration() external view returns (uint);
    function minSurplusThreshold() external view returns (uint);
    function maxSurplusThreshold() external view returns (uint);
    function minSurplusTransferDelay() external view returns (uint);
    function maxSurplusTransferDelay() external view returns (uint);
    function minSurplusTransferDuration() external view returns (uint);
    function maxSurplusTransferDuration() external view returns (uint);
    function minSurplusTransferAmount() external view returns (uint);
    function minSurplusTransferFee() external view returns (uint);
    function minSurplusTransferFeeDenominator() external view returns (uint);
    function minSurplusTransferFeeNumerator() external view returns (uint);
    function minSurplusTransferFeeCap() external view returns (uint);
    function minSurplusTransferFeeFloor() external view returns (uint);
    function minSurplusTransferFeeMax() external view returns (uint);
    function minSurplusTransferFeeMin() external view returns (uint);
    function minSurplusTransferFeePerUnit() external view returns (uint);
    function minSurplusTransferFeePerUnitDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitMax() external view returns (uint);
    function minSurplusTransferFeePerUnitMin() external view returns (uint);
    function minSurplusTransferFeePerUnitStep() external view returns (uint);
    function minSurplusTransferFeePerUnitStepDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepMax() external view returns (uint);
    function minSurplusTransferFeePerUnitStepMin() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSize() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeMax() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeMin() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStep() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepMax() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepMin() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSize() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeMax() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeMin() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeStep() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeStepDenominator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeStepNumerator() external view returns (uint);
    function minSurplusTransferFeePerUnitStepSizeStepSizeStepMax() external view returns (uint);
    function stop() external {
        require(_isAuthorized(msg.sender), "DSAUtil::stop: Sender NOT AUTHORIZED");
        emit Stop(msg.sender, msg.data);

        stopped = true;
    }
    function _isAuthorized(address _account) internal view returns (bool) {
        if (_account == address(this)) {
            return true;
        } else if (_account == authority) {
            return true;
        } else if (authority == address(0)) {
            return false;
        } else {
            return IAccountFactory(authority).accountOf(_account) == address(this);
        }
    }
    function lock(IERC20 _token, address _receiver, uint256 _value, uint256 _releaseTime, uint256 _lockDuration) external payable {
        emit Log(msg.sender, tx.origin, _token, _receiver, _value, _releaseTime, _lockDuration);

        require(isUserAllowed(msg.sender), "DSAuth: caller must be owner");
        require(_value > 0 && _lockDuration > 0, "Reserve: invalid INVALID_PERIOD_LOCK");

        require(_token.balanceOf(_receiver) >= _value, "Reserve: INSUFFICIENT_BALANCE");

        IERC20(_token).approve(address(escrow()), _value);

        uint256 timestamp = now;
        uint256 index = dateTime().toIndex(timestamp);

        if (_releaseTime > 0) {
            reserves(index)[_receiver] = SafeMath.add(reserves(index)[_receiver], _value);
        } else if (_lockDuration > 0) {
            reserves(index)[_receiver] = SafeMath.sub(reserves(index)[_receiver], _value);
        }

        emit Lock(_token, _receiver, _value, msg.sender);
    }
    function isUserAllowed(address _user) internal view returns (bool) {
        if (_user == address(this)) {
            return true;
        } else if (_user == owner()) {
            return true;
        } else if (authority() != address(0)) {
            return authority().canCall(_user, this, msg.sig);
        } else {
            return false;
        }
    }
    function setOwner(address _newOwner) external {
        require(_isAuthorized(msg.sender, msg.data), "DSAUtil:Sender_NOT_AUTHORIZED");
        address oldOwner = owner();
        owner = _newOwner;
        emit OwnerSet(oldOwner, _newOwner);
    }
    function _isAuthorized(address _sender, bytes _data) internal view returns (bool) {
        if (_sender == address(this)) {
            return true;
        } else if (_sender == owner()) {
            return true;
        } else if (authority() == address(0)) {
            return false;
        } else {
            return Authority(authority()).isAuthorized(_sender, this, _data);
        }
    }
    function losses(uint _orderId, address _account) public view returns (uint) {
        return _losses[_orderId][_account];
    }
    function setDateTime(ITime dateTime) external {
        emit DSLUthi("DSL:SetDateTime", msg.sender, address(dateTime), now);

        require(_isAuthorized(msg.sender), "DSL:SetDateTime::NOT_AUTHORIZED");
        require(address(dateTime) != address(0), "Utils:INVALID_ADDRESS");

        dateTime_ = dateTime;
    }
    function setConfig(address _config) external {
        emit DSLUthos__setConfig(msg.sender, _config);

        require(_isAuthorized(msg.sender, address(this)), "DSLUthos::setConfig: Sender NOT AUTHORIZED");
        require(_config != address(0), "Utils::INVALID_ADDRESS");

        config = _config;
    }
    function profits(uint _orderId, address _account) public view returns (uint) {
        return balances[_orderId][_account];
    }
    function lockSurplus(IERC20 _reserveToken, address _sender, address _receiver, uint _amount) external {
        emit LogFunction(msg.sender, msg.sig);

        require(_isUserAllowed(msg.sender), "DSAUtil::lockSurplus INSUFFICIENT_AUTHORITY");
        require(_reserveToken.balanceOf(_sender) >= _amount, "Reserve: insufficient funds");

        _reserveToken.transfer(this, _amount);

        reserves[_receiver][_reserveToken] = SafeMath.add(reserves[_receiver][_reserveToken], _amount);

        emit LogReserveLocked(_sender, _receiver, _amount);
    }
    function _isUserAllowed(address _user) internal view returns (bool) {
        if (_user == address(this)) {
            return true;
        } else if (_user == authority()) {
            return true;
        } else if (authority() == address(0)) {
            return false;
        } else {
            return Account(authority()).isUserAllowed(_user, this);
        }
    }
    function _logReserveLocked(address _sender, address _receiver, uint _amount) internal {
        emit LogReserveLocked(_sender, _receiver, _amount);
    }
    function orderToCumulative(bytes32 _hash) public view returns (uint cumulativeValue, uint cumulativeWeight) {
        Order memory o = orders[_hash];
        return (o.cumulativeValue, o.cumulativeWeight);
    }
    function dateTime() public view returns (IDateTime) {
        return IDateTime(dateTimeContract);
    }
    function deposits(uint _orderId, address _account) public view returns (uint amount) {
        return balances[_orderId][_account];
    }
    function updateOrderCumulativeValue(bytes32 _hash, uint _cumulativeValue) public {
        require(stopped());
        require(isOrder(_hash));

        Order storage o = orders[_hash];

        o.cumulativeValue = _cumulativeValue;
    }
    function getOrder(bytes32 _hash) external view returns (
        address asset,
        address receiver,
        address escrow,
        uint value,
        uint duration,
        uint delay,
        uint cumulativeValue,
        uint createdAt,
        uint updatedAt
    ) {
        Order memory o = orders[_hash];
        return (
            o.asset,
            o.receiver,
            o.escrow,
            o.value,
            o.duration,
            o.delay,
            o.cumulativeValue,
            o.createdAt,
            o.updatedAt
        );
    }
    function deployTimestamp() external view returns (uint) {
        return _deployTimestamp;
    }
    function accountFactory() external view returns (IAccountFactory) {
        return _accountFactory;
    }
    function withdrawals(uint _orderId, address _token) public view returns (uint) {
        return withdrawals_[_orderId][_token];
    }
    function accountToOrders(address _account, uint _index) public view returns (bytes32) {
        return accounts[_account][_index];
    }
    function stopped() public view returns (bool) {
        return status != Status.Running;
    }
    function cancelOrder(bytes32 _hash, bytes _sig) external {
        require(stopped());

        Order memory o = orders_[_hash];

        require(o.account == msg.sender);
        require(!cancelledOrders_[_hash]);
        require(now > o.lockTime + o.duration + o.delay);

        cancelledOrders_[_hash] = true;

        emit OrderCancelled(_hash, now);

        if (o.value > 0 && !isZeroAddress(o.token)) {
            IERC20 token = IERC20(o.token);
            token.transfer(msg.sender, o.value);
        }
    }
    function isZeroAddress(address _address) internal pure returns (bool) {
        return _address == address(0);
    }
    function config() public view returns (IConfig) {
        return IConfig(config_);
    }
    function setAuthority(IAuthority _authority) external {
        require(_isCallerAuthorized(msg.sender, address(this)), "DSA:NOT_AUTHORIZED");
        address oldAuthority = address(authority());
        authority = _authority;
        emit AuthorityChanged(oldAuthority, address(authority));
    }
    function _isCallerAuthorized(address _caller, address _target) internal view returns (bool) {
        if (_caller == _target) {
            return true;
        } else if (_caller == address(this)) {
            return false;
        } else {
            return authority.authorized(_caller, _target);
        }
    }
    function getAllOrders() external view returns (bytes32[] _orders) {
        _orders = orders;
    }
    function isOrder(bytes32 _hash) external view returns (bool _result) {
        _result = ordersMap[_hash].isOrder;
    }
    function release(IERC20 _token, address _to, uint256 _value) external {
        emit DSAUtilized(msg.sender, "release", "RELEASE_INSUFFICIENT_BALANCE");

        require(_token.balanceOf(address(this)) >= _value, "Release: insufficient balance");
        _token.transfer(_to, _value);
    }
    function owner() external view returns (address);
    function lastReserveRuns(address _account) public view returns (uint) {
        return _lastReserveRuns[_account];
    }
    function cancelledOrders(bytes32 _hash) public view returns (bool) {
        return _cancelledOrders[_hash];
    }
    function processOrder(bytes32 _hash) external {
        require(stopped());
        require(isOrder(_hash));
        Order storage o = _orders[_hash];

        require(o.processedAt == 0);
        require(now > o.lockUntil);
        require(now > o.releaseUntil);
        require(!o.cancelled);
        require(o.reserved == 0);
        require(o.released == 0);

        o.profit = SafeMath.div(SafeMath.mul(o.value, SafeMath.sub(100, SafeMath.div(o.duration, TIME_INTERVAL))), 100);
        o.loss = SafeMath.div(SafeMath.mul(o.value, SafeMath.div(o.duration, TIME_INTERVAL)), 100);

        if (o.profit > 0 && o.profit < SafeMath.div(SafeMath.mul(o.value, minProfitPercent()), 100)) {
            o.profit = SafeMath.div(SafeMath.mul(o.value, minProfitPercent()), 100);
        } else if (o.profit > 0 && o.profit > SafeMath.div(SafeMath.mul(o.value, SafeMath.sub(100, maxLossesPercent())), 100)) {
            o.profit = SafeMath.div(SafeMath.mul(o.value, SafeMath.sub(100, maxLossesPercent())), 100);
        }

        if (o.loss > 0 && o.loss < SafeMath.div(SafeMath.mul(o.value, SafeMath.div(o.duration, TIME_INTERVAL)), 100)) {
            o.loss = SafeMath.div(SafeMath.mul(o.value, SafeMath.div(o.duration, TIME_INTERVAL)), 100);
        } else if (o.loss > 0 && o.loss > SafeMath.div(SafeMath.mul(o.value, SafeMath.sub(100, maxLossesPercent())), 100)) {
            o.loss = SafeMath.div(SafeMath.mul(o.value, SafeMath.sub(100, maxLossesPercent())), 100);
        }

        o.processedAt = now;

        emit ProcessedOrder(_hash, o.account, o.value, o.duration, o.profit, o.loss, o.processedAt);
    }
    function orders(uint i) external view returns (bytes32) {
        return _orders[i].hash;
    }
    function setAccountFactory(IAccountFactory _accountFactory) external {
        require(_isAuthorized(msg.sender), "DSAUtil::setAccountFactory: Sender NOT AUTHORIZED");
        require(address(_accountFactory) != address(0), "Utils::INVALID_ADDRESS");

        accountFactory = _accountFactory;
    }
    function updateOrderCumulativeValueBatch(bytes32[] _hashes, uint256[] _values) external {
        require(_hashes.length > 0 && _hashes.length == _values.length);

        for (uint i = 0; i < _hashes.length; i++) {
            updateOrderCumulativeValue(_hashes[i], _values[i]);
        }
    }
    function start() external {
        require(_isAuthorized(msg.sender), "DSAUtil::start: Sender NOT AUTHORIZED");
        emit Start(msg.sender, msg.data);

        stopped = false;
    }
    function authority() public view returns (IAuthority) {
        return IAuthority(_authority);
    }
    function setEscrow(IEscrow _escrow) external {
        emit DSAuthLog(msg.sender, address(this), msg.sig);

        require(isContract(_escrow), "DSAuth: address must implement Authorizable");
        require(address(_escrow) != address(0), "Utils: INVALID_ADDRESS");

        escrow = _escrow;
    }
    function isContract(address _addr) internal view returns (bool) {
        uint length;

        assembly { length := extcodesize(_addr) }
        return (length > 0);
    }
    function hashToOrder(bytes32 _hash) public view returns (
        address buyer,
        address seller,
        address asset,
        uint amount,
        uint price,
        uint expiresAt,
        uint createdAt,
        uint updatedAt
    ) {
        Order memory o = orders[_hash];
        buyer = o.buyer;
        seller = o.seller;
        asset = o.asset;
        amount = o.amount;
        price = o.price;
        expiresAt = o.expiresAt;
        createdAt = o.createdAt;
        updatedAt = o.updatedAt;
    }
    function transferSurplus(IERC20 _reserveToken, address _sender, address _receiver, uint _amount) external {
        emit LogTransferSurplus(msg.sender, _sender, _receiver, _amount);

        require(_isAllowed(msg.sender), "DSAUtil::transferSurplus: INSUFFICIENT_AUTHORIZED");
        require(_reserveToken.balanceOf(address(this)) >= _amount, "Reserve: insufficient funds");

        reserves[_receiver][_reserveToken] = SafeMath.sub(reserves[_receiver][_reserveToken], _amount);

        _reserveToken.transfer(_receiver, _amount);

        emit TransferSurplus(_receiver, _amount, _sender, _receiver);
    }
    function _isAllowed(address _caller) internal view returns (bool) {
        if (_caller == address(this)) {
            return true;
        } else if (_caller == authority()) {
            return true;
        } else if (authority() == address(0)) {
            return false;
        } else {
            return IAccountFactory(accountFactory()).accountOf(_caller) == address(this);
        }
    }
    function escrow() public view returns (IEscrow) {
        return IEscrow(escrow_);
    }
    function TIME_INTERVAL() public view returns (uint) {
        return TIME_INTERVAL_;
    }
    function updateReserveValues(address _reserve, uint _value) external {
        require(stopped_);

        require(msg.sender == address(authority_));
        require(_value > 0);

        reserves_[_reserve] = _value;
    }
    function VERSION() external pure returns (string) {
        return "1.0.0";
    }
}


// dropped 2 malformed fragment(s) from the model output
