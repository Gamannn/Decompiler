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

contract Swap {
    address public owner;
    string constant public VERSION = "0.3.1";
    Status public status = Status.ACTIVE;
    mapping (address => bool) private oracleWhitelist;
    uint16 public ASSET_TYPE;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    mapping(bytes32 => uint32) private swapIdToExpiration;
    uint256 private swapCount;
    enum Status { ACTIVE, CLOSED }
    event LogSwapCreated(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _swapId,
        uint256 _expiration
    );
    event LogClaim(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _swapId
    );
    event LogRelease(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _swapId
    );
    event LogReturnFunds(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _swapId
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyActive() {
      require(status == Status.ACTIVE);
      _;
    }
    modifier onlyOracle(address _oracle) {
      require(oracleWhitelist[_oracle]);
      _;
    }
    event LogStatusChange(Status oldStatus, Status newStatus);

    function create(
      address _seller,
      bytes _assetData,
      bytes32 _swapId,
      uint8 _expirationDurationInMinutes,
      uint256 _minAmount,
      uint256 _maxAmount
    )
    public
    onlyActive
    onlyOracle(msg.sender)
    returns(bool success)
    {
      bytes32 hash = keccak256(_seller, _assetData, _swapId, msg.sender);

      validateSwapParameters(hash, _swapId, _expirationDurationInMinutes, _minAmount, _maxAmount);

      uint32 expiration = now.add(_expirationDurationInMinutes.mul(60));
      require(expiration > 0);
      swapIdToExpiration[hash] = expiration;

      emit LogSwapCreated(
        _seller,
        msg.sender,
        msg.sender,
        _assetData,
        _swapId,
        expiration
      );

      return true;
    }
    function validateSwapParameters(
      bytes32 _hash,
      bytes32 _swapId,
      uint8 _expirationDurationInMinutes,
      uint256 _minAmount,
      uint256 _maxAmount
    )
    internal
    view
    {
      require(_expirationDurationInMinutes > 0, "invalid expiration duration");
      require(_minAmount > 0, "invalid min amount");
      require(_maxAmount > 0, "invalid max amount");

      require(_minAmount <= _maxAmount, "invalid min/max amount range");

      require(getSwapStatus(_hash, msg.sender, msg.sender) == Status.ACTIVE, "swap already exists");

      require(now < swapIdToExpiration[_hash], "swap allowed only until expiration time");
    }
    function setStatus(Status _status) external onlyOwner {
      emit LogStatusChange(status, _status);
      status = _status;
    }
    function revokeOracle(address _oracle) external onlyOwner {
      delete oracleWhitelist[_oracle];
    }
    function setBuyer(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId
    ) external onlyActive onlyOracle(_oracle) {

      bytes32 hash = keccak256(_assetData, _swapId);

      validateSwap(_buyer, _seller, _oracle, _assetData, _swapId, hash);

      swapIdToExpiration[hash] = 0;
      swapIdToExpiration[keccak256(_swapId)] = 1;

      emit LogSwapCreated(_buyer, _seller, _oracle, _assetData, _swapId, swapCount);
    }
    function validateSwap(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId,
        bytes32 _hash
    ) private {
      require(_buyer != msg.sender, "only the seller can call this");
      require(swapIdToExpiration[_hash] == 0, "swap already claimed or invalid");
      require(swapIdToExpiration[_swapId] == 1, "swap already expired");
    }
    function getSwapStatus(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId
    )
        external
        view
        returns (uint32 expiration)
    {
        return swapIdToExpiration[keccak256(_buyer, _seller, _oracle, _assetData, _swapId)];
    }
    function release(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId
    ) external onlyActive onlyOracle(_oracle) {

      bytes32 hash = keccak256(_buyer, _seller, _oracle, _assetData, _swapId);

      validateSwap(hash, _swapId);

      swapIdToExpiration[hash] = 0;

      if (_buyer != msg.sender && !transferAsset(_assetData)) {
        revert("failed to send asset to receiver");
      }

      if (_buyer == msg.sender) {
        LogRelease(_buyer, _seller, _oracle, _assetData, _swapId);
      } else {
        LogReturnFunds(_buyer, _seller, _oracle, _assetData, _swapId);
      }
    }
    function validateSwap(bytes32 _hash, bytes32 _swapId) private {
      require(swapIdToExpiration[_swapId] > now, "swap unclaimed or invalid");
      super.validateSwap(_hash, _swapId);
    }
    function transferAsset(bytes _assetData) private returns (bool success) {
      assembly {
        let size := mload(_assetData)

        let ret := call(
          gas,
          sload(0),
          0,
          add(_assetData, 0x20),
          size,
          0,
          0
        )

        switch ret case 0 { revert(0, 0) }
        default { success := 1 }
      }
    }
    function returnFunds(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId
    )
    public
    onlyActive
    {
      require(
        msg.sender == _buyer ||
        msg.sender == _seller ||
        oracleWhitelist[msg.sender]
      );

      bytes32 hash = keccak256(_buyer, _seller, _oracle, _assetData, _swapId);

      validateSwap(hash, _swapId);

      swapIdToExpiration[hash] = 0;

      if (_buyer != msg.sender) {

        require(sendAsset(_buyer, _assetData));

        LogReturnFunds(_buyer, _seller, _oracle, _assetData, _swapId);
      } else {

        LogReturnFunds(_buyer, _seller, _oracle, _assetData, _swapId);
      }
    }
    function sendAsset(address _to, bytes _assetData) private returns (bool success) {
      assembly {
        let x := mload(0x40)
        mstore(x, _assetData)
        success := call(gas, _to, 0, add(x, 0x20), mload(_assetData), 0, 0)
      }
    }
    function approveOracle(address _oracle) external onlyOwner {
      oracleWhitelist[_oracle] = true;
    }
    function claim(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) external onlyActive onlyOracle(_oracle) {

      bytes32 hash = keccak256(_assetData, _swapId);

      uint32 expiration = swapIdToExpiration[hash];

      if(expiration == 0) {
        expiration = now + 1 days;
        swapIdToExpiration[hash] = expiration;
        emit LogClaim(_buyer, _seller, _oracle, _assetData, _swapId);
      } else {
        require(ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash), _v, _r, _s) == _buyer);
        delete swapIdToExpiration[hash];
      }
    }
}

