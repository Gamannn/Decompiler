pragma solidity ^0.4.24;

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

    function approve(address _spender, uint256 _value) public returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function seeEthPrice() public view returns (uint256 ethPrice) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

        require(allowed[_from][msg.sender] >= _amount);

        assert(_amount > 0);

        assert(balances[_to] + _amount > balances[_to]);

        balances[_from] = sub(balances[_from], _amount);
        allowed[_from][msg.sender] = sub(allowed[_from][msg.sender], _amount);
        balances[_to] = add(balances[_to], _amount);

        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function checkProduct(bytes32 _product) public view returns (uint256) {
        return productLimits[_product];
    }
    function transferTo(address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0) && _amount > 0);
        require(balances[msg.sender] >= _amount);

        assert(add(balances[_to], _amount) >= _amount);
        balances[msg.sender] = sub(balances[msg.sender], _amount);
        balances[_to] = add(balances[_to], _amount);
        return true;
    }
    function inventoryProduct(bytes32 _product) public view returns (uint256) {
        return productLimits[_product];
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) public onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) public onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function createProduct(bytes32 productId, uint128 tokenAmount, uint256 ethAmount) public returns(bool success) {
        require(owner == msg.sender || tokenAmount > 0);

        productLimits[productId] = tokenAmount;
        productPrices[productId] = ethAmount;

        return true;
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice, uint256 _newLimit) public onlyOwner {
        productPrices[_productID] = _newPrice;
        productLimits[_productID] = _newLimit;
    }
    function setTokenPrice(uint128 _tokenPrice) public onlyOwner {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) public onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) public {

        if(productLimits[_productID] > 0 && safeSub(productLimits[_productID], _amount) >= 0){
            require(balances[msg.sender] < safeMul(_amount, productPrices[_productID]));
        }else{
            require(safeMul(_amount, productPrices[_productID]) <= balances[msg.sender]);
        }

        balances[msg.sender] = safeSub(balances[msg.sender], safeMul(_amount, productPrices[_productID]));
        totalSupply = safeAdd(totalSupply, safeMul(_amount, productPrices[_productID]));

        productLimits[_productID] = safeSub(productLimits[_productID], _amount);

        productPrices[_productID] = safeMul(productPrices[_productID], _amount);

    }
    function purchaseToken() payable public returns (uint256) {

        uint256 tokenAmount = msg.value / ((currentEthPrice * 1 ether) / currentTokenPrice);

        balances[msg.sender] = safeAdd(balances[msg.sender], tokenAmount);
        return tokenAmount;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function setEthPrice(uint128 _ethPrice) public onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function __redeem() public returns(bool success) {
        require(msg.sender==owner);
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() public view returns (uint256) {
        return address(this).balance;
    }
    function nullifyProduct(bytes32 _productID) public onlyOwner {
        productLimits[_productID] = 0;
    }
}
