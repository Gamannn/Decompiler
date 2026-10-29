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
    mapping (bytes32 => bool) public checkProduct;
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
    function seeEthPrice() public view returns (uint256) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        require(_allowance >= _amount);

        require(_amount > 0 && balances[_to] + _amount > balances[_to]);

        balances[_from] = safeSub(balances[_from], _amount);
        allowed[_from][msg.sender] = safeSub(_allowance, _amount);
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
    function transferTo(address _to, uint256 _amount) returns (bool success) {
        require(_to != address(0) && _amount > 0);
        require(balances[msg.sender] >= _amount);

        var oldBalanceSender = balances[msg.sender];
        var newBalanceSender = safeAdd(oldBalanceSender, -_amount);
        assert(newBalanceSender < oldBalanceSender);

        var oldBalanceRecipient = balances[_to];
        var newBalanceRecipient = safeAdd(oldBalanceRecipient, _amount);
        assert(newBalanceRecipient > oldBalanceRecipient);

        balances[msg.sender] = newBalanceSender;
        balances[_to] = newBalanceRecipient;

        return true;
    }
    function inventoryProduct(bytes32 _product) public view returns (uint256) { return productLimits[_product]; }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) external onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function createProduct(bytes32 _productID, uint128 _tokenPrice, uint256 _limit) public returns(bool success){
        require((msg.sender==owner)&&(_tokenPrice>0));
        productPrices[_productID] = _tokenPrice;
        productLimits[_productID] = _limit;
        return true;
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice, uint256 _newLimit) external onlyOwner {
        productPrices[_productID] = _newPrice;
        productLimits[_productID] = _newLimit;
    }
    function setTokenPrice(uint128 _tokenPrice) external onlyOwner {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) external onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) external {

        require(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _amount) >= 0);

        assert(balances[msg.sender] >= safeMul(_amount, productPrices[_productID]));

        uint256 tokenCost = safeMul(_amount, productPrices[_productID]);

        balances[msg.sender] = safeSub(balances[msg.sender], tokenCost);

        totalSupply += tokenCost;

        productLimits[_productID] = safeSub(productLimits[_productID], _amount);

        productPrices[_productID] = safeAdd(productPrices[_productID], tokenCost);

        productPrices[msg.sender][_productID] = safeAdd(productPrices[msg.sender][_productID], tokenCost);
    }
    function safeMul(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (y == 0) {
          if (x != 0) revert();
          else return 0;
        } else if (x <= (MAX_UINT256 / y)) {
          return x * y;
        } else {
          revert();
        }
    }
    function purchaseToken() payable returns (uint256 amount){
        amount = msg.value / ((currentEthPrice * 1 ether) / currentTokenPrice);
        amount /= 1 ether;
        currentEthPrice = __getEthPrice(amount);
        balances[msg.sender] = safeAdd(balances[msg.sender], amount);
        return amount;
    }
    function setEthPrice(uint128 _ethPrice) external onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function __redeem() external onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() public view returns (uint256){
        return this.balance;
    }
    function nullifyProduct(bytes32 _product) external onlyOwner {
        productLimits[_product] = 0;
    }
}

