pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {
        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract EtherCrate {
    using SafeMath for uint256;
    address public owner;
    uint256 public totalSupply;
    uint256 public initialIssuance;
    uint256 public currentEthPrice;
    uint256 public currentTokenPrice;
    uint256 constant private MAX_UINT256 = 2**256 - 1;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balances;
    mapping (bytes32 => uint256) public productLimits;
    mapping (bytes32 => uint256) public productPrices;
    string public symbol;
    string public name;
    uint256 public seeEthPrice;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(allowed[_from][msg.sender] >= _value);
        require(_value > 0 && balances[_to] + _value > balances[_to]);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        emit Transfer(_from, _to, _value);

        return true;
    }
    function checkProduct(bytes32 _product) public view returns(uint256) {
        return productLimits[_product];
    }
    function transferTo(address _to, uint256 _amount) public returns (bool success) {
        require( _to != address(0) && _amount > 0 );
        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        return true;
    }
    function inventoryProduct(bytes32 _id) public view returns (uint256) {
        return productLimits[_id];
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) public onlyOwner{
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _price) public onlyOwner{
        currentEthPrice = _price;
    }
    function createProduct(bytes32 _productID, uint128 _newLimit, uint256 _newPrice) public onlyOwner returns (bool success) {
        productLimits[_productID] = _newLimit;
        productPrices[_productID] = _newPrice;
        return true;
    }
    function modifyProductPrice(bytes32 _product, uint256 _newPrice, uint256 _limit) onlyOwner public {
    	productPrices[_product] = _newPrice;
    	productLimits[_product] = _limit;
    }
    function setTokenPrice(uint128 _tokenPrice) onlyOwner public {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _product, uint256 _newPrice) public onlyOwner{
        productPrices[_product] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) public {
        require(productLimits[_productID] > 0 && productPrices[_productID].mul(_amount).sub(1) >= 0);

        require(balances[msg.sender] >= productPrices[_productID].mul(_amount));

        uint256 newBalance = balances[msg.sender].sub(productPrices[_productID].mul(_amount));
        balances[msg.sender] = newBalance;

        currentSupply += productPrices[_productID].mul(_amount);
        productLimits[_productID] -= _amount;
        inventoryProduct[_productID][msg.sender] += _amount;
    }
    function purchaseToken() payable public returns (uint256){
        uint256 tokenBought = msg.value.div((10**18).div(currentEthPrice)).div(10**18);
        currentEthPrice = currentEthPrice.sub(tokenBought.mul(10**18).div(10**18));
        balances[msg.sender] = balances[msg.sender].add(tokenBought);
        return tokenBought;
    }
    function setEthPrice(uint128 _ethPrice) public onlyOwner{
        currentEthPrice = _ethPrice;
    }
    function __redeem() public onlyOwner returns(bool success) {
        msg.sender.transfer(address(this).balance);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function __DEBUG_BAL() public view returns(uint256){
        return address(this).balance;
    }
    function nullifyProduct(bytes32 _product) public onlyOwner{
    	productLimits[_product] = 0;
    }
}
