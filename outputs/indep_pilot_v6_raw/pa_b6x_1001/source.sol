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

contract RingHashRegistryInterface {
    function getRingHashesByOwner(address _owner) external view returns (bytes32[] memory);
    function getRingHashOwners(bytes32 _ringHash) external view returns (address[] memory);
    function getRingHashesByDelegate(address _delegate) external view returns (bytes32[] memory);
    function getDelegateForRingHash(bytes32 _ringHash) external view returns (address);
    function getRingHashFeeSelect(bytes32 _ringHash) external view returns (uint8);
    function getRingHashMaxValue(bytes32 _ringHash) external view returns (uint256);
    function getRingHashMarginSplitPercentage(bytes32 _ringHash) external view returns (uint8);
    function getRingHashCutoff(bytes32 _ringHash) external view returns (uint256);
    function getRingHashRateRatioScale(bytes32 _ringHash) external view returns (uint256);
    function getRingHashRateRatioThreshold(bytes32 _ringHash) external view returns (uint256);

    function setRingHashFeeSelect(bytes32 _ringHash, uint8 _feeSelect) external;
    function setRingHashMaxValue(bytes32 _ringHash, uint256 _maxValue) external;
    function setRingHashMarginSplitPercentage(bytes32 _ringHash, uint8 _marginSplitPercentage) external;
    function setRingHashCutoff(bytes32 _ringHash, uint256 _cutoff) external;
    function setRingHashRateRatioScale(bytes32 _ringHash, uint256 _rateRatioScale) external;
    function setRingHashRateRatioThreshold(bytes32 _ringHash, uint256 _rateRatioThreshold) external;
}

contract TokenRegistryInterface {
    function getERC20Address(address _tokenContract) external view returns (address);
    function getERC20Name(address _tokenContract) external view returns (string memory);
    function getERC20Symbol(address _tokenContract) external view returns (string memory);
    function getERC20Decimals(address _tokenContract) external view returns (uint8);
    function getERC20TotalSupply(address _tokenContract) external view returns (uint256);
    function getERC20BalanceOf(address _tokenContract, address _account) external view returns (uint256);
    function getERC20Allowance(address _tokenContract, address _owner, address _spender) external view returns (uint256);
    function getERC20Approve(address _tokenContract, address _spender, uint256 _value) external;
    function getERC20Transfer(address _tokenContract, address _to, uint256 _value) external;
    function getERC20TransferFrom(address _tokenContract, address _from, address _to, uint256 _value) external;
}

contract Delegate {
    using SafeMath for uint256;
    address public owner;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    constructor () public {
        owner = msg.sender;
    }
}

contract Order {
    enum FeeSelect {LRC, MarginSplit}
    enum Status {Active, Cancelled, Filled}
    struct Data {
        address maker;
        address taker;
        address erc20Maker;
        address erc20Taker;
        uint256 amountMaker;
        uint256 amountTaker;
        uint256 feeAmount;
        FeeSelect feeSelect;
        Status status;
        uint8 v;
        bytes32 r;
        bytes32 s;
    }
    mapping(bytes32 => bool) public cancelledOrFilled;
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract CVSRingExchange {
    using SafeMath for uint256;
    address public constant LRC_TOKEN_ADDRESS = 0x85dFba2B997E1cA337613F5c137Bc737B02edd37;
    address public constant TOKEN_REGISTRY_ADDRESS = 0x14000000000000000000000000000000000000000;
    address public constant RINGHASH_REGISTRY_ADDRESS = 0x15000000000000000000000000000000000000000;
    address public constant DELEGATE_ADDRESS = 0x16000000000000000000000000000000000000000;
    ERC20 private constant LRC_TOKEN_CONTRACT =
    ERC20(0x85dFba2B997E1cA337613F5c137Bc737B02edd37);
    TokenRegistryInterface private constant TOKEN_REGISTRY_CONTRACT =
    TokenRegistryInterface(0x14000000000000000000000000000000000000000);
    RingHashRegistryInterface private constant RINGHASH_REGISTRY_CONTRACT =
    RingHashRegistryInterface(0x15000000000000000000000000000000000000000);
    Delegate private constant DELEGATE_CONTRACT =
    Delegate(0x16000000000000000000000000000000000000000);
    address public lrcTokenAddress = LRC_TOKEN_ADDRESS;
    struct Order {
        address maker;
        address taker;
        address tokenContract;
        uint256 amount;
        uint256 price;
        uint256 expirationTimeSeconds;
        uint256 salt;
        bool isBuy;
        uint8 feeSelect;
        uint8 marginSplitPercentage;
    }
    struct OrderParameters {
        address maker;
        address taker;
        address tokenContract;
        uint256 amount;
        uint256 price;
        uint256 expirationTimeSeconds;
        uint256 salt;
        bool isBuy;
        uint8 feeSelect;
        uint8 marginSplitPercentage;
    }
    struct VRS {
        uint8 v;
        bytes32 r;
        bytes32 s;
    }
    mapping (address => uint256) public amounts;
    mapping (address => uint256) public balances;
    event CancelledOrder(address indexed tokenContract, uint256 amount, uint8 feeSelect, uint256 price);

    function MARGIN_SPLIT_PERCENTAGE_BASE() public pure returns (uint8) {
        return 100;
    }
    function ringIndex() public view returns (uint256) {
        return ringIndex_;
    }
    function cancelOrder(
        address[3] _order,
        uint256[7] _params,
        bool _isBuy,
        uint8 _feeSelect,
        uint8 _marginSplitPercentage,
        bytes32 _signature,
        bytes32 _vrs
    ) external payable {
        require(_params[0] > 0);
        Order memory order = Order({
            maker: _order[0],
            taker: _order[1],
            tokenContract: _order[2],
            amount: _params[0],
            price: _params[1],
            expirationTimeSeconds: _params[2],
            salt: _params[3],
            isBuy: _isBuy,
            feeSelect: _feeSelect,
            marginSplitPercentage: _marginSplitPercentage
        });
        require(order.maker == msg.sender);
        OrderParameters memory orderParams = getOrderParameters(order);
        validateOrder(orderParams, _signature, _vrs);
        uint256 newAmount = order.amount.add(order.amount.mul(order.price).div(RATE_RATIO_SCALE));
        amounts[order.tokenContract] = amounts[order.tokenContract].add(newAmount);
        emit CancelledOrder(order.tokenContract, newAmount, order.feeSelect, order.price);
    }
    function getOrderParameters(Order memory _order) internal pure returns (OrderParameters memory) {
        return OrderParameters({
            maker: _order.maker,
            taker: _order.taker,
            tokenContract: _order.tokenContract,
            amount: _order.amount,
            price: _order.price,
            expirationTimeSeconds: _order.expirationTimeSeconds,
            salt: _order.salt,
            isBuy: _order.isBuy,
            feeSelect: _order.feeSelect,
            marginSplitPercentage: _order.marginSplitPercentage
        });
    }
    function validateOrder(OrderParameters memory _orderParams, bytes32 _signature, bytes32 _vrs) internal pure {
        bytes32 hash = keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", _orderParams));

        require(ecrecover(hash, _vrs.v, _vrs.r, _vrs.s) == _orderParams.maker);
    }
    function RATE_RATIO_SCALE() public pure returns (uint256) {
        return 10000;
    }
    function cancelledOrFilled(bytes32 _orderHash) external view returns (bool) {
        return cancelledOrFilled[_orderHash];
    }
    function tokenRegistryAddress() public view returns (address) {
        return TOKEN_REGISTRY_ADDRESS;
    }
    function delegateAddress() public view returns (address) {
        return DELEGATE_ADDRESS;
    }
    function maxRingSize() public view returns (uint256) {
        return 100;
    }
    function ringhashRegistryAddress() public view returns (address) {
        return RINGHASH_REGISTRY_ADDRESS;
    }
    function setCutoff(uint256 _cutoff) external {
        if (_cutoff != 0 && _cutoff < now) {
            _cutoff = now;
        } else {
            _cutoff = 0;
        }

        require(RINGHASH_REGISTRY_CONTRACT.getRingHashCutoff(ringHash) < _cutoff);

        cutoffs[msg.sender] = _cutoff;
        emit CutoffSet(msg.sender, _cutoff);
    }
    function FEE_SELECT_LRC() public pure returns (uint8) {
        return 0;
    }
    function cutoffs(address _owner) external view returns (uint256) {
        return _cutoffs[_owner];
    }
    function rateRatioCVSThreshold() public view returns (uint256) {
        return rateRatioCVSThreshold_;
    }
    function FEE_SELECT_MAX_VALUE() public pure returns (uint8) { return 1; }
    function FEE_SELECT_MARGIN_SPLIT() public pure returns (uint8) { return 1; }
    function ENTERED_MASK() public pure returns (uint256) {
        return 0x8000000000000000;
    }
}


// dropped 1 malformed fragment(s) from the model output
