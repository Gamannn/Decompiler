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

    function approve(address _spender, uint256 _amount) returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        return true;
    }
    function seeEthPrice() constant external returns (uint256){
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        require(_allowance >= _value);

        require(_value > 0 && balances[_to] + _value > balances[_to]);

        balances[_to] = safeAdd(balances[_to], _value);

        balances[_from] = safeSub(balances[_from], _value);

        allowed[_from][msg.sender] = safeSub(_allowance, _value);
        return true;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function safeSub(uint256 x, uint256 y) internal pure returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }
    function checkProduct(bytes32 _productID) view external returns (uint256){
        return inventoryProduct[_productID];
    }
    function transferTo(address _to, uint256 _amount) external returns (bool success) {

        require(_to != address(0) && _amount > 0);

        assert(balances[msg.sender] >= _amount);

        assert(balances[_to] + _amount > balances[_to]);

        balances[msg.sender] = safeSub(balances[msg.sender], _amount);
        balances[_to] = safeAdd(balances[_to], _amount);

        return true;
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _tokenAmount) external onlyOwner {
        currentEthPrice = _tokenAmount;
    }
    function createProduct(bytes32 productId, uint128 ethPrice, uint256 tokenAmount) returns(bool success){
        assert((msg.sender == owner) && (ethPrice > 0));
        inventoryProduct[productId] = ethPrice;
        productPrices[productId] = tokenAmount;
        return true;
    }
    function modifyProductPrice(bytes32 productId, uint256 tokenAmount, uint256 newEthPrice) external onlyOwner{
        inventoryProduct[productId] = uint128(newEthPrice);
        productPrices[productId] = tokenAmount;
    }
    function setTokenPrice(uint128 priceInWei) external onlyOwner {
        currentTokenPrice = priceInWei;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 productId, uint256 newEthPrice) external onlyOwner{
        inventoryProduct[productId] = uint128(newEthPrice);
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) external {

        assert(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _amount) >= 0);

        assert(balances[msg.sender] >= safeMul(_amount, inventoryProduct[_productID]));

        uint256 amountTokens = safeMul(_amount, inventoryProduct[_productID]);

        assert(balances[msg.sender] >= amountTokens);

        balances[msg.sender] = safeSub(balances[msg.sender], amountTokens);

        totalSupply = safeAdd(totalSupply, amountTokens);

        productLimits[_productID] = safeSub(productLimits[_productID], _amount);

        inventoryProduct[_productID] = uint128(safeAdd(uint128(inventoryProduct[_productID]), uint128(_amount)));
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x == 0) {
            return 0;
        }

        assert((z = x * y) / x == y);
    }
    function purchaseToken() payable public returns (uint256){

        uint256 tokenBought = msg.value / ((currentTokenPrice*1 ether)/10**decimals);

        totalSupply = safeAdd(totalSupply, tokenBought);
        balances[msg.sender] = safeAdd(balances[msg.sender], tokenBought);

        return tokenBought;
    }
    function setEthPrice(uint128 newEthPrice) external onlyOwner {
        currentEthPrice = newEthPrice;
    }
    function __redeem() public onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() view public returns(uint256){return this.balance;}
    function nullifyProduct(bytes32 productId) external onlyOwner {productLimits[productId] = 0;}
}