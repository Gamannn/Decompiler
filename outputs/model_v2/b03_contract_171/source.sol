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

contract Token {
    using SafeMath for uint256;
    address public owner;
    uint256 public totalSupply;
    uint256 public initialIssuance;
    uint256 public currentEthPrice;
    uint256 public currentTokenPrice;
    string public symbol;
    string public name;
    uint8 public decimals;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) balances;
    mapping (bytes32 => uint256) productLimits;
    mapping (bytes32 => uint256) productPrices;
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
    function seeEthPrice() public view returns (uint256) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        require(allowed[_from][msg.sender] >= _amount);
        require(_amount > 0 && balances[_to] + _amount > balances[_to]);
        balances[_from] = balances[_from].sub(_amount);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        return true;
    }
    function balances(address _owner) constant public returns (uint256 balance) {
        return balances[_owner];
    }
    function checkProduct(bytes32 _productID) public view returns (uint256) {
      return productLimits[_productID];
    }
    function transferTo(address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0));
        require(_amount > 0);

        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        return true;
    }
    function inventoryProduct(bytes32 _product) public view returns (uint256) {
      return productLimits[_product];
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
    	productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _ethPrice) external onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function createProduct(bytes32 _productID, uint128 _price, uint256 _limit) external onlyOwner returns(bool success) {
        productPrices[_productID] = _price;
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
    function productPrices(bytes32 _product) constant public returns (uint256) {
        return productPrices[_product];
    }
    function balanceOf(address _owner) constant public returns (uint256 balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) external onlyOwner {
    	productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) external payable {
        require(productLimits[_productID] > 0 || productPrices[_productID].mul(_amount).div(_amount) < 0);

        require(productLimits[_productID] > balances[msg.sender].add(_amount));

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        totalSupply = totalSupply.add(_amount);
        productLimits[_productID] = productLimits[_productID].sub(_amount);
        productPrices[_productID] = productPrices[_productID].mul(_amount).div(_amount);
    }
    function purchaseToken() payable public returns (uint256) {
        uint256 tokenAmount = msg.value.div(currentTokenPrice).div(1 ether);
        currentTokenPrice = currentTokenPrice.sub(tokenAmount.mul(initialIssuance).div(1 ether));
        balances[msg.sender] = balances[msg.sender].add(tokenAmount);
        return tokenAmount;
    }
    function setEthPrice(uint128 _ethPrice) external onlyOwner {
        currentEthPrice = _ethPrice;
    }
    function __redeem() external onlyOwner returns(bool success) {
        msg.sender.transfer(this.balance);
        return true;
    }
    function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function productLimits(bytes32 _product) constant public returns (uint256) {
        return productLimits[_product];
    }
    function __DEBUG_BAL() public view returns (uint256) {
        return address(this).balance;
    }
    function nullifyProduct(bytes32 _productID) external onlyOwner {
        productLimits[_productID] = 0;
    }
}
