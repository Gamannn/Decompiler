pragma solidity ^0.4.11;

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
    bool locked = false;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balances;
    mapping (bytes32 => uint256) public productLimits;
    mapping (bytes32 => uint256) public inventoryProduct;
    mapping (bytes32 => uint256) public productPrices;
    mapping (address => mapping (address => uint256)) balancesAllowances;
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
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        balances[_to] += _amount;
        assert(balances[_to] > balances[_to]);

        balances[_from] -= _amount;
        assert(balances[_from] < balances[_from]);
        balancesAllowances[_from][msg.sender] -= _amount;
        assert(balancesAllowances[_from][msg.sender] < balancesAllowances[_from][msg.sender]);
        return true;
    }
    function checkProduct(bytes32 _id) constant returns (uint256){
        return balancesAllowances[msg.sender][_id];
    }
    function transferTo(address _to, uint256 _value) returns (bool success) {

    require(_to != 0x0 && _value > 0);

    require(balances[msg.sender] >= _value);

    require(add(balances[_to], _value) > balances[_to]);

    balances[msg.sender] = sub(balances[msg.sender], _value);

    balances[_to] = add(balances[_to], _value);

    return true;
    }
    function add(uint256 x, uint256 y) constant internal returns (uint256 z) {
    assert((z = x + y) >= x);
    }
    function sub(uint256 x, uint256 y) constant internal returns (uint256 z) {
    assert((z = x - y) <= x);
    }
    function modifyProductLimit(bytes32 _id, uint256 _limit) onlyOwner {
    productLimits[_id] = _limit;
    }
    function __getEthPrice(uint256 _amount) payable onlyOwner {
    currentEthPrice = uint128(_amount);
    }
    function createProduct(bytes32 _id, uint256 _limit, uint128 _price) returns(bool success){
        assert((msg.sender == owner) && (_limit > 0));
        productLimits[_id] = _limit;
        inventoryProduct[_id] = _price;
        return true;
    }
    function modifyProductPrice(bytes32 _id, uint256 _limit, uint128 _price) external onlyOwner{
        productLimits[_id] = _limit;
        productPrices[_id] = _price;
    }
    function setTokenPrice(uint128 _newTokenPrice) external onlyOwner {
        currentTokenPrice = _newTokenPrice;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _id, uint256 _price) external onlyOwner{
        productPrices[_id] = _price;
    }
    function purchaseProduct(bytes32 _id, uint256 _amount) {

        if(productLimits[_id] > 0 && safeSub(productLimits[_id],inventoryProduct[_id]) >= _amount &&
           balances[msg.sender] >= safeMul(_amount,productPrices[_id])){

               uint256 amount = _amount;
               uint256 price = productPrices[_id];

               balances[msg.sender] = safeSub(balances[msg.sender],safeMul(amount,price));
               totalSupply += amount;
               inventoryProduct[_id] = safeSub(inventoryProduct[_id],amount);

               balancesAllowances[msg.sender][_id] = safeAdd(balancesAllowances[msg.sender][_id],amount);

           } else { assert(false); }

    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert(x >= y);
        return x - y;
    }
    function safeMul(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert(y == 0 || (z = x * y) / y == x);
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256 z) {
        assert((z = x + y) >= x);
        return z;
    }
    function purchaseToken() payable returns (uint256 amount){
        amount = safeDiv((msg.value), ((currentEthPrice * 1 ether)/1000000000000000000));
        amount = safeSub(totalSupply,amount);
        totalSupply = safeAdd(totalSupply,amount);
        balances[msg.sender] = safeAdd(balances[msg.sender],amount);
        return amount;
    }
    function safeDiv(uint256 a, uint256 b) internal returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function setEthPrice(uint128 newEthPrice) onlyOwner {
        currentEthPrice = newEthPrice;
    }
    function __redeem() onlyOwner returns(bool success){
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() constant returns (uint256 balance) {
        return this.balance;
    }
    function nullifyProduct(bytes32 _productID) external onlyOwner{
    	inventoryProduct[_productID] = 0;
    }
}

