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
    event Launch();

    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function launchContract() public onlyOwner {

        require(contractLaunched == false);

        contractLaunched = true;
        tokenMintingEnabled = true;
        tokenIsFrozen = true;

        Launch();
    }
    function sellPrice() constant returns (uint256 amount) {}
    function tokenFactory(uint256 _mintAmount) public onlyOwner returns (bool success) {
        return super.tokenFactory(_mintAmount);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function withdrawAll() external onlyOwner {
        uint256 etherBalance = this.balance;
        owner.transfer(etherBalance);
    }
    function buyPrice() public constant returns (uint256 rate) {
        return buyPrice;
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
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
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

