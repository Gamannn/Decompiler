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

    function approve(address _spender, uint256 _amount) returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        return true;
    }
    function seeEthPrice() constant returns (uint128 ethPrice) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        require(_allowance >= _value);
        require(_value > 0 && balances[_to] + _value > balances[_to]);

        balances[_to] += _value;
        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(_allowance, _value);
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
    function checkProduct(bytes32 _productID) view external returns (uint256){
        return allowed[msg.sender][_productID];
    }
    function transferTo(address _to, uint256 _amount) external returns (bool success) {
        require(_to != address(0) && _amount > 0);
        require(balances[msg.sender] >= _amount);

        assert(balances[_to] + _amount > balances[_to]);
        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        balances[_to] = safeAdd(balances[_to], _amount);
        return true;
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner{
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) external onlyOwner{
        currentEthPrice = uint128(_ethPrice);
    }
    function createProduct(bytes32 _productID, uint256 _limit, uint128 _price) public returns(bool success){
        if (!(msg.sender == owner && _limit > 0)){
            throw;
        } else {
            productLimits[_productID] = _limit;
            productPrices[_productID] = _price;
            return true;
        }
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newLimit, uint128 _newPrice) public{
        if (!(msg.sender == owner)){
            throw;
        } else {
            productLimits[_productID] = _newLimit;
            productPrices[_productID] = _newPrice;
        }
    }
    function setTokenPrice(uint128 _tokenPrice) public onlyOwner {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _owner) constant public returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) public onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) external {

        if(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _amount) >= 0 &&
           balances[msg.sender] < safeMul(_amount, productPrices[_productID])) throw;

        uint256 tokenCost = safeMul(_amount, productPrices[_productID]);
        assert(tokenCost <= balances[msg.sender]);

        balances[msg.sender] = safeSub(balances[msg.sender], tokenCost);

        totalSupply += _amount;

        balances[_productID] = safeSub(balances[_productID], _amount);

        inventoryProduct[_productID] = safeAdd(inventoryProduct[_productID], _amount);
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert(x == 0 || (z = x * y) / x == y);
    }
    function purchaseToken() payable external returns (uint256 amount){

        amount = msg.value / ((1 ether)/(currentEthPrice*10**18));

        totalSupply = safeAdd(totalSupply, amount);

        balances[msg.sender] = safeAdd(balances[msg.sender], amount);
    }
    function setEthPrice(uint128 newEthPrice) public onlyOwner{
        currentEthPrice = newEthPrice;
    }
    function __redeem() public onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() constant returns(uint256 bal){
        return this.balance;
    }
    function nullifyProduct(bytes32 productId) public onlyOwner{
        productLimits[productId] = 0;
    }
}

