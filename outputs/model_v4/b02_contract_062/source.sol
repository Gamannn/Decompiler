pragma solidity ^0.4.18;

contract Swap {
    address public owner;
    Status public status = Status.ACTIVE;
    mapping (address => bool) oracles;
    string public constant VERSION = "0.3.1";
    uint16 public constant ASSET_TYPE = 0;
    enum Status { ACTIVE, PAUSED, ENDED }
    mapping (bytes32 => uint32) swapExpiryTime;
    uint256 swapCount;
    uint256 swapAmount;
    event LogCreate(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetHash,
        bytes32 _swapSecret,
        uint8 _assetType,
        uint256 _amount,
        uint256 _expiry
    );
    event LogRelease(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetHash,
        bytes32 _swapSecret,
        uint8 _assetType,
        uint256 _amount
    );
    event LogClaim(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetHash,
        bytes32 _swapSecret,
        uint8 _assetType,
        uint256 _amount
    );
    event LogReturnFunds(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetHash,
        uint8 _assetType,
        uint256 _amount
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOracle() {
        require(oracles[msg.sender]);
        _;
    }
    modifier onlyActive() {
        require(status == Status.ACTIVE);
        _;
    }

    function setStatus(Status _status) public onlyOwner {
        emit LogSetStatus(status, _status);
        status = _status;
    }
    function revokeOracle(address _oldOracle) public onlyOwner {
        delete oracles[_oldOracle];
    }
    function getSwapStatus(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetHash,
        bytes32 _swapSecret
    ) view public returns (uint32) {
        bytes32 swapId = generateSwapId(_buyer, _seller, _oracle, _assetHash, _swapSecret);
        return swapExpiryTime[swapId];
    }
    function generateSwapId(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetHash,
        bytes32 _swapSecret
    ) pure internal returns(bytes32) {
        return keccak256(abi.encodePacked(_buyer, _seller, _oracle, _assetHash, _swapSecret));
    }
    function approveOracle(address _oracle) external onlyOwner {
        oracles[_oracle] = true;
    }
}

// dropped 4 malformed fragment(s) from the model output
