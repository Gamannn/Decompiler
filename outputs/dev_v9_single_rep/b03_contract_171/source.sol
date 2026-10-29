pragma solidity ^0.4.18;

contract Token {
    address public owner;
    uint256 public initialIssuance;
    uint256 public totalSupply;
    uint256 public currentEthPrice;
    uint256 public currentTokenPrice;
    uint256 constant MAX_UINT = 2**256 - 1;
    string public symbol;
    string public name;
    uint8 public decimals;
    mapping(address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balances;
    mapping (bytes32 => uint256) public productLimits;
    mapping (bytes32 => uint256) public productPrices;
    mapping (bytes32 => uint128) public inventoryProduct;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) returns(bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function seeEthPrice() external view returns (uint256){
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        uint256 allowance = allowed[_from][msg.sender];
        require(allowance >= _value);
        assert(_value > 0);
        assert(balances[_to] + _value > balances[_to]);

        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);

        return true;
    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert(x >= y);
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function checkProduct(bytes32 _productID) view public returns (uint256){
        return inventoryProduct[_productID][msg.sender];
    }
    function transferTo(address _to, uint256 _amount) returns (bool success){
        assert(_to != 0x0 && _amount > 0);
        assert(balances[msg.sender] >= _amount);

        assert(safeAdd(balances[_to],_amount) > balances[_to]);

        balances[msg.sender] = safeSub(balances[msg.sender],_amount);
        balances[_to] = safeAdd(balances[_to],_amount);

        return true;
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 newEthPrice) external onlyOwner {
        currentEthPrice = newEthPrice;
    }
    function createProduct(bytes32 _id, uint128 _price, uint256 _limit) returns(bool success){
        assert((msg.sender == owner) && (_price > 0));
        inventoryProduct[_id] = _price;
        productLimits[_id] = _limit;
        return true;
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice, uint256 _limit) external onlyOwner {
        productPrices[_productID] = _newPrice;
        productLimits[_productID] = _limit;
    }
    function setTokenPrice(uint128 newTokenPrice) onlyOwner {
        currentTokenPrice = newTokenPrice;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) external onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 productID, uint256 amount) external {

        assert(productLimits[productID] > 0 && safeSub(productLimits[productID], amount) >= 0);

        assert(balances[msg.sender] >= safeMul(amount, inventoryProduct[productID]));

        uint256 tokenCost = safeMul(amount, inventoryProduct[productID]);
        assert(balances[msg.sender] >= tokenCost);

        balances[msg.sender] = safeSub(balances[msg.sender], tokenCost);
        totalSupply += tokenCost;
        productLimits[productID] = safeSub(productLimits[productID], amount);
        inventoryProduct[productID][msg.sender] = safeAdd(inventoryProduct[productID][msg.sender], amount);
    }
    function safeMul(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x == 0) return 0;
        assert((z = x * y) / x == y);
    }
    function purchaseToken() payable returns (uint256){
        uint256 amount = msg.value / ((currentTokenPrice * 1 ether) / currentEthPrice);
        amount = safeDiv(amount, 1 ether);

        currentEthPrice = __getEthPrice(amount);

        balances[msg.sender] = safeAdd(balances[msg.sender], amount);
        return amount;
    }
    function safeDiv(uint a, uint b) internal pure returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function setEthPrice(uint128 _price) external onlyOwner {
        currentEthPrice = _price;
    }
    function __redeem() public onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() view external returns (uint256){
        return this.balance;
    }
    function nullifyProduct(bytes32 _productID) external onlyOwner {
        productLimits[_productID] = 0;
    }
}

