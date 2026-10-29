pragma solidity ^0.4.18;

contract Token {
    address public owner;
    uint256 public initialIssuance;
    uint256 public totalSupply;
    uint256 constant MAX_UINT = 2**256 - 1;
    uint128 public currentEthPrice;
    uint128 public currentTokenPrice;
    string public symbol;
    string public name;
    uint8 public decimals;
    bool locked;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balances;
    mapping (bytes32 => uint256) public productLimits;
    mapping (bytes32 => uint256) public productPrices;
    mapping (bytes32 => uint256) public inventoryProduct;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function seeEthPrice() view returns (uint128) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        uint256 allowance = allowed[_from][msg.sender];
        require(allowance >= _value);
        require(_value > 0 && balances[_to] + _value > balances[_to]);

        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);

        return true;
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert(x >= y);
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
        return z;
    }
    function checkProduct(bytes32 _product) public view returns (uint256) {
        return inventoryProduct[_product];
    }
    function transferTo(address _to, uint256 _amount) returns (bool success) {

        require(_to != 0x0 && _amount > 0);

        require(balances[msg.sender] >= _amount);

        assert(safeAdd(balances[_to], _amount) > balances[_to]);

        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        balances[_to] = safeAdd(balances[_to], _amount);

        return true;
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) public onlyOwner{
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) public onlyOwner{
        currentEthPrice = uint128(_ethPrice);
    }
    function createProduct(bytes32 _id, uint128 _price, uint256 _limit) public returns(bool success){
        if (!(msg.sender==owner && _price > 0)){
            throw;
        } else {
            productPrices[_id] = _price;
            productLimits[_id] = _limit;
            return true;
        }
    }
    function modifyProductPrice(bytes32 _key, uint256 _limit, uint256 _price) public onlyOwner{
        productLimits[_key] = _limit;
        productPrices[_key] = _price;
    }
    function setTokenPrice(uint128 _newTokenPrice) public onlyOwner{
        currentTokenPrice = _newTokenPrice;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) public onlyOwner{
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) {

        if(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _amount) >= 0){

            require(balances[msg.sender] >= safeMul(_amount, productPrices[_productID]));
            uint256 tokenCost = safeMul(_amount, productPrices[_productID]);
            balances[msg.sender] = safeSub(balances[msg.sender], tokenCost);
            totalSupply += tokenCost;
            inventoryProduct[_productID] = safeSub(inventoryProduct[_productID], _amount);
            productLimits[_productID] = safeAdd(productLimits[_productID], _amount);

        } else {
            assert(false);
        }

    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert(x == 0 || (z = x * y) / x == y);
    }
    function purchaseToken() payable returns (uint256 amount){
        amount = msg.value / ((currentEthPrice * 1 ether) / currentTokenPrice);
        amount = safeSub(amount, safeDiv(amount, 1 ether));
        totalSupply = safeSub(totalSupply, amount);
        balances[msg.sender] = safeAdd(balances[msg.sender], amount);
        return amount;
    }
    function safeDiv(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x / y) <= x);
    }
    function setEthPrice(uint128 _ethPrice) public onlyOwner{
        currentEthPrice = _ethPrice;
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

