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

interface AccountInterface {
  function balanceOf(address _owner, address _token) external view returns (uint256);
  function allowance(address _owner, address _spender, address _token) external view returns (uint256);
  function totalSupply(address _token) external view returns (uint256);
  function transfer(address _to, uint256 _value, address _token) external returns (bool);
  function transferFrom(address _from, address _to, uint256 _value, address _token) external returns (bool);
  function approve(address _spender, uint256 _value, address _token) external returns (bool);
  function increaseAllowance(address _spender, uint256 _addedValue, address _token) external returns (bool);
  function decreaseAllowance(address _spender, uint256 _subtractedValue, address _token) external returns (bool);
}

interface DateTimeInterface {
  function getTimestamp() external view returns (uint256);
}

interface TokenInterface {
  function totalSupply() external returns (uint256);

  function balanceOf(address owner) external returns (uint256);

  function allowance(address owner, address spender) external returns (uint256);

  function transfer(address to, uint256 value) external returns (bool);

  function approve(address spender, uint256 value) external returns (bool);

  function transferFrom(address from, address to, uint256 value) external returns (bool);

  event Transfer(address indexed from, address indexed to, uint256 value);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface EscrowInterface {
  function withdraw(address _token, address _to, uint256 _value) external;
  function deposit(address _token, address _from, uint256 _value) external;
  function balanceOf(address _token, address _account) external view returns (uint256);
  function totalBalanceOf(address _token) external view returns (uint256);
}

contract ReserveManagerInterface {
    using SafeMath for uint256;
    address public owner;
    address public authority;
    bool public stopped;
    address public escrow;
    address public accountFactory;
    address public config;
    address public dateTime;
    uint256 public deployTimestamp;
    uint256 public TIME_INTERVAL;
    Order[] public orders;
    mapping (bytes32 => Order) public orderToOrder;
    mapping (bytes32 => bool) public isOrder;
    mapping (address => bytes32[]) public accountToOrders;
    mapping (bytes32 => bool) public cancelledOrders;
    mapping (uint256 => mapping (address => uint256)) public deposits;
    mapping (uint256 => mapping (address => uint256)) public withdrawals;
    mapping (uint256 => mapping (address => uint256)) public profits;
    mapping (uint256 => mapping (address => uint256)) public losses;
    mapping (uint256 => mapping (address => uint256)) public reserves;
    mapping (address => uint256) public lastReserveRuns;
    mapping (bytes32 => Cumulative) public orderToCumulative;
    string public constant VERSION = '1.0.0';
    string public constant TIME_UNIT = 'seconds';
    string public constant TIME_INTERVAL_UNIT = 'minutes';
    event LogDeploy(
      address indexed _owner,
      address indexed _authority,
      bool _stopped,
      address _escrow,
      address _accountFactory,
      address _config,
      address _dateTime,
      uint256 _deployTimestamp,
      uint256 _TIME_INTERVAL
    );
    event LogStop();
    event LogStart();
    event LogSetOwner(address indexed previousOwner, address indexed newOwner);
    event LogSetAuthority(address indexed authority);
    event LogSetEscrow(address indexed escrow);
    event LogSetAccountFactory(address indexed accountFactory);
    event LogSetConfig(address indexed config);
    event LogSetDateTime(address indexed dateTime);
    event LogCreateOrder(
      bytes32 indexed _hash,
      address indexed _maker,
      address indexed _taker,
      address _tokenA,
      address _tokenB,
      uint256 _amountA,
      uint256 _amountB,
      uint256 _value,
      uint256 _timestamp
    );
    event LogProcessOrder(
      bytes32 indexed _hash,
      address indexed _maker,
      address indexed _taker,
      address _tokenA,
      address _tokenB,
      uint256 _amountA,
      uint256 _amountB,
      uint256 _value,
      uint256 _timestamp
    );
    event LogCancelOrder(
      bytes32 indexed _hash,
      address indexed _maker,
      address indexed _taker,
      address _tokenA,
      address _tokenB,
      uint256 _amountA,
      uint256 _amountB,
      uint256 _value,
      uint256 _timestamp
    );
    event LogUpdateOrderCumulativeValue(
      bytes32 indexed _hash,
      uint256 _cumulativeAmountA,
      uint256 _cumulativeAmountB,
      uint256 _cumulativeValue
    );
    event LogTransferSurplus(
      address indexed _from,
      address indexed _to,
      address _token,
      uint256 _value
    );
    event LogLockSurplus(
      address indexed _from,
      address indexed _to,
      address _token,
      uint256 _value
    );
    event LogRelease(
      address indexed _from,
      address indexed _to,
      address _token,
      uint256 _value
    );
    event LogLock(
      address indexed _from,
      address indexed _to,
      address _token,
      uint256 _value,
      uint256 _timestamp,
      uint256 _duration
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyAuthority() {
      require(msg.sender == authority);
      _;
    }
    modifier stoppable {
      require(!stopped);
      _;
    }
    modifier stoppableByOwner {
      require(stopped || msg.sender == owner);
      _;
    }
    modifier nonReentrant() {
      require(_nonReentrantStatus != 1);
      _nonReentrantStatus = 1;
      _;
      _nonReentrantAfter();
      _nonReentrantStatus = 2;
    }
    modifier reentrantNotInitialized() {
      require(_nonReentrantStatus == 0);
      _nonReentrantInit();
      _;
    }
    modifier reentrantOnlyInitialized() {
      require(_nonReentrantStatus == 2);
      _;
    }
    modifier nonReentrantBefore() {
      require(_nonReentrantStatus != 1);
      _;
    }
    modifier nonReentrantAfter() {
      _nonReentrantStatus = 2;
    }
    uint256 private _nonReentrantStatus;
    struct Order {
      address maker;
      address taker;
      address tokenA;
      address tokenB;
      uint256 amountA;
      uint256 amountB;
      uint256 value;
      uint256 timestamp;
    }
    struct Cumulative {
      uint256 cumulativeAmountA;
      uint256 cumulativeAmountB;
      uint256 cumulativeValue;
    }

    function _nonReentrantInit() internal {
      assert(_nonReentrantStatus == 0);
      _nonReentrantStatus = 1;
    }
    function _nonReentrantAfter() internal {
      assert(_nonReentrantStatus == 1);
      _nonReentrantStatus = 0;
    }
    function _msgSender() internal view returns (address payable) {
      return msg.sender;
    }
    function stop() external onlyStoppable {
      emit LogStop();
      stopped = true;
    }
    function onlyStoppable() public view returns(bool) {
      return _isContract(msg.sender) || msg.sender == authority || owner == address(0);
    }
    function _isContract(address _addr) internal view returns (bool) {
      uint size;
      assembly { size := extcodesize(_addr) }
      return size > 0;
    }
    function lock(address _tokenA, address _tokenB, uint256 _amountA, uint256 _amountB, uint256 _value) public {
      emit LogLock(msg.sender, tx.origin, _tokenA, _amountA, _amountB, _value, now, TIME_INTERVAL);

      require(isValidToken(_tokenA));
      require(isValidToken(_tokenB));

      AccountInterface account = AccountInterface(accountFactory);

      require(account.balanceOf(tx.origin, _tokenA) >= _amountA, "Reserve:lock INSUFFICIENT_BALANCE");
      require(account.balanceOf(tx.origin, _tokenB) >= _amountB, "Reserve:lock INSUFFICIENT_BALANCE");

      if (_amountA > 0) {
        reserves[_value][_tokenA] = reserves[_value][_tokenA].add(_amountA);
      }

      if (_amountB > 0) {
        reserves[_value][_tokenB] = reserves[_value][_tokenB].add(_amountB);
      }
    }
    function isValidToken(address _token) internal view returns (bool) {
      if (_token == address(0)) {
        return true;
      } else if (_token == address(authority)) {
        return true;
      } else if (owner == address(0)) {
        return false;
      } else {
        return Authority(authority).getPermission(owner, _token);
      }
    }
    function setOwner(address _newOwner) external onlyOwner {
      emit LogSetOwner(owner, _newOwner);
      owner = _newOwner;
    }
    function setDateTime(address _dateTime) public onlyAuthority {
      require(_dateTime != address(0), "Utils::INVALID_ADDRESS");
      dateTime = _dateTime;
    }
    function createOrder(
      address[3] _addresses,
      uint256[3] _values,
      bytes calldata _data
    ) external nonReentrant {
      address maker = _addresses[0];
      address taker = _addresses[1];
      address tokenA = _addresses[2];
      uint256 amountA = _values[0];
      uint256 amountB = _values[1];
      uint256 value = _values[2];

      require(maker != address(0));
      require(taker != address(0));
      require(tokenA != address(0));
      require(amountA > 0);
      require(amountB > 0);
      require(value > 0);

      bytes32 hash = keccak256(abi.encodePacked(this, maker, taker, tokenA, amountA, amountB, value));

      require(isOrder[hash] == false);

      Order memory order = Order({
        maker: maker,
        taker: taker,
        tokenA: tokenA,
        tokenB: tokenB,
        amountA: amountA,
        amountB: amountB,
        value: value,
        timestamp: now
      });

      orderToOrder[hash] = order;
      isOrder[hash] = true;
      orders.push(order);

      emit LogCreateOrder(hash, maker, taker, tokenA, tokenB, amountA, amountB, value, now);
    }
    function getOrdersForAccount(address _account) external view returns (bytes32[]) {
      return accountToOrders[_account];
    }
    function lockSurplus(
      address _token,
      address _from,
      address _to,
      uint256 _value
    ) external {
      emit LogLockSurplus(_from, _to, _token, _value);

      require(isContract(_to), "Reserve::lockSurplus INSUFFICIENT_BALANCE_IN_ESCROW");
      require(EscrowInterface(escrow).balanceOf(_token, _to) >= _value, "Reserve::lockSurplus RESERVE_INSUFFICIENT_BALANCE");

      reserves[_to][_token] = reserves[_to][_token].add(_value);

      emit LogRelease(_token, _to, _to, _value);
    }
    function isContract(address _addr) internal view returns (bool) {
      uint256 length;

      assembly {

        length := extcodesize(_addr)
      }
      return (length > 0);
    }
    function updateOrderCumulativeValue(bytes32 _hash, uint256 _cumulativeAmountA) public onlyAuthority {
      Order storage order = orderToOrder[_hash];
      require(order.timestamp > 0);
      require(order.value > 0);
      require(order.amountA > 0);
      require(order.amountB > 0);
      require(order.tokenA != address(0));
      require(order.tokenB != address(0));

      Cumulative storage cumulative = orderToCumulative[_hash];

      cumulative.cumulativeAmountA = _cumulativeAmountA;
      cumulative.cumulativeAmountB = _cumulativeAmountA.mul(order.amountB).div(order.amountA);
      cumulative.cumulativeValue = cumulative.cumulativeAmountB.mul(order.value).div(order.amountB);

      emit LogUpdateOrderCumulativeValue(_hash, cumulative.cumulativeAmountA, cumulative.cumulativeAmountB, cumulative.cumulativeValue);
    }
    function getOrder(bytes32 _hash) external view returns (
      address maker,
      address taker,
      address tokenA,
      address tokenB,
      uint256 amountA,
      uint256 amountB,
      uint256 value,
      uint256 timestamp
    ) {
      Order memory o = orderToOrder[_hash];
      return (
        o.maker,
        o.taker,
        o.tokenA,
        o.tokenB,
        o.amountA,
        o.amountB,
        o.value,
        o.timestamp
      );
    }
    function setAuthority(address _newAuthority) public onlyOwner returns (bool success) {
      address oldAuthority = authority;
      authority = _newAuthority;
      emit LogSetAuthority(oldAuthority);
      return true;
    }
    function getAllOrders() external view returns(Order[] memory) {
      return orders;
    }
    function release(address _token, address _to, uint256 _value) external {
      emit LogRelease(_token, _to, _token, _value);

      require(isUserWhitelisted(_token));
      require(ReserveInterface(escrow).reserves(_token) >= _value, "Release: reserve INSUFFICIENT_BALANCE");
      EscrowInterface(escrow).run(_token, now);
      emit LogRelease(_token, _to, _token, _value);
    }
    function isUserWhitelisted(address _user) internal view returns (bool) {
      if (_user == address(this)) {
        return true;
      } else if (_user == authority) {
        return true;
      } else if (owner == address(0)) {
        return false;
      } else {
        return Authority(owner).isWhitelisted(_user);
      }
    }
    function processOrder(bytes32 _hash) public {
      require(isOrder[_hash]);
      require(cancelledOrders[_hash] == false);
      Order memory order = orderToOrder[_hash];
      require(order.timestamp < now);
      require(order.value > 0);
      require(order.amountA > 0);
      require(order.amountB > 0);
      require(order.tokenA != address(0));
      require(order.tokenB != address(0));

      bytes32 key = keccak256(abi.encodePacked(order.maker, order.taker, order.tokenA, order.tokenB, order.amountA, order.amountB, order.value, order.timestamp));

      require(key == _hash);

      require(orderToCumulative[key].cumulativeAmountA == 0 && orderToCumulative[key].cumulativeAmountB == 0 && orderToCumulative[key].cumulativeValue == 0);

      orderToCumulative[key].cumulativeAmountA = order.amountA;
      orderToCumulative[key].cumulativeAmountB = order.amountB;
      orderToCumulative[key].cumulativeValue = order.value;

      emit LogProcessOrder(
        _hash,
        order.maker,
        order.taker,
        order.tokenA,
        order.tokenB,
        order.amountA,
        order.amountB,
        order.value,
        order.timestamp
      );

      isOrder[_hash] = false;
    }
    function updateOrderCumulativeValueBatch(bytes32[] hashes, uint256[] values) external {
      require(hashes.length == values.length);

      for (uint i = 0; i < hashes.length; i++) {
        updateOrderCumulativeValue(hashes[i], values[i]);
      }
    }
    function start() external onlyStoppable {
      emit LogStart();
      stopped = false;
    }
    function setEscrow(address _escrow) public onlyOwner {
      require(_escrow != address(0), "Utils::INVALID_ADDRESS");
      escrow = _escrow;
    }
    function hashToOrder(bytes32 _hash) external view returns (
      address maker,
      address taker,
      address tokenA,
      address tokenB,
      uint256 amountA,
      uint256 amountB,
      uint256 value,
      uint256 timestamp
    ) {
      Order memory o = orderToOrder[_hash];
      return (
        o.maker,
        o.taker,
        o.tokenA,
        o.tokenB,
        o.amountA,
        o.amountB,
        o.value,
        o.timestamp
      );
    }
    function transferSurplus(address _from, address _to, address _token, uint256 _value) external {
      emit LogTransferSurplus(msg.sender, _to, _token, _value);

      require(isContractAllowed(msg.sender), "DSAuth::callers must be allowed");
      require(ReserveManagerInterface(reserve).reserves(_token) >= _value, "Reserve: insufficient balance");

      reserves[_token][_from] = reserves[_token][_from].sub(_value);

      EscrowInterface(escrow).withdraw(_token, _to, _value);
    }
    function isContractAllowed(address _contract) internal view returns (bool) {
      if (_contract == address(this)) {
        return true;
      } else if (_contract == authority) {
        return true;
      } else if (owner == address(0)) {
        return false;
      } else {
        return Authority(owner).allowed(_contract, address(this));
      }
    }
    function updateReserveValues(address _account, uint256 _timestamp) external {
      require(lastReserveRuns[_account] < _timestamp);
      lastReserveRuns[_account] = _timestamp;

      uint256 reserveA = 0;
      uint256 reserveB = 0;
      uint256 reserveValue = 0;

      for (uint i = 0; i < accountToOrders[_account].length; i++) {
        bytes32 hash = accountToOrders[_account][i];
        Order storage order = orderToOrder[hash];

        if (!cancelledOrders[hash]) {
          reserveA += deposits[_timestamp][_account];
          reserveB += deposits[_timestamp][_account];
          reserveValue += deposits[_timestamp][_account];
        } else {
          reserveA -= withdrawals[_timestamp][_account];
          reserveB -= withdrawals[_timestamp][_account];
          reserveValue -= withdrawals[_timestamp][_account];
        }
      }

      reserves[_timestamp][_account] = reserveValue;
    }
}


// dropped 3 malformed fragment(s) from the model output
