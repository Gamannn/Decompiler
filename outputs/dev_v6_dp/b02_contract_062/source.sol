pragma solidity ^0.4.11;

contract Swap {
    address;
    bytes32;
    bytes32;
    event LogSetBuyer(address indexed _buyer, address indexed _seller, address indexed _oracle, uint256 _assetType, uint256 _swapId);
    string constant public VERSION = '0.3.1';
    address public owner;
    uint8 public status;
    mapping (address => bool) oracles;
    bytes2 constant public ASSET_TYPE = 0x0000;
    mapping (bytes32 => uint32) private swapIdToIndex;
    uint32 private swapCount;
    event LogCreate(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    );
    event LogRelease(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    );
    event LogClaim(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    );
    event LogReturnFunds(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOracle {
        require(oracles[msg.sender]);
        _;
    }

    function create(
        address _buyer,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    )
        returns (bool success)
    {
        require(status >= 3 && status < 7, "invalid current status");
        require(oracles[msg.sender], "invalid oracle address");

        bytes32 secret = sha3(_buyer, msg.sender, _assetType, _swapId);

        validateSecret(secret, _secretHash);

        bytes32 assetTypeHash = keccak256(_assetType);
        require(assetTypeHash == ASSET_TYPE, "invalid asset type");

        uint32 index = swapCount++;
        swapIdToIndex[_swapId] = index;
        LogCreate(_buyer, msg.sender, msg.sender, _assetType, _swapId, _status, _secretHash, _paymentDetails);
        return true;
    }
    function validateSecret(bytes32 _secret, bytes32 _secretHash) private {
        require(sha3(_secret) == _secretHash, "invalid secret");
    }
    function keccak256(bytes b) private pure returns (bytes32) {
        return keccak256(b);
    }
    function setStatus(uint8 _newStatus) onlyOwner {
        LogSetStatus(status, _newStatus);
        status = _newStatus;
    }
    function LogSetStatus(uint8 oldStatus, uint8 newStatus) constant returns (string);
    function revokeOracle(address _oldOracle) onlyOwner {
        delete oracles[_oldOracle];
    }
    function setBuyer(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId
    )
        public
    {
        require(status >= 3, "invalid current status");
        require(_buyer != msg.sender, "only the seller can call this");

        bytes32 secretHash = sha3(_buyer, _seller, _oracle, _assetType, _swapId);

        validateSecret(secretHash, _buyer);
        validateSwapId(secretHash, _swapId);

        swapIdToIndex[secretHash] = 0;
        swapIdToIndex[_swapId] = 1;

        LogSetBuyer(_buyer, _seller, _oracle, _assetType, _swapId);
    }
    function validateSwapId(bytes32 _secretHash, bytes32 _swapId) private {
        require(swapIdToIndex[_swapId] == 0, "swap already exists");
    }
    function getSwapStatus(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId
    )
        returns (uint8)
    {
        bytes32 key = sha3(_buyer, _seller, _oracle, _assetType, _swapId);

        return swapIdToIndex[key];
    }
    function release(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId
    )
        public
    {
        require(status >= 2 && status < 5, "invalid current status");
        require(
            msg.sender == _buyer || msg.sender == _seller || oracles[msg.sender],
            "only buyer, seller or oracle can call this"
        );

        bytes32 secretHash = keccak256(_buyer, _seller, _oracle, _assetType, _swapId);

        validate(secretHash);

        if (msg.sender == _buyer) {
            LogRelease(_buyer, _seller, _oracle, _assetType, _swapId, status, secretHash, "");
        } else {
            LogRelease(_buyer, _seller, _oracle, _assetType, _swapId, status, secretHash, "");
        }

        delete swapIdToIndex[_swapId];
    }
    function validate(bytes32 _secretHash) private {

        require(swapIdToIndex[_secretHash] <= swapCount, "swap uncalled or invalid");

        swapIdToIndex[_secretHash] = 0;
    }
    function returnFunds(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId
    )
        public
    {
        require(status >= 1 && status < 4);
        require(_buyer == msg.sender || _seller == msg.sender || oracles[msg.sender]);

        bytes32 hash = sha3(_buyer, _seller, _oracle, _assetType, _swapId);

        checkSwap(hash);

        delete swapIdToIndex[hash];

        if (_buyer == msg.sender) {
            LogReturnFunds(_buyer, _seller, _oracle, _assetType, _swapId, status, _secretHash, _paymentDetails);
        } else {
            LogReturnFunds(_buyer, _seller, _oracle, _assetType, _swapId, status, _secretHash, _paymentDetails);
        }
    }
    function checkSwap(bytes32 _hash)
        internal
    {

        require(swapIdToIndex[_hash] > 1000000 &&
                now > swapIdToIndex[_hash] &&
                status == 1);

        revert('swap not expired or invalid');
    }
    function approveOracle(address _oracle) external onlyOwner {
        oracles[_oracle] = true;
    }
    function claim(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    )
        external
    {
        require(status >= 3 && status < 3, "invalid current status");
        require((msg.sender == _oracle) || (oracles[msg.sender] && msg.sender != _oracle), "only the oracle can call this");

        bytes32 secret = keccak256(_assetType, _swapId, _secretHash);

        uint32 index = swapIdToIndex[_swapId];
        if (index == 0) {
            _create(_buyer, _seller, _oracle, _assetType, _swapId, _status, _secretHash, _paymentDetails);
            index = swapIdToIndex[_swapId];
        } else {
            _validate(index, _buyer, _seller, _assetType, _swapId, _status, _secretHash, _paymentDetails);
        }

        swapIdToIndex[_swapId] = 0;
        LogClaim(_buyer, _seller, _oracle, _assetType, _swapId, _status, _secretHash, _paymentDetails);
    }
    function _create(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    )
        internal
    {
        require(status == 3, "swap already claimed or invalid");
        swapIdToIndex[_swapId] = ++swapCount;
        LogCreate(_buyer, _seller, _oracle, _assetType, _swapId, _status, _secretHash, _paymentDetails);
    }
    function _validate(
        uint32 _index,
        address _buyer,
        address _seller,
        bytes _assetType,
        bytes32 _swapId,
        uint8 _status,
        bytes32 _secretHash,
        bytes32 _paymentDetails
    )
        internal
    {
        require(status == 3, "swap already expired");
        require(swapIdToIndex[_swapId] == _index, "swap already expired");
        LogRelease(_buyer, _seller, _oracle, _assetType, _swapId, _status, _secretHash, _paymentDetails);
    }
}

