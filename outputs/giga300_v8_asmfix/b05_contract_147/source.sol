pragma solidity ^0.4.18;

contract CryptoBlox {
    address public owner;
    uint256 public totalSupply;
    bool public tokenIsFrozen;
    string public name;
    string public symbol;
    uint8 public decimals;
    bool public tokenMintingEnabled;
    bool public contractLaunched;
    bool public stakingStatus;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balanceOf;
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
    function launchContract() external onlyOwner {

    require(!contractLaunched);

    tokenMintingEnabled = true;
    tokenIsFrozen = false;
    contractLaunched = true;

    Transfer(0xB733E6A60F8BBFac7C0E4EF184F7ABD0DCa1f382, msg.sender, 1);
    }
    function balances(address _owner) constant returns (uint256 balance) {
    return balanceOf[_owner];
    }
    function sellPrice() public constant returns (uint256 sellPrice) {
        return sellPrice;
    }
    function tokenFactory(uint256 _mintedAmount) public onlyOwner returns (bool success) {
        return createTokens(_mintedAmount);
    }
    function createTokens(uint256 _mintedAmount) internal returns (bool success) {

        require(tokenMintingEnabled);

        require(_mintedAmount > 0);

        require(add(totalSupply, _mintedAmount) > totalSupply);

        require(add(totalSupply, _mintedAmount) <= totalSupply);

        totalSupply = add(totalSupply, _mintedAmount);

        balanceOf[msg.sender] = add(balanceOf[msg.sender], _mintedAmount);

        Transfer(0, msg.sender, _mintedAmount);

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
    function buyPrice() public constant returns (uint256 rate) {
        return buyPrice;
    }
    function tokenBurner(uint256 _amount) public onlyOwner returns (bool success){
        require(_amount > 0);
        require(sub(totalSupply,_amount) > 0);
        require(balanceOf[msg.sender] > _amount);
        require(add(balanceOf[msg.sender], -_amount) > 0);

        totalSupply = sub(totalSupply,_amount);
        balanceOf[msg.sender] = add(balanceOf[msg.sender],-_amount);
        Transfer(msg.sender, 0, _amount);
        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function buy() payable public returns (uint amount){
        amount = msg.value / sellPrice();
        balanceOf[msg.sender] = add(balanceOf[msg.sender], amount);
        balanceOf[owner] = add(balanceOf[owner],sub(amount,msg.value));
        Transfer(owner, msg.sender, amount);
        return amount;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        return super.transfer(_to, _value);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function sell(uint256 amount) {
    require(balanceOf[msg.sender] >= amount);

    balanceOf[owner] = safeAdd(balanceOf[owner], amount);
    balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
    var eth = safeMul(amount, sellPrice());
    msg.sender.transfer(eth);
    Transfer(msg.sender, owner, amount);
          }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
      uint256 c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
      uint256 c = a * b;
      assert(a == 0 || c / a == b);
      return c;
    }
    function transferOwnership(address newOwner) onlyOwner public returns (bool success){
        require(newOwner != msg.sender);
        owner = newOwner;
        return true;
    }
}

