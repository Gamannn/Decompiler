pragma solidity ^0.4.18;

contract Token {
    address public owner;
    uint256 public totalSupply;
    uint256 public initialIssuance;
    uint256 public currentEthPrice;
    uint256 public currentTokenPrice;
    string public symbol;
    string public name;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balances;
    mapping (bytes32 => uint256) public productLimits;
    mapping (bytes32 => uint256) public productPrices;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount) returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        return true;
    }
    function seeEthPrice() external view returns (uint256 ethPrice) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {

        require(allowed[_from][msg.sender] >= _amount);

        require(_amount > 0);

        require(balances[_to] + _amount > balances[_to]);

        balances[_from] = safeSub(balances[_from], _amount);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _amount);
        balances[_to] = safeAdd(balances[_to], _amount);

        return true;
    }
    function safeSub(uint256 x, uint256 y) internal pure returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function checkProduct(bytes32 _productID) public view returns (uint256) {
        return productLimits[_productID];
    }
    function transferTo(address _to, uint256 _amount) returns (bool success) {
        require(_to != address(0) && _amount > 0);
        require(balances[msg.sender] >= _amount);

        assert(add(balances[_to], _amount) > balances[_to]);
        balances[msg.sender] = sub(balanceOf(msg.sender), _amount);
        balances[_to] = add(balances[_to], _amount);
        return true;
    }
    function add(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function sub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert(x >= y);
        return x - y;
    }
    function inventoryProduct(bytes32 _productID) public view returns (uint256) { return productLimits[_productID]; }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) external onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function createProduct(bytes32 _productID, uint128 _price, uint256 _limit) onlyOwner returns(bool success){
        if(_price > 0 && _limit > 0){
            productPrices[_productID] = _price;
            productLimits[_productID] = _limit;
            return true;
        } else {
            throw;
        }
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice, uint256 _limit) onlyOwner {
        productPrices[_productID] = _newPrice;
        productLimits[_productID] = _limit;
    }
    function setTokenPrice(uint128 _tokenPrice) external onlyOwner {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) external onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _quantity) external {

        if(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _quantity) >= 0 &&
           balances[msg.sender] >= safeMul(_quantity, productPrices[_productID])){

            uint256 tokenCost = safeMul(_quantity, productPrices[_productID]);
            balances[msg.sender] = safeSub(balances[msg.sender], tokenCost);

            totalSupply += tokenCost;
            productLimits[_productID] = safeSub(productLimits[_productID], _quantity);
            productInventory[_productID][msg.sender] = safeAdd(productInventory[_productID][msg.sender], _quantity);
        } else { assert(false); }
    }
    function safeMul(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x == 0) {
          return 0;
        }
        assert(safeDiv(x*y, x) == y);
        return x * y;
    }
    function purchaseToken() payable returns (uint256 amount){
        amount = msg.value / ((currentEthPrice * 1 ether) / currentTokenPrice);
        currentEthPrice = sub(currentEthPrice, amount);
        balances[msg.sender] = add(balances[msg.sender], amount);
        return amount;
    }
    function setEthPrice(uint128 ethPrice) external onlyOwner {
        currentEthPrice = ethPrice;
    }
    function __redeem() onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() external view returns (uint256) {
        return this.balance;
    }
    function nullifyProduct(bytes32 _productID) external onlyOwner {
        productLimits[_productID] = 0;
    }
}

