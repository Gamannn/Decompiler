pragma solidity ^0.4.11;

interface UpgradeAgent { function isUpgradeAgent() external; }

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract CoincoreNetwork {
    function forwardFunds() external onlyOwner;
    using SafeMath for uint256;
    string public constant name = "Concordia Ventures Stabilcoin";
    string public constant symbol = "CVEN";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public mintedTokens;
    uint256 public totalUpgraded;
    address public owner;
    address public ethFundMain;
    address public upgradeAgent;
    bool public stopped = false;
    bool public lockstatus = false;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    mapping (address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    event Mint(address receiver, uint amount);
    event MintFinished();
    event Burn(address burner, uint balance);
    event Upgrade(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier canMint() {
        require(!stopped);
        _;
    }
    modifier canUpgrade() {
        require(lockstatus);
        _;
    }
    modifier canTransfer() {
        if(locked[msg.sender] == true) revert();
        else _;
    }

    function () payable external {
        require(lockstatus == false,"Crowdale is stopping");
        forwardFunds();
    }
    function approve(address _spender, uint256 _value) public canUpgrade returns (bool success) {
        require((_value != 0) && (balances[msg.sender] >= _value));
        require(!lockstatus);

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) canUpgrade canTransfer returns (bool success) {
        require(_to != 0x0);
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        require(!locked[_from]);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        Transfer(_from, _to, _value);
        return true;
    }
    function burn(uint256 _value) returns (bool success) {
        require(_value <= balances[msg.sender]);
        require(locked[msg.sender] == false);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
        return true;
    }
    function upgrade(uint256 _value) public {
        if (_value == 0) throw;
        if (_value > balances[msg.sender]) throw;
        if (upgradeAgent == 0) throw;
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalUpgraded = totalUpgraded.add(_value);
        Upgrade(msg.sender, upgradeAgent, _value);
        Transfer(msg.sender, 0x0, _value);
    }
    function haltTokenTransferFromAddress(address target) onlyOwner {
        locked[target] = true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint256 _value) returns (bool success) {
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        require(locked[_from] == false);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(_from, _value);
        return true;
    }
    function startTransferToken() external onlyOwner {
        require(lockstatus);
        lockstatus = false;
    }
    function withdrawTokens() external {
        require(msg.sender == owner);
        uint256 etherBalance = this.balance;
        balances[owner] = balances[owner].add(etherBalance);
        balances[this] = 0;
        Transfer(this, owner, etherBalance);
    }
    function resumeTokenTransferFromAddress(address _owner) external onlyOwner{
        delete locked[_owner];
    }
    function forwardFunds() external onlyOwner{
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() constant returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint _value) canUpgrade returns (bool success) {
        require(_to != address(0));
        require(_value > 0x0);
        require(_value <= balances[msg.sender]);
        require(!lockstatus);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function haltMintToken () external onlyOwner {
        require(stopped == false);
        stopped = true;
    }
    function resumeMintToken() external onlyOwner {
        require(stopped);

        stopped = false;
    }
    function changeReceiveWallet(address newEthFundMain) onlyOwner {
        require(newEthFundMain != 0x0);
        ethFundMain = newEthFundMain;
    }
    function stopTransferToken() external onlyOwner {
        require(!lockstatus);
        lockstatus = true;
    }
    function setUpgradeAgent(address agent) onlyOwner {
        require(agent != 0x0);
        require(totalUpgraded == 0);

        upgradeAgent = agent;

        if (!UpgradeAgent(upgradeAgent).isUpgradeAgent()) {
            throw;
        }

        if (upgradeAgent == address(this)) {
            throw;
        }

        Upgrade(upgradeAgent, this);
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function assignOwnership(address newowner) onlyOwner {
        require(newowner != 0x0);
        balances[newowner] = balances[owner].add(balances[owner]);
        balances[owner] = 0;
        owner = newowner;
        Transfer(owner, newowner, balances[newowner]);
    }
    function manualMint(address target, uint256 amount) onlyOwner canUpgrade {
        doMint(target, amount);
    }
    function doMint(address target, uint256 amount) internal {

        require(target != 0x0);

        require(amount > 0);

        balances[target] = balances[target].add(amount);
        totalSupply = totalSupply.add(amount);
        mintedTokens = mintedTokens.add(amount);
        Mint(owner, amount);
        Mint(this, amount);
    }
}

