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

contract Swap {
    using SafeMath for uint256;
    address public owner;
    string constant public VERSION = "0.3.1";
    Status public status = Status.INITIAL;
    mapping (address => bool) private _oracles;
    AssetType public ASSET_TYPE;
    uint256 private _amount;
    uint256 private _value;
    mapping (bytes32 => uint32) private _swapIdToIndex;
    uint256 private _nextSwapId;
    event LogCreate(
        address indexed buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId,
        uint8 assetType,
        bytes32 secretHash,
        uint256 value
    );
    event LogClaim(
        address indexed buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId,
        uint8 assetType,
        bytes32 secret,
        bytes32 secretHash,
        uint256 value
    );
    event LogRelease(
        address indexed buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId,
        uint8 assetType,
        bytes32 secret,
        bytes32 secretHash,
        uint256 value
    );
    event LogReturnFunds(
        address indexed buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId,
        uint8 assetType,
        bytes32 secretHash,
        uint256 value
    );
    event LogRevokeOracle(
        address oracle
    );
    event LogApproveOracle(
        address oracle
    );
    enum Status { INITIAL, ACTIVE, CLOSED }
    enum AssetType { ERC20, ETH }

    function setStatus(Status newStatus) external {
        require(msg.sender == owner, "only the owner can call this");
        emit LogSetStatus(status, newStatus);
        status = newStatus;
    }
    function revokeOracle(address oracle) external {
        require(msg.sender == owner, "only the owner can call this");
        delete _oracles[oracle];
    }
    function getSwapStatus(
        address buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId
    )
        public
        view
        returns (Status)
    {
        return Status(_swapIdToIndex[getSwapId(buyer, oracle, receiver, data, swapId)]);
    }
    function getSwapId(
        address buyer,
        address oracle,
        address receiver,
        bytes data,
        bytes32 swapId
    )
        internal
        pure
        returns (bytes32)
    {
        return keccak256(abi.encodePacked(buyer, oracle, receiver, data, swapId));
    }
    function approveOracle(address oracle) external {
        require(msg.sender == owner, "only the owner can call this");
        _oracles[oracle] = true;
    }
    function claim(
        address _buyer,
        address _oracle,
        address _receiver,
        bytes _data,
        bytes32 _swapId,
        uint8 _assetType,
        bytes32 _secretHash,
        bytes32 _secret
    ) external {

        require(status != Status.INITIAL, "invalid current status");
        require(msg.sender == _oracle || msg.sender == _buyer, "only the oracle can claim this swap");

        bytes32 swapId = keccak256(_data);

        require(swapId == _swapId, "invalid swap id");

        uint256 amount = _value.mul(1 ether).div(1 ether);

        emit LogClaim(
            _buyer,
            _oracle,
            _receiver,
            _data,
            _swapId,
            _assetType,
            _secret,
            _secretHash,
            amount
        );

        if (_assetType == uint8(AssetType.ETH)) {
            _receiver.transfer(amount);
        } else if (_assetType == uint8(AssetType.ERC20)) {
            ERC20 token = ERC20(_receiver);
            token.transfer(_buyer, amount);
        }
    }
}

// dropped 4 malformed fragment(s) from the model output
