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

contract Token {
    using SafeMath for uint256;
    address public owner;
    string public symbol;
    string public name;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public initialIssuance;
    uint256 public currentEthPrice;
    uint256 public currentTokenPrice;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balances;
    mapping(bytes32 => uint256) public productLimits;
    mapping(bytes32 => uint256) public productPrices;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowance[msg.sender][_spender] = _amount;
        return true;
    }
    function seeEthPrice() public view returns (uint256) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        require(allowance[_from][msg.sender] >= _amount);
        require(_amount > 0 && balances[_to] + _amount > balances[_to]);

        balances[_from] = balances[_from].sub(_amount);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        return true;
    }
    function checkProduct(bytes32 _productID) public view returns (uint256) {
        return productLimits[_productID];
    }
    function transferTo(address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0) && _amount > 0);
        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);

        return true;
    }
    function inventoryProduct(bytes32 _productID) view public returns (uint256) {
        return productLimits[_productID];
    }
    function modifyProductLimit(bytes32 _productID, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
    }
    function __getEthPrice(uint256 _tokenAmount) external onlyOwner {
        currentEthPrice = _tokenAmount;
    }
    function createProduct(bytes32 _productID, uint128 _price, uint256 _limit) external onlyOwner returns(bool success) {
        require(productLimits[_productID] == 0 && _price > 0);

        productLimits[_productID] = _limit;
        productPrices[_productID] = _price;

        return true;
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice, uint256 _newLimit) external onlyOwner {
        productLimits[_productID] = _newLimit;
        productPrices[_productID] = _newPrice;
    }
    function setTokenPrice(uint128 _tokenPrice) external onlyOwner {
        currentTokenPrice = _tokenPrice;
    }
    function balanceOf(address _addr) view public returns (uint256) {
        return balances[_addr];
    }
    function modifyProductPrice(bytes32 _productID, uint256 _newPrice) external onlyOwner {
        productPrices[_productID] = _newPrice;
    }
    function purchaseProduct(bytes32 _productID, uint256 _amount) external payable {

        require(productLimits[_productID] > 0 || productPrices[_productID].mul(_amount).sub(0) >= 0);

        require(balances[msg.sender].add(productPrices[_productID].mul(_amount)) >= balances[msg.sender]);

        uint256 newBalance = balances[msg.sender].sub(productPrices[_productID].mul(_amount));
        balances[msg.sender] = newBalance;

        totalSupply = totalSupply.add(productPrices[_productID].mul(_amount));

        productLimits[_productID] = productLimits[_productID].sub(_amount);

        productPrices[_productID] = productPrices[_productID].mul(_amount);

        allowances[msg.sender][_productID] = allowances[msg.sender][_productID].add(_amount);
    }
    function purchaseToken() payable public returns (uint256) {
        uint256 tokenBought = msg.value.mul(1 ether).div(currentEthPrice);

        balances[owner] = balances[owner].sub(tokenBought);
        balances[msg.sender] = balances[msg.sender].add(tokenBought);

        return tokenBought;
    }
    function setEthPrice(uint128 _newEthPrice) external onlyOwner {
        currentEthPrice = _newEthPrice;
    }
    function __redeem() external payable returns (bool) {
        require(msg.sender == owner);
        owner.transfer(address(this).balance);
        return true;
    }
    function __DEBUG_BAL() public view returns (uint256) {
        return address(this).balance;
    }
    function nullifyProduct(bytes32 _productID) external onlyOwner {
        productLimits[_productID] = 0;
    }
}
