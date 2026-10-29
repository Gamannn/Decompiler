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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Sale {
    using SafeMath for uint256;
    address public owner;
    ERC20BasicInterface tokenContract;
    address constant etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address constant nullAddress = 0x0000000000000000000000000000000000000000;
    mapping (address => bool) public registered;
    mapping (address => uint256) public contributed;
    bool public isSaleInitialized = false;
    bool public isSaleFinished = false;
    uint256 public baseEthCapPerAddress = 0;
    uint256 public startTimeInSec = 0;
    bytes32 public getOrderHash;
    bytes32 public getOrderMakerTokenAmount;
    bytes32 public getOrderTakerTokenAmount;
    address constant nullAddress = 0x0000000000000000000000000000000000000000;
    address constant etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    uint256 constant TIME_PERIOD_IN_SEC = 1 weeks;
    uint256 constant MAX_ETH_CAP_PER_ADDRESS = 1000000000000000000000000000;
    uint256 constant MIN_ETH_CAP_PER_ADDRESS = 10000000000000000000000000;
    uint256 constant MAX_TOKEN_AMOUNT = 1000000000000000000000000000;
    uint256 constant MIN_TOKEN_AMOUNT = 10000000000000000000000000;
    uint256 constant TOKEN_DECIMALS = 18;
    uint256 constant TOKEN_RATIO = 10 ** TOKEN_DECIMALS;
    uint256 constant MAX_CONTRIBUTION = 1000000000000000000000000000;
    uint256 constant MIN_CONTRIBUTION = 10000000000000000000000000;
    bool private initialized = false;
    uint256 private ethCapPerAddress = 0;
    uint256 private ethCapLeft = 0;
    uint256 private tokenAmountLeft = 0;
    uint256 private tokenAmountToSell = 0;
    uint256 private tokenAmountSold = 0;
    bool private saleFinished = false;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyRegistered() {
        require(registered[msg.sender]);
        _;
    }
    modifier onlyUnregistered() {
        require(!registered[msg.sender]);
        _;
    }
    modifier onlySaleInitialized() {
        require(isSaleInitialized);
        _;
    }
    modifier onlySaleNotInitialized() {
        require(!isSaleInitialized);
        _;
    }
    modifier onlySaleActive() {
        require(saleFinished == false && now > startTimeInSec && now < startTimeInSec + TIME_PERIOD_IN_SEC);
        _;
    }
    modifier onlySaleInactive() {
        require(saleFinished || now < startTimeInSec || now > startTimeInSec + TIME_PERIOD_IN_SEC);
        _;
    }
    modifier onlyValidSignature(
        address _maker,
        bytes32 _orderHash,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) {
        require(isValidSignature(_maker, _orderHash, _v, _r, _s));
        _;
    }
    modifier onlyValidOrder(
        bytes32 _orderHash,
        uint256 _takerTokenAmount,
        uint256 _makerTokenAmount
    ) {
        require(getOrderHash == _orderHash &&
                getOrderTakerTokenAmount == _takerTokenAmount &&
                getOrderMakerTokenAmount == _makerTokenAmount);
        _;
    }
    modifier onlyValidEthCapPerAddress() {
        require(baseEthCapPerAddress >= MIN_ETH_CAP_PER_ADDRESS && baseEthCapPerAddress <= MAX_ETH_CAP_PER_ADDRESS);
        _;
    }
    modifier onlyValidTokenAmount() {
        require(tokenAmountToSell >= MIN_TOKEN_AMOUNT && tokenAmountToSell <= MAX_TOKEN_AMOUNT);
        _;
    }
    modifier onlyValidContribution() {
        require(msg.value >= MIN_CONTRIBUTION && msg.value <= MAX_CONTRIBUTION);
        _;
    }

    function initializeSale(
        address[5] _addresses,
        uint256[6] _values,
        uint8 _v,
        bytes32 _r,
        bytes32 _s,
        uint256 _startTimeInSec,
        uint256 _baseEthCapPerAddress
    )
    public
    onlySaleNotInitialized
    onlyValidSignature(
        _addresses[0],
        _addresses[1],
        _v,
        _r,
        _s
    )
    onlyValidOrder(
        _addresses[1],
        _values[0],
        _values[1]
    )
    onlyValidEthCapPerAddress
    {
        require(_startTimeInSec > now);
        require(_values[2] >= MIN_TOKEN_AMOUNT && _values[2] <= MAX_TOKEN_AMOUNT);
        require(_values[3] >= MIN_TOKEN_AMOUNT && _values[3] <= MAX_TOKEN_AMOUNT);
        require(_values[4] >= MIN_TOKEN_AMOUNT && _values[4] <= MAX_TOKEN_AMOUNT);
        require(_values[5] >= MIN_TOKEN_AMOUNT && _values[5] <= MAX_TOKEN_AMOUNT);

        isSaleInitialized = true;
        startTimeInSec = _startTimeInSec;
        baseEthCapPerAddress = _baseEthCapPerAddress;
        ethCapLeft = _values[2];
        tokenAmountLeft = _values[3];
        tokenAmountToSell = _values[4];
        tokenAmountSold = _values[5];

        ethCapPerAddress = baseEthCapPerAddress.mul(TOKEN_RATIO).div(_values[2]);

        require(ethCapPerAddress >= MIN_ETH_CAP_PER_ADDRESS && ethCapPerAddress <= MAX_ETH_CAP_PER_ADDRESS);

        registered[_addresses[0]] = true;
        registered[_addresses[1]] = true;
    }
    function changeRegistrationStatuses(address[] _addresses, bool _status) external onlyOwner onlySaleNotInitialized {
        for (uint i = 0; i < _addresses.length; i++) {
            changeRegistrationStatus(_addresses[i], _status);
        }
    }
    function getEthCapPerAddress()
    public
    view
    returns (uint256)
    {
        if(now < startTimeInSec || startTimeInSec == 0) {
            return 0;
        } else {
            uint256 timePassed = now.sub(startTimeInSec);
            uint256 exp = timePassed.div(TIME_PERIOD_IN_SEC).add(1);
            uint256 ethCapPerAddress = baseEthCapPerAddress.mul(2**exp);
            return ethCapPerAddress;
        }
    }
    function isValidSignature(
        address _maker,
        bytes32 _orderHash,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    )
    public pure
    returns (bool)
    {
        bytes32 message = keccak256("\x19Ethereum Signed Message:\n32", _orderHash);
        return ecrecover(message, _v, _r, _s) == _maker;
    }
    function fillOrderWithEth()
    public
    payable
    onlySaleActive
    onlyValidEthCapPerAddress
    onlyValidTokenAmount
    onlyValidContribution
    onlyRegistered
    {
        ethCapPerAddress = baseEthCapPerAddress.mul(TOKEN_RATIO).div(tokenAmountToSell);
        ethCapLeft = ethCapPerAddress.sub(contributed[msg.sender]);

        require(ethCapLeft > 0);

        uint256 ethCapUsed = msg.value;
        uint256 ethCapRemain = ethCapLeft;

        if (ethCapUsed > ethCapRemain) {
            ethCapUsed = ethCapRemain;
        }

        uint256 tokenAmount = ethCapUsed.mul(tokenAmountToSell).mul(TOKEN_RATIO).div(ethCapPerAddress);

        require(tokenAmount > 0);

        tokenAmountLeft = tokenAmountLeft.sub(tokenAmount);
        tokenAmountSold = tokenAmountSold.add(tokenAmount);

        contributed[msg.sender] = contributed[msg.sender].add(ethCapUsed);

        require(tokenContract.transferFrom(owner, msg.sender, tokenAmount));

        if (tokenAmountLeft == 0) {
            saleFinished = true;
        }
    }
    function TIME_PERIOD_IN_SEC() external view returns (uint256) {
        return TIME_PERIOD_IN_SEC;
    }
    function changeRegistrationStatus(address _address, bool _status) external onlyOwner {
        registered[_address] = _status;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

