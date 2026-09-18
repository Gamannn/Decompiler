pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function approve(address _spender, uint _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function seeEthPrice() public view returns (uint) {
        return currentEthPrice;
    }
    function transferFrom(address _from, address _to, uint _value) public returns(bool success) {
    require(balances[_from][msg.sender] >= _value);
    require(_value > 0 && balances[_to] + _value > balances[_to]);
    balances[_from][msg.sender] = sub(balances[_from][msg.sender], _value);
    balances[_to] = add(balances[_to], _value);
    balances[_from] = sub(balances[_from], _value);
    return true;
    }
    function balances(address _owner) public view returns (uint) {
        return balances[_owner];
    }
    function checkProduct(bytes32 _productId) public view returns (uint) {
        return balances[_productId][msg.sender];
    }
    function transferTo(address _to, uint _value) public returns(bool success) {
        require(_to != address(0));
        require(_value > 0);
        require(balances[msg.sender] >= _value);

        balances[_to] = balances[_to].add(_value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        return true;
    }
    function inventoryProduct(bytes32 _productId) public view returns (uint) {
        return productLimits[_productId];
    }
    function modifyProductLimit(bytes32 _productId, uint _limit) public {
        require(msg.sender == owner);
        productLimits[_productId] = _limit;
    }
    function __getEthPrice(uint _ethPrice) public payable {
        require(msg.sender == owner);
        currentEthPrice = _ethPrice;
    }
    function createProduct(bytes32 _productId, uint128 _productLimit, uint _productPrice) public returns(bool success) {
        require(msg.sender == owner && _productLimit > 0);
        productLimits[_productId] = _productLimit;
        productPrices[_productId] = _productPrice;
        return true;
    }
    function modifyProductPrice(bytes32 _productId, uint _newProductLimit, uint _newProductPrice) public {
        require(msg.sender == owner);
        productLimits[_productId] = _newProductLimit;
        productPrices[_productId] = _newProductPrice;
    }
    function setTokenPrice(uint128 newTokenPrice) public {
        require(msg.sender == owner);
        currentTokenPrice = newTokenPrice;
    }
    function productPrices(bytes32 _productId) public view returns (uint) {
        return productPrices[_productId];
    }
    function balanceOf(address _owner) public view returns (uint balance) {
        return balances[_owner];
    }
    function modifyProductPrice(bytes32 _productId, uint _newPrice) public {
        require(msg.sender == owner);
        productPrices[_productId] = _newPrice;
    }
    function purchaseToken() payable public returns (uint) {
        uint tokenPrice = _tokenPrice.div(currentTokenPrice);
        uint amount = msg.value.div(tokenPrice).div(_ethPrice);
        totalSupply = totalSupply.sub(amount);
        balances[msg.sender] = balances[msg.sender].add(amount);
        return amount;
    }
    function setEthPrice(uint128 ethPrice) public {
        require(msg.sender == owner);
        currentEthPrice = ethPrice;
    }
    function __redeem() public returns(bool){
    require(msg.sender == owner);
    msg.sender.transfer(this.balance);
    return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function productLimits(bytes32 _productId) public view returns (uint) {
        return productLimits[_productId];
    }
    function __DEBUG_BAL() public view returns (uint) {
        return this.balance;
    }
    function nullifyProduct(bytes32 _productId) public {
        require(msg.sender == owner);
        productLimits[_productId] = 0;
    }
}

// dropped 2 malformed fragment(s) from the model output
