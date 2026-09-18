pragma solidity ^0.4.24;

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
    using SafeMath for uint256;
    address public owner;
    uint8 public status;
    mapping (address => bool) private _oracleApproved;
    string public constant VERSION = "0.3.1";
    uint16 public constant ASSET_TYPE = 1;
    mapping (address => bool) private _buyerSet;
    mapping (address => uint32) private _swapId;
    uint256 private _nextSwapId;
    event StatusChanged(uint8 indexed oldStatus, uint8 indexed newStatus);
    event OracleApproved(address indexed oracle);
    event OracleRevoked(address indexed oracle);
    event BuyerSet(address indexed buyer);
    event Claim(
        address indexed seller,
        address indexed buyer,
        address indexed asset,
        bytes data,
        bytes32 salt,
        uint8 assetType,
        bytes32 amount,
        bytes32 nonce
    );
    event Release(
        address indexed seller,
        address indexed buyer,
        address indexed asset,
        bytes data,
        bytes32 salt
    );
    event ReturnFunds(
        address indexed seller,
        address indexed buyer,
        address indexed asset,
        bytes data,
        bytes32 salt
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOracle() {
        require(_oracleApproved[msg.sender]);
        _;
    }
    modifier onlyBuyer() {
        require(_buyerSet[msg.sender]);
        _;
    }

    function setStatus(uint8 newStatus) external onlyOwner {
        emit StatusChanged(status, newStatus);
        status = newStatus;
    }
    function revokeOracle(address oracle) external onlyOwner {
        delete _oracleApproved[oracle];
    }
    function getSwapStatus(
        address seller,
        address buyer,
        address asset,
        bytes data,
        bytes32 salt
    ) public view returns (uint32 swapId) {
        return _swapId[keccak256(seller, buyer, asset, data, salt)];
    }
    function approveOracle(address oracle) external onlyOwner {
        _oracleApproved[oracle] = true;
    }
}

// dropped 4 malformed fragment(s) from the model output
