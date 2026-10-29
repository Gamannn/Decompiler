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

contract Token {

    function totalSupply() public view returns (uint256);

    function balanceOf(address _owner) public view returns (uint256);

    function transfer(address _to, uint256 _value) public returns (bool);

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);

    function approve(address _spender, uint256 _value) public returns (bool);

    function allowance(address _owner, address _spender) public view returns (uint256);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);

    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    uint public decimals;
    string public name;
}

interface Escrow {
    function escrowBalanceOf(address _owner) external view returns (uint256 balance);
    function withdrawFor(address _to, uint256 _value) external;
}

contract RampInstantEscrows {
    using SafeMath for uint256;
    address public owner;
    Status public status = Status.ACTIVE;
    mapping (address => bool) oracles;
    uint16 public ASSET_TYPE;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256[3] constant CURVE_BASIS_POINTS = [
        100,
        1000,
        10000
    ];
    string public constant VERSION = "0.3.1";
    enum Status { ACTIVE, EMERGENCY, CLOSED }
    mapping (bytes32 => uint32) private swapExpiryTimes;
    uint256 private swapCount;
    mapping (bytes32 => address) private buyers;
    uint256 private buyerCount;
    event StatusChanged(Status _newStatus, uint256 _timestamp);
    event SwapCreated(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash,
        bytes32 _swapSecretHash,
        uint8 _curveType,
        uint256 _amount,
        uint256 _expiryTime,
        uint256 _timestamp
    );
    event SwapReleased(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash,
        bytes32 _swapSecretHash,
        uint8 _curveType,
        uint256 _amount,
        uint256 _timestamp
    );
    event SwapClaimed(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash,
        bytes32 _swapSecretHash,
        uint8 _curveType,
        uint256 _amount,
        uint256 _timestamp
    );
    event SwapReturned(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash,
        bytes32 _swapSecretHash,
        uint8 _curveType,
        uint256 _amount,
        uint256 _timestamp
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier oracleOnly() {
        require(oracles[msg.sender]);
        _;
    }

    function create(
        address _tokenAddress,
        bytes _assetData,
        bytes32 _paymentDetailsHash,
        uint8 _curveType,
        bytes32 _swapSecretHash,
        bytes32 _expiry
    ) public payable returns (bool success) {
        require(status == Status.ACTIVE, "invalid contract status");
        require(oracles[msg.sender], "invalid oracle address");

        bytes32 swapId = keccak256(_assetData, _paymentDetailsHash, _tokenAddress, _expiry);
        require(swapExpiryTimes[swapId] == 0, "invalid swap origin address");

        validateAssetType(_assetData, ASSET_TYPE);

        require(msg.sender == tx.origin, "invalid ether sender");
        require(msg.value == getSwapValue(_assetData), "invalid ether amount sent");

        swapExpiryTimes[swapId] = 1;
        buyers[swapId] = msg.sender;
        incrementSwapCount();

        return true;
    }
    function validateAssetType(bytes _assetData, uint16 _assetType) internal view {
        uint16 assetType;

        assembly {
            assetType := mload(add(_assetData, 20))
        }

        require(assetType == _assetType, "invalid asset type");
    }
    function incrementSwapCount() internal {
        swapCount = swapCount.add(1);
    }
    function getSwapValue(bytes memory _assetData) internal view returns (uint256 value) {
        assembly {
            value := mload(add(_assetData, 22))
        }
    }
    function setStatus(Status _newStatus) public onlyOwner {
        emit StatusChanged(_newStatus, now);
        status = _newStatus;
    }
    function revokeOracle(address _oldOracle) external onlyOwner {
        delete oracles[_oldOracle];
    }
    function setBuyer(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash
    ) public {
        require(status == Status.ACTIVE, "invalid current status");
        require(msg.sender == _buyer, "only the sender can call this");

        bytes32 swapId = keccak256(abi.encodePacked(_escrowContract, _buyer, _tokenAddress, _assetData, _paymentDetailsHash));
        address previousBuyer = buyers[swapId];
        require(previousBuyer != _buyer, "swamp already claimed or invalid");

        buyers[swapId] = _buyer;
        swapExpiryTimes[swapId] = 1;
        emit SwapCreated(
            _tokenAddress,
            _escrowContract,
            _buyer,
            _assetData,
            _paymentDetailsHash,
            keccak256(abi.encodePacked(_paymentDetailsHash, _buyer)),
            0,
            0,
            0,
            block.timestamp
        );
    }
    function getSwapStatus(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash
    ) view public returns (
        uint32 expiryTimeSecondsSinceEpoch
    ) {
        bytes32 swapId = getSwapId(
            _tokenAddress,
            _escrowContract,
            _buyer,
            _assetData,
            _paymentDetailsHash
        );
        return swapExpiryTimes[swapId];
    }
    function getSwapId(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash
    ) view internal returns (bytes32) {
        return keccak256(
            abi.encodePacked(
                _tokenAddress,
                _escrowContract,
                _buyer,
                _assetData,
                _paymentDetailsHash
            )
        );
    }
    function release(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash
    ) public {
        uint256 amount = getSwapStatus(_tokenAddress, _escrowContract, _buyer, _assetData, _paymentDetailsHash);

        validateRelease(amount, _escrowContract, _buyer);

        if (msg.sender == _buyer) {
            emit SwapReleased(
                _tokenAddress,
                _escrowContract,
                _buyer,
                _assetData,
                _paymentDetailsHash,
                swapExpiryTimes[_paymentDetailsHash],
                ASSET_TYPE,
                amount,
                now
            );
        } else {
            emit SwapReleased(
                _tokenAddress,
                _escrowContract,
                _buyer,
                _assetData,
                _paymentDetailsHash,
                swapExpiryTimes[_paymentDetailsHash],
                ASSET_TYPE,
                amount,
                now
            );
        }
    }
    function validateRelease(uint256 _amount, address _escrowContract, address _buyer) private {
        require(status >= Status.ACTIVE && status < Status.CLOSED, "invalid contract status");

        require(
            msg.sender == _buyer ||
            msg.sender == _escrowContract ||
            oracles[msg.sender]
        , "only the buyer, escrow contract or an oracle can release funds");

        require(Escrow(_escrowContract).escrowBalanceOf(_buyer) >= _amount, "insufficient funds on escrow");
    }
    function returnFunds(
        address _tokenAddress,
        address _escrowContract,
        address _buyer,
        bytes _assetData,
        bytes32 _paymentDetailsHash
    ) public {
        uint256 amount;
        uint256 expiryTime;
        address escrowContract;
        (escrowContract, , amount, expiryTime) = getSwapStatus(
            _tokenAddress,
            _escrowContract,
            _buyer,
            _assetData,
            _paymentDetailsHash
        );

        require(status != Status.CLOSED && status != Status.EMERGENCY);

        require(
            msg.sender == _buyer ||
            msg.sender == escrowContract ||
            oracles[msg.sender]
        );

        bytes32 swapSecretHash = keccak256(_assetData, _paymentDetailsHash, _buyer, expiryTime);

        validateSwap(swapSecretHash, expiryTime);

        if (msg.sender == _buyer) {
            emit SwapReturned(_tokenAddress, escrowContract, _buyer, _assetData, _paymentDetailsHash, swapSecretHash, ASSET_TYPE, amount, now);
        } else {
            emit SwapReturned(_tokenAddress, escrowContract, _buyer, _assetData, _paymentDetailsHash, swapSecretHash, ASSET_TYPE, amount, now);
        }

        transferFunds(_tokenAddress, amount);
    }
    function validateSwap(bytes32 _swapSecretHash, uint256 _expiryTime) private {
        require(
            swapExpiryTimes[_swapSecretHash] > _expiryTime &&
            swapExpiryTimes[_swapSecretHash] > block.timestamp &&
            swapExpiryTimes[_swapSecretHash] == 1
        );
    }
    function transferFunds(address _tokenAddress, uint256 _amount) private {
        require(Escrow(_tokenAddress).withdraw(_tokenAddress, _amount));
    }
    function approveOracle(address _oracle) external onlyOwner {
        oracles[_oracle] = true;
    }
}

// dropped 1 malformed fragment(s) from the model output
