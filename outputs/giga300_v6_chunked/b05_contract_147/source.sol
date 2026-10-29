pragma solidity ^0.4.18;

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

contract CryptoToken {
    address public owner;
    uint256 public totalSupply;
    bool public tokenIsFrozen;
    bool public tokenMintingEnabled;
    bool public contractLaunched;
    bool public stakingStatus;
    string public name;
    string public symbol;
    uint8 public decimals;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public balances;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) public onlyOwner {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function tokenFactory(uint256 _mintAmount) public onlyOwner returns (bool success) {
        return createTokens(_mintAmount);
    }
    function createTokens(uint256 _mintAmount) internal returns (bool success) {

        require(tokenMintingEnabled);

        require(_mintAmount > 0);

        require(add(totalSupply,_mintAmount) > totalSupply);

        require(add(totalSupply,_mintAmount) <= totalSupply);

        totalSupply = add(totalSupply, _mintAmount);

        balances[msg.sender] = add(balances[msg.sender], _mintAmount);

        emit Transfer(0, this, _mintAmount);

        return true;

    }
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function withdrawAll() external onlyOwner {
        uint256 etherBalance = this.balance;
        owner.transfer(etherBalance);
    }
    function tokenBurner(uint256 _amount) public onlyOwner returns (bool success) {
        require(_amount > 0);
        require(sub(totalSupply,_amount) > 0);
        require(balances[msg.sender] > _amount);

        balances[msg.sender] = sub(balances[msg.sender],_amount);
        totalSupply = sub(totalSupply,_amount);

        emit Transfer(msg.sender, address(0), _amount);

        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function buy() payable returns (uint amount){
        amount = msg.value / sellPrice();
        balances[msg.sender] = safeAdd(balances[msg.sender], amount);
        balances[owner] = safeSubtract(balances[owner], amount);
        Transfer(owner, msg.sender, amount);
        return amount;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function safeSubtract(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(!tokenIsFrozen);
        require(_value > 0);
        require(_to != address(0));
        require(sub(balanceOf(msg.sender), _value) >= 0);
        require(add(balanceOf(_to), _value) > balanceOf(_to));

        assert(balanceOf(_to) + _value > balanceOf(_to));

        balances[msg.sender] = sub(balances[msg.sender], _value);
        balances[_to] = add(balances[_to], _value);

        emit Transfer(msg.sender, _to, _value);

        return true;
    }
    function sell(uint256 amount) public returns (uint revenue){
        require(balances[msg.sender] >= amount);

        balances[owner] = SafeMath.add(balances[owner],amount);
        balances[msg.sender] = SafeMath.sub(balances[msg.sender],amount);
        revenue = SafeMath.mul(amount,sellPrice());
        msg.sender.transfer(revenue);
        emit Transfer(msg.sender, owner, amount);
    }
    function transferOwnership(address newOwner) onlyOwner public returns (bool success) {
        require(newOwner != msg.sender);
        owner = newOwner;
        return true;
    }
}

