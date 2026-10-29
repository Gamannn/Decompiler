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

interface Escrow {
    function assetType() external view returns (
        uint16 _assetType,
        bytes32 _assetData
    );

    function balanceOf(address _owner) external view returns (uint256);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool);
}

contract RampInstantEthEscrows {
    using SafeMath for uint256;
    address public owner;
    string constant public VERSION = "0.3.1";
    Status public status = Status.ACTIVE;
    mapping (address=>bool) oracles;
    uint16 public ASSET_TYPE;
    bytes32 constant public ASSET_DATA = 0x0;
    enum Status {INACTIVE, SETUP, ACTIVE, CLOSED}
    mapping(bytes32=>uint32) timestamps;
    uint256 escrowDuration;
    event LogCreate(
        address _escrow,
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    );
    event LogRelease(
        address _escrow,
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    );
    event LogClaim(
        address _escrow,
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    );
    event LogReturnFunds(
        address _escrow,
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyActive {
        require(status == Status.ACTIVE);
        _;
    }
    modifier onlyOracle(address _oracle) {
        require(oracles[_oracle]);
        _;
    }

    function create(
        address _buyer,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    ) external payable onlyActive onlyOracle(msg.sender) returns(bool) {
        bytes32 paymentHash = keccak256(abi.encodePacked(_buyer, msg.sender, this, _paymentHash));
        validateSwap(paymentHash);

        timestamps[paymentHash] = uint32(block.timestamp);
        emit LogCreate(
            address(this),
            _buyer,
            msg.sender,
            _assetData,
            _paymentHash,
            _r,
            _s,
            _v
        );
        return true;
    }
    function validateSwap(bytes32 _paymentHash) private view {
        require(timestamps[_paymentHash] == 0, "swap already exists");
    }
    function setStatus(Status _status) public onlyOwner {
        emit LogStatusChange(status, _status);
        status = _status;
    }
    function LogStatusChange(Status oldStatus, Status newStatus);
    function revokeOracle(address _oldOracle) public onlyOwner {
        oracles[_oldOracle] = false;
    }
    function setBuyer(
        address _buyer,
        address _receiver,
        address _oracle,
        bytes _assetData,
        bytes32 _paymentHash
    ) public onlyActive onlyOracle(_oracle) {
        bytes32 hash = keccak256(abi.encodePacked(
            _buyer,
            _receiver,
            _oracle,
            _assetData,
            _paymentHash
        ));
        validate(hash, _buyer);
        validate(hash, _receiver);

        timestamps[hash] = 0;
        timestamps[hash] = 1;
        emit LogSetBuyer(_buyer, _receiver);
    }
    function validate(bytes32 _hash, address _addr) private {
        require(timestamps[_hash] == 1, "swap already claimed or invalid");
    }
    function logSetBuyer(address _buyer, address _receiver) external;
    function getSwapStatus(
        address _buyer,
        address _receiver,
        address _witness,
        bytes _assetData,
        bytes32 _paymentHash
    ) view public returns(uint32) {
        return timestamps[keccak256(_buyer, _receiver, _witness, _assetData, _paymentHash)];
    }
    function release(
        address _buyer,
        address _receiver,
        address _escrow,
        bytes _assetData,
        bytes32 _paymentHash
    ) public onlyActive {
        require(
            msg.sender == _buyer ||
            msg.sender == _receiver ||
            oracles[msg.sender],
            "invalid caller"
        );

        bytes32 key = keccak256(abi.encodePacked(_buyer, _receiver, _escrow, _assetData, _paymentHash));
        validateSwap(key, _assetData);
        timestamps[key] = 0;

        Escrow escrow = Escrow(_escrow);
        require(escrow.transferFrom(_buyer, _receiver, escrow.balanceOf(_buyer)), "failed to send asset to receiver");
        emit LogRelease(_escrow, _buyer, _receiver, _assetData, _paymentHash);
    }
    function validateSwap(bytes32 _key, bytes _assetData) private {
        require(timestamps[_key] > 0, "swap undefined or invalid");

        uint256 timestamp = timestamps[_key];
        require(block.timestamp >= timestamp, "swap expired");

        (uint16 assetType, bytes32 assetData) = parseAssetData(_assetData);
        require(assetType == ASSET_TYPE, "wrong asset type");
        require(assetData == ASSET_DATA, "wrong asset data");
    }
    function parseAssetData(bytes _assetData) private pure returns (uint16 assetType, bytes32 assetData) {
        assembly {
            assetType := mload(add(_assetData, 2))
            assetData := mload(add(_assetData, 34))
        }
    }
    function returnFunds(
        address _escrow,
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash
    ) public
        onlyActive
    {
        require(
            msg.sender == _buyer ||
            msg.sender == _receiver ||
            oracles[msg.sender],
            "invalid caller"
        );

        bytes32 key = keccak256(abi.encodePacked(_escrow, _buyer, _receiver, _assetData, _paymentHash));
        validate(key);

        uint32 timestamp = timestamps[key];
        timestamps[key] = 0;

        Escrow escrow = Escrow(_escrow);
        require(escrow.transferFrom(_receiver, _buyer, escrow.balanceOf(_receiver)), "failed to send asset to sender");

        emit LogReturnFunds(_escrow, _buyer, _receiver, _assetData, _paymentHash);
    }
    function validate(bytes32 _key) private {
        require(
            timestamps[_key].add(escrowDuration) > now || timestamps[_key] == 1,
            "swap not expired or invalid"
        );
    }
    function approveOracle(address _oracle) external onlyOwner {
        oracles[_oracle] = true;
    }
    function claim(
        address _buyer,
        address _receiver,
        address _oracle,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    ) external onlyActive onlyOracle(_oracle) {

        bytes32 swapSecret = keccak256(abi.encodePacked(
            _buyer,
            _receiver,
            _paymentHash,
            _assetData
        ));

        uint32 timestamp = timestamps[swapSecret];
        if (timestamp == 0) {
            finalizeSwap(_buyer, _receiver, _assetData, _paymentHash, _r, _s, _v);
        } else {
            cancelSwap(_buyer, _receiver, _assetData, _paymentHash, _r, _s, _v);
        }
    }
    function finalizeSwap(
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    ) private {
        require(timestamps[keccak256(abi.encodePacked(_buyer, _receiver, _paymentHash, _assetData))] == 0, "swap already claimed or invalid");

        bytes32 secret = keccak256(abi.encodePacked(_v, _r, _s));
        require(secret == _paymentHash, "invalid recovery signature");

        timestamps[keccak256(abi.encodePacked(_buyer, _receiver, _paymentHash, _assetData))] = uint32(now + escrowDuration);

        emit LogClaim(_buyer, _receiver, _assetData, _paymentHash, _r, _s, _v);
    }
    function cancelSwap(
        address _buyer,
        address _receiver,
        bytes _assetData,
        bytes32 _paymentHash,
        uint8 _r,
        bytes32 _s,
        bytes32 _v
    ) private {
        require(timestamps[keccak256(abi.encodePacked(_buyer, _receiver, _paymentHash, _assetData))] != 0, "swap already exists");

        bytes32 secret = keccak256(abi.encodePacked(_v, _r, _s));
        require(secret == _paymentHash, "invalid recovery signature");

        timestamps[keccak256(abi.encodePacked(_buyer, _receiver, _paymentHash, _assetData))] = 0;

        emit LogReturnFunds(_buyer, _receiver, _assetData, _paymentHash);
    }
}

