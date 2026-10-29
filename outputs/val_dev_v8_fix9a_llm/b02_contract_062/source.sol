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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Swap {
    using SafeMath for uint256;
    address public owner;
    string constant public VERSION = "0.3.1";
    Status public status = Status.ACTIVE;
    mapping (address => bool) private oracles;
    AssetType public ASSET_TYPE;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 constant MIN_TIMESTAMP = 1000000000;
    uint256 constant MAX_AMOUNT = 2**256 - 1;
    uint256 constant MAX_PRICE = 2**256 - 1;
    uint256 constant MAX_EXPIRY_TIME = 2**32 - 1;
    uint256 constant MAX_SWAP_ID = 2**256 - 1;
    uint256 constant MAX_BUYER_FEE = 2**256 - 1;
    uint256 constant MAX_SELLER_FEE = 2**256 - 1;
    uint256 constant MAX_ORACLE_FEE = 2**256 - 1;
    uint256 constant MAX_ASSET_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SIGNATURE_LENGTH = 2**256 - 1;
    uint256 constant MAX_RETURN_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_RELEASE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_CLAIM_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_RECLAIM_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;
    uint256 constant MAX_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_ID_AND_SWAP_STATUS_AND_SWAP_STATUS_CHANGE_DATA_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_AND_SWAP_STATUS_CHANGE_DATA_LENGTH_WITH_STATUS_AND_SWAP_STATUS_CHANGE_DATA_LENGTH = 2**256 - 1;

    function validateAsset(bytes32 _assetHash, uint8 _assetType) private {
        require(_assetType == uint8(ASSET_TYPE), "invalid asset type");

        address tokenAddress = parseTokenAddress(_assetHash);
        require(tokenAddress != address(0), "token address cannot be zero");

        ERC20Basic tokenContract = ERC20Basic(tokenAddress);
        require(tokenContract.balanceOf(this) > 0, "token contract has no tokens");

        uint256 decimals = parseDecimals(_assetHash);
        require(decimals > 0, "decimals must be greater than zero");
    }
    function parseAmount(bytes32 _data) private pure returns (uint256) {
        return uint256(_data & 0x000000000000000000000000ffffffffffffffffffffffffffffffffffffffffffffffff);
    }
    function parseUint32(bytes32 _data) private pure returns (uint32) {
        return uint32(_data >> 224);
    }
    function getPriceInEth(bytes32 _price) private pure returns (uint256) {
        return uint256(_price & 0x000000000000000000000000ffffffffffffffffffffffffffffffffffffffffffffffff);
    }
    function calculateFee(uint256 _amount, uint256 _ethValue) private pure returns (uint256) {
        return _amount.mul(_ethValue).div(MAX_PRICE);
    }
    function calculateBuyerFee(uint256 _amount, uint256 _ethValue) private pure returns (uint256) {
        return _amount.mul(_ethValue).mul(parseBuyerFee()) .div(MAX_PRICE).div(100);
    }
    function calculateSellerFee(uint256 _amount, uint256 _ethValue) private pure returns (uint256) {
        return _amount.mul(_ethValue).mul(parseSellerFee()) .div(MAX_PRICE).div(100);
    }
    function setStatus(Status _status) external {
        require(msg.sender == owner, "only the owner can call this");
        emit StatusChange(status, _status);
        status = _status;
    }
    function revokeOracle(address _oracle) external {
        require(msg.sender == owner, "only the owner can call this");
        delete oracles[_oracle];
    }
    function setBuyer(
        address _buyer,
        address _assetContract,
        address _escrow,
        bytes _assetData,
        bytes32 _swapId
    )
        external
    {
        require(status >= Status.INITIALISED, "invalid contract status");
        require(msg.sender == _seller, "only the seller can call this");

        bytes32 swapHash = keccak256(abi.encode(_buyer, _assetContract, _escrow, _assetData, _swapId));

        address buyer;
        address assetContract;
        address escrow;
        bytes memory assetData;

        (buyer, assetContract, escrow, assetData) = parseSwapDetails(swapHash);

        validateSwap(buyer, assetContract, escrow, assetData);

        delete swaps[swapHash];
        swaps[swapHash] = true;

        emit SwapSetBuyerEvent(buyer, assetContract, escrow, assetData, swapHash);
    }
    function parseSwapDetails(bytes32 _swapHash)
        internal
        view
        returns (address buyer, address assetContract, address escrow, bytes memory assetData)
    {

        assembly {
            let ptr := mload(0x40)

            mstore(ptr, 0x20)
            mstore(add(ptr, 0x20), _swapHash)
            swapHash := mload(ptr)
        }

        (buyer, assetContract, escrow, assetData) = abi.decode(swaps[swapHash], (address, address, address, bytes));
    }
    function validateSwap(
        address _buyer,
        address _assetContract,
        address _escrow,
        bytes _assetData
    )
        internal
        view
    {
        require(_buyer != address(0), "buyer cannot be zero address");
        require(_assetContract != address(0), "asset contract cannot be zero address");
        require(_escrow != address(0), "escrow cannot be zero address");
        require(_assetData.length > 0, "asset data cannot be empty");
    }
    function emitSwapSetBuyerEvent(
        address _buyer,
        address _assetContract,
        address _escrow,
        bytes _assetData,
        bytes32 _swapHash
    )
        internal
    {
        emit SwapSetBuyerEvent(_buyer, _assetContract, _escrow, _assetData, _swapHash);
    }
    function getSwapStatus(
        address _assetContract,
        address _buyer,
        address _seller,
        bytes _assetData,
        bytes32 _swapId
    )
        external
        view
        returns (uint32)
    {
        return swapStatus(_assetContract, _buyer, _seller, _assetData, _swapId);
    }
    function swapStatus(
        address _assetContract,
        address _buyer,
        address _seller,
        bytes _assetData,
        bytes32 _swapId
    )
        internal
        pure
        returns (uint32)
    {
        return uint32(keccak256(abi.encodePacked(
            _assetContract,
            _buyer,
            _seller,
            _assetData,
            _swapId
        )));
    }
    function release(
        address _buyer,
        address _assetContract,
        address _oracle,
        bytes _releaseData,
        bytes32 _swapId
    )
        external
    {
        require(status >= Status.INITIALISED && status < Status.EXECUTED, "invalid current status");
        require(msg.sender == _buyer || msg.sender == _oracle || oracles[msg.sender], "only buyer, oracle or approved can call this");

        address seller = address(bytes20(_releaseData[0:20]));
        address assetProxy = address(bytes20(_releaseData[20:40]));

        _validateSwap(_swapId, _buyer, _assetContract, seller, assetProxy);

        uint256 amount = _getAmount(_releaseData);
        _transferFunds(assetProxy, seller, amount);

        delete swapStatuses[_swapId];

        if (msg.sender == _buyer) {
            emit Released(_swapId);
        } else {
            emit ReleasedByOracle(_swapId);
        }
    }
    function _validateSwap(
        bytes32 _swapId,
        address _buyer,
        address _assetContract,
        address _seller,
        address _assetProxy
    )
        internal
    {

        require(swapStatuses[_swapId].status != SwapStatus.INVALID, "swap unclaimed or invalid");

        require(swapStatuses[_swapId].buyer == _buyer, "buyer mismatch");
        require(swapStatuses[_swapId].assetContract == _assetContract, "asset contract mismatch");
        require(swapStatuses[_swapId].seller == _seller, "seller mismatch");
        require(swapStatuses[_swapId].assetProxy == _assetProxy, "asset proxy mismatch");
    }
    function _getAmount(bytes memory _data)
        internal
        pure
        returns (uint256)
    {
        return uint256(_getDataOrRevert(_data, 42, 34));
    }
    function _transferFunds(address _assetProxy, address _to, uint256 _amount)
        internal
    {
        require(ERC20AssetProxy.at(_assetProxy).doTransferFrom(_to, _amount), "failed to send asset to receiver");
    }
    function returnFunds(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _swapId
    )
        external
    {
        require(status >= Status.INITIATED, "invalid contract status");
        require(msg.sender == _buyer || msg.sender == _seller || oracles[msg.sender], "only buyer, seller or oracle can call this");

        address swapContract = getSwapAddress(_buyer, _seller, _oracle, _swapId);

        checkSwapStatus(swapContract);

        transferFrom(_buyer, swapContract, _assetData);

        delete swapStatuses[swapContract];

        if (msg.sender == _buyer) {
            emit BuyerReturnedFunds(swapContract);
        } else {
            emit SellerReturnedFunds(swapContract);
        }
    }
    function getSwapAddress(
        address _buyer,
        address _seller,
        address _oracle,
        bytes32 _swapId
    )
        internal
        pure
        returns (address)
    {
        return address(keccak256(abi.encodePacked(
            "\x19\x01",
            "\x20",
            _buyer,
            _seller,
            _oracle,
            _swapId
        )));
    }
    function checkSwapStatus(address _swapContract)
        internal
        view
    {

        require(getSwapStatus(_swapContract) != Swap.Status.EXPIRED && getSwapStatus(_swapContract) != Swap.Status.RELEASED && getSwapStatus(_swapContract) != Swap.Status.CLAIMED, "swap not expired or invalid");
    }
    function transferFrom(address _from, address _to, bytes _assetData)
        internal
        returns (bool)
    {
        require(assetTransferProxy.transferFrom.value(0)(this, _from, _to, _assetData), "failed to send asset to sender");
        return true;
    }
    function approveOracle(Oracle _oracle) external {
        require(msg.sender == owner, "only the owner can call this");
        oracles[_oracle] = true;
    }
    function getSwapExpiryTime(bytes memory _assetData) internal pure returns (uint32) {
        return uint32(_assetData.length >= 34 ? uint256(_assetData[33]) : 0);
    }
    function getBuyerFee(bytes memory _assetData) internal pure returns (uint32) {
        return uint32(_assetData.length >= 38 ? uint256(_assetData[37]) : 0);
    }
    function getSellerFee(bytes memory _assetData) internal pure returns (uint32) {
        return uint32(_assetData.length >= 42 ? uint256(_assetData[41]) : 0);
    }
    function getOracleFee(bytes memory _assetData) internal pure returns (uint32) {
        return uint32(_assetData.length >= 46 ? uint256(_assetData[45]) : 0);
    }
    function getSwapAmount(bytes memory _assetData) internal pure returns (uint32) {
        return uint32(_assetData.length >= 50 ? uint256(_assetData[49]) : 0);
    }
    function checkSwapStatus(
        address _oracle,
        address _buyer,
        address _seller,
        bytes _assetData,
        bytes32 _swapId,
        uint32 _currentSwapStatus
    )
        internal
    {

        require(_currentSwapStatus != 0, "swapp ally claimed or invalid");

        require(_currentSwapStatus == 1, "swapp ally exists");

        revert("swapp ally exists");
    }
    function setSwapStatus(
        address _oracle,
        address _buyer,
        address _seller,
        bytes _assetData,
        bytes32 _swapId,
        uint32 _amountToRelease
    )
        internal
    {
        require(getSwapStatus(_oracle, _buyer, _seller, _assetData, _swapId) == 0, "swapp ally already claimed or invalid");

        require(_amountToRelease > 0, "swapp ally exists");

        _setSwapStatus(_oracle, _buyer, _seller, _assetData, _swapId, _amountToRelease);
    }
}


// dropped 4 malformed fragment(s) from the model output
