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

contract ETXExchange {
    using SafeMath for uint256;
    address public admin;
    address public feeAccount;
    ETX public etxAddress;
    uint256 public makeFee;
    uint256 public takeFee;
    uint256 public lastFreeBlock;
    mapping (bytes32 => uint256) public buyOrderBalances;
    mapping (bytes32 => uint256) public sellOrderBalances;
    event OrderMade(address maker, bytes32 orderHash, uint256 amount);
    event OrderTaken(address taker, bytes32 orderHash, uint256 amount);
    event FeePaid(address payer, uint256 amount);
    event FeeTaken(address taker, uint256 amount);
    event AdminChanged(address oldAdmin, address newAdmin);
    event ETXAddressChanged(address oldETXAddress, address newETXAddress);
    event FeeAccountChanged(address oldFeeAccount, address newFeeAccount);
    event LastFreeBlockChanged(uint256 oldLastFreeBlock, uint256 newLastFreeBlock);
    event MakeFeeChanged(uint256 oldMakeFee, uint256 newMakeFee);
    event TakeFeeChanged(uint256 oldTakeFee, uint256 newTakeFee);
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }
}

contract ETX {
    using SafeMath for uint256;
    address owner;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    constructor () public {
        owner = msg.sender;
        balances[owner] = 100000000000000000000000000;
    }
    function totalSupply() public view returns (uint256) {
        return balances[owner];
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function () external payable {
        revert();
    }
    function sellOrderBalances(bytes32 orderHash) public view returns (uint256) {
        return sellOrderBalances[orderHash];
    }
    function takeFee() public view returns (uint256) {
        return takeFee;
    }
    function makeFee() public view returns (uint256) {
        return makeFee;
    }
    function changeMakeFee(uint256 _makeFee) external onlyAdmin {
        require(_makeFee < makeFee);
        makeFee = _makeFee;
    }
    function calculateFee(uint256 amount, uint256 fee) public pure returns (uint256) {
        return amount.mul(fee).div(1 ether);
    }
    function buyOrderBalances(bytes32 orderHash) public view returns (uint256) {
        return buyOrderBalances[orderHash];
    }
    function feeAccount() public view returns (address) {
        return feeAccount;
    }
    function cancelAllBuyOrders(address token, uint256 amount, uint256 nonce) external payable {
        bytes32 orderHash = keccak256(token, amount, nonce);

        require(etxAddress.transfer(orderHash, 0));

        uint256 balance = buyOrderBalances[orderHash];

        buyOrderBalances[orderHash] = 0;

        msg.sender.transfer(balance);

        emit OrderCancelled(msg.sender, orderHash);
    }
    function changeFeeAccount(address _newFeeAccount) external onlyAdmin {
        feeAccount = _newFeeAccount;
    }
    function feeFromTotalCost(uint256 totalCost, uint256 feePercent) public pure returns (uint256) {
        return totalCost.mul(feePercent).div(1 ether);
    }
    function changeAdmin(address _newAdmin) external onlyAdmin {
        admin = _newAdmin;
    }
    function changeLastFreeBlock(uint256 _newLastFreeBlock) external onlyAdmin {
        require(block.number.add(100) < _newLastFreeBlock);
        lastFreeBlock = _newLastFreeBlock;
    }
    function calculateFeeForAccount(uint256 amount, uint256 rate, address account) public view returns (uint256) {
        if (etxAddress == address(0)) {
            return 0;
        }
        if (block.number > lastFreeBlock) {
            return 0;
        }
        return calculateFee(amount, rate);
    }
    function etxAddress() public view returns (ETX) {
        return etxAddress;
    }
    function changeETXAddress(address _newETXAddress) external onlyAdmin {
        require(etxAddress.totalSupply() < block.number);

        etxAddress = ETX(_newETXAddress);
    }
    function lastFreeBlock() public view returns (uint256) {
        return lastFreeBlock;
    }
    function cancelAllSellOrders(address token, uint256 amount, uint256 price) external {
        bytes32 orderHash = keccak256(abi.encodePacked(token, amount, price, msg.sender));
        uint256 balance = sellOrderBalances[orderHash];
        sellOrderBalances[orderHash] = 0;
        etxAddress.transfer(balance);
        emit OrderTaken(token, orderHash, balance);
    }
    function changeTakeFee(uint256 _takeFee) external onlyAdmin {
        require(_takeFee < takeFee);
        takeFee = _takeFee;
    }
    function admin() public view returns (address) {
        return admin;
    }
}

// dropped 5 malformed fragment(s) from the model output
