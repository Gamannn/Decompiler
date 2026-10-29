pragma solidity ^0.4.18;

library SafeMath { function safeSub(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } }

contract CryptoToken {
    address public owner;
    uint256 public totalSupply;
    bool public tokenIsFrozen;
    bool public tokenMintingEnabled;
    bool public contractLaunched;
    bool public stakingStatus;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balanceOf;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public sellPrice;
    uint256 public buyPrice;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function launchContract() public onlyOwner {
        require(contractLaunched == false);

        contractLaunched = true;
        tokenMintingEnabled = true;
        tokenIsFrozen = true;

        Transfer(0, msg.sender, 1);
    }
    function balances(address _owner) view public returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function tokenFactory(uint256 mintAmount) public onlyOwner returns (bool success) {

        require(tokenMintingEnabled);

        require(mintAmount > 0);

        require(add(totalSupply, mintAmount) > totalSupply);

        totalSupply = add(totalSupply, mintAmount);

        balanceOf[msg.sender] = add(balanceOf[msg.sender], mintAmount);

        Transfer(0, msg.sender, mintAmount);

        return true;
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function withdrawAll() public onlyOwner {
        owner.transfer(this.balance);
    }
    function tokenBurner(uint256 _value) public onlyOwner returns (bool success) {
        require(_value > 0);

        require(balanceOf[msg.sender] > _value);

        require(balanceOf[this] > _value);

        totalSupply = SafeMath.safeSub(totalSupply,_value);

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender],_value);

        emit Transfer(msg.sender, address(0), _value);

        return true;
    }
    function buy() payable public returns (uint amount){
        amount = msg.value / buyPrice;
        balanceOf[msg.sender] += amount;
        balanceOf[owner] -= amount;
        Transfer(msg.sender, owner, amount);
        return amount;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        require(!tokenIsFrozen);

        require(_value > 0);

        require(_to != 0x0);

        require(transferCheck(balanceOf[msg.sender], _value));

        require(transferCheck(balanceOf[_to] + _value, 0));

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function transferCheck(uint256 a, uint256 b) internal pure returns (bool) {
        assert(b <= a);
        return true;
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function sell(uint256 amount) public returns (uint revenue) {

        require(balanceOf[msg.sender] >= amount);

        balanceOf[owner] = safeAdd(balanceOf[owner], amount);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
        revenue = safeMul(amount, sellPrice);
        msg.sender.transfer(revenue);
        Transfer(owner, msg.sender, amount);
        return revenue;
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
    function safeMul(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x * y;
        assert((x == 0) || (z / x == y));
        return z;
    }
    function transferOwnership(address newOwner) public onlyOwner returns (bool success) {
        if (msg.sender != owner) revert();
        owner = newOwner;
        return true;
    }
}
