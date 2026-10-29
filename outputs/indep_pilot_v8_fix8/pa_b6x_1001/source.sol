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

library SafeERC20 {
    using SafeMath for uint256;

    function safeTransfer(ERC20Basic token, address to, uint256 value) internal {
        require(token.transfer(to, value));
    }

    function safeTransferFrom(
        ERC20 token,
        address from,
        address to,
        uint256 value
    )
        internal
    {
        require(token.transferFrom(from, to, value));
    }

    function safeApprove(ERC20 token, address spender, uint256 value) internal {
        require((value == 0) || (token.allowance(msg.sender, spender) == 0));
        require(token.approve(spender, value));
    }
}

library Ownable {
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }

    function transferOwnership(address _newOwner) public onlyOwner {
        _transferOwnership(_newOwner);
    }

    function _transferOwnership(address _newOwner) internal {
        require(_newOwner != address(0));
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }

    modifier onlyOwner() {
        require(isOwner());
        _;
    }

    function isOwner() public view returns(bool) {
        return msg.sender == owner;
    }

    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    address private owner;
}

contract Delegate {
    using SafeERC20 for ERC20;
    using SafeMath for uint256;

    address public owner;
    address public delegate;
    address public tokenRegistryAddress;
    address public ringhashRegistryAddress;
    address public lrcTokenAddress;
    uint256 public constant ENTERED_MASK = 0x8000000000000000;
    uint256 public constant FEE_SELECT_LRC = 0x0;
    uint256 public constant FEE_SELECT_MARGIN_SPLIT = 0x1;
    uint256 public constant FEE_SELECT_MAX_VALUE = 0x1;
    uint256 public maxRingSize = 100;
    uint256 public ringIndex = 0;
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);

    function transferFrom(address from, address to, uint256 value) public returns (bool);

    function approve(address spender, uint256 value) public returns (bool);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenRegistry is Ownable {
    address private owner;
    using SafeERC20 for ERC20;
    using SafeMath for uint256;

    mapping (address => bool) public tokens;

    event TokenRegistered(
        address _token
    );

    event TokenUnregistered(
        address _token
    );

    modifier onlyValidToken(address _token) {
        require(tokens[_token], "Invalid token");
        _;
    }

    modifier onlyOwnerOrWhitelistedToken(address _token) {
        require(msg.sender == owner || tokens[_token], "Only owner or whitelisted token can perform this action");
        _;
    }

    function registerToken(
        address _token
    ) external onlyOwner {
        require(!tokens[_token], "Token already registered");

        tokens[_token] = true;

        emit TokenRegistered(_token);
    }

    function unregisterToken(
        address _token
    ) external onlyOwner {
        require(tokens[_token], "Token not registered");

        delete tokens[_token];

        emit TokenUnregistered(_token);
    }
}

contract RingHashRegistry is Ownable {
    uint256 public Order;
    using SafeERC20 for ERC20;
    using SafeMath for uint256;
    struct RingData {
        uint256 index;
        uint256 size;
        uint256 fee;
        uint256 timestamp;
        bool valid;
    }
    mapping (address => mapping (address => RingData)) public rings;
    event RingAdded(
        address _token,
        address _owner,
        uint256 _index,
        uint256 _size,
        uint256 _fee,
        uint256 _timestamp
    );
    event RingRemoved(
        address _token,
        address _owner,
        uint256 _index
    );
    modifier onlyValidRing(address _token, address _owner, uint256 _index) {
        require(rings[_token][_owner].valid, "Invalid ring");
        _;
    }

    function addRing(
        address _token,
        address _owner,
        uint256 _size,
        uint256 _fee,
        uint256 _timestamp
    ) external onlyOwner {
        require(_size > 0, "Size must be greater than zero");

        uint256 newIndex = rings[_token][_owner].index.add(1);
        uint256 newTimestamp = _timestamp;

        if (_timestamp < rings[_token][_owner].timestamp) {
            newTimestamp = rings[_token][_owner].timestamp;
        }

        rings[_token][_owner] = RingData(newIndex, _size, _fee, newTimestamp, true);

        emit RingAdded(_token, _owner, newIndex, _size, _fee, newTimestamp);
    }
    function removeRing(
        address _token,
        address _owner,
        uint256 _index
    ) external onlyOwner {
        delete rings[_token][_owner];

        emit RingRemoved(_token, _owner, _index);
    }
    function MARGIN_SPLIT_PERCENTAGE_BASE()
        public
        pure
        returns (uint8)
    {
        return 100;
    }
    function cancelOrder(
        address[3] _addresses,
        uint256[7] _values,
        bool _isBuy,
        uint8 _feeSelect,
        uint8 _feeValue,
        bytes32 _nonce,
        bytes32 _vrfProof
    ) external payable {
        require(_values[0] > 0, "Amount must be greater than zero");

        Order memory order = Order({
            addresses: _addresses,
            values: _values,
            isBuy: _isBuy,
            feeSelect: _feeSelect,
            feeValue: _feeValue,
            nonce: _nonce,
            vrfProof: _vrfProof
        });

        validateOrder(order);

        uint256 orderId = getOrderId(order);

        orders[orderId] = OrderCancelled();

        emit OrderCancelled(orderId);
    }
    function validateOrder(Order memory _order) internal view {
        require(tx.origin == _order.addresses[0], "Sender mismatch");

        require(checkSignature(_order));

        require(cancelledOrFilled(getOrderId(_order)), "Order has not been filled or cancelled");
    }
    function getOrderId(Order memory _order) internal pure returns (uint256) {
        return uint256(keccak256(abi.encodePacked(
            address(this),
            _order.addresses[0],
            _order.addresses[1],
            _order.addresses[2],
            _order.values[0],
            _order.values[1],
            _order.values[2],
            _order.values[3],
            _order.values[4],
            _order.values[5],
            _order.values[6],
            _order.isBuy,
            _order.feeSelect,
            _order.nonce,
            _order.vrfProof,
            _order.isBuy ? true : false,
            _order.feeSelect,
            _order.feeValue
        )));
    }
    function checkSignature(Order memory _order) internal view returns (bool) {
        return ecrecover(
            keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", getOrderId(_order))),
            _order.vrfProof[0],
            _order.vrfProof[1],
            _order.vrfProof[2]
        ) == _order.addresses[0];
    }
    function RATE_RATIO_SCALE()
        public
        pure
        returns (uint256)
    {
        return 10000;
    }
    function cancelledOrFilled(
        bytes32 _orderHash
    )
        public
        view
        returns (bool)
    {
        return cancelledOrFilledMap[_orderHash];
    }
    function delegateAddress()
        public
        view
        returns (address)
    {
        return delegate;
    }
}


// dropped 2 malformed fragment(s) from the model output
