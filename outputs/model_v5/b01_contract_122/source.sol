pragma solidity ^0.4.11;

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

contract UpgradeAgent {
    uint256 public totalUpgraded;
    function upgradeFrom(address _from, uint256 _value) public;
    function isUpgradeAgent() public constant returns (bool) {
        return true;
    }
}

contract CVEN {
    using SafeMath for uint256;
    string public constant name = "Concordia Ventures Stablecoin";
    string public constant symbol = "CVEN";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public mintedTokens;
    uint256 public totalUpgraded;
    address public owner;
    address public ethFundMain;
    address public upgradeAgent;
    bool public stopped = false;
    bool public lockstatus = true;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    mapping (address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint amount);
    event Approval(address indexed owner, address indexed spender, uint amount);
    event Minting(address indexed to, uint256 amount);
    event Burnt(uint256 amount);
    event Upgraded(address indexed from, address indexed to, uint amount);
    modifier canPay {
        require(msg.value > 0);
        _;
    }
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier ifStopped {
    	require(stopped);
    	_;
    }
    modifier ifStarted {
    	require(!stopped);
    	_;
    }
    modifier onlyUpgradeAgent {
        require(msg.sender == upgradeAgent);
        _;
    }
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function () payable external ifStarted {
    	upgrade(msg.sender, msg.value);
    }
    function approve(address _spender, uint256 _value) whenNotLocked returns (bool success) {
    	if (_value != 0 && allowed[msg.sender][_spender] != 0) throw;
    	if (_value <= 0 ) throw;
    	if ((msg.sender != owner)&&locked[msg.sender]) throw;
    	allowed[msg.sender][_spender] = _value;
    	Approval(msg.sender, _spender, _value);
    	return true;
    }
    function transferFrom(address _from, address _to, uint amount) ifStarted external returns (bool success) {
    require(_to != 0x0);

    require(lockstatus == false);

    require(amount <= balances[_from]);

    require(amount <= allowed[_from][msg.sender]);

    require(locked[_from] == false);

    balances[_from] = balances[_from].sub(amount);

    allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(amount);

    balances[_to] = balances[_to].add(amount);

    Transfer(_from, _to, amount);

    return true;
    }
    function burn(uint256 _amount) returns (bool success) {
    require(_amount <= balances[msg.sender]);
    require(!locked[msg.sender]);

    balances[msg.sender] = balances[msg.sender].sub(_amount);

    totalSupply = totalSupply.sub(_amount);

    Burnt(_amount);

    return true;
    }
    function upgrade(uint256 value) external {
        require(value != 0);
        require(value <= balances[msg.sender]);
        require(upgradeAgent != 0x0);

        balances[msg.sender] = balances[msg.sender].sub(value);
        totalSupply = totalSupply.sub(value);
        totalUpgraded = totalUpgraded.add(value);
        UpgradeAgent(upgradeAgent).upgradeFrom(msg.sender, value);

        Upgraded(msg.sender, upgradeAgent, value);
        Transfer(msg.sender, 0x0, value);
    }
    function haltTokenTransferFromAddress(address _lockaddress) onlyOwner {
    	lockstatus = true;
    	locked[_lockaddress] = true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint256 _amount) returns (bool success) {
    require(_amount <= balances[_from]);
    require(_amount <= allowed[_from][msg.sender]);
    require(locked[_from] == false);

    balances[_from] = balances[_from].sub(_amount);
    allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
    totalSupply = totalSupply.sub(_amount);
    Burnt(_amount);

    return true;
    }
    function startTransferToken () onlyOwner ifStopped {
    	lockstatus = false;
    }
    function withdrawTokens() external onlyOwner {
    	uint256 remanentBalance = balances[address(this)];
    	balances[owner] = balances[owner].add(remanentBalance);
    	balances[address(this)] = 0;
    	Transfer(address(this), owner, remanentBalance);
    }
    function resumeTokenTransferFromAddress(address _lockAddress) onlyOwner {
    	lockstatus = false;
    	delete locked[_lockAddress];
    }
    function forwardFunds() external onlyOwner {
    	ethFundMain.transfer(this.balance);
    }
    function _totalsupply() constant returns (uint256 total_Supply) {
        total_Supply = totalSupply;
    }
    function transfer(address _to, uint256 _amount) ifStarted returns (bool success) {
    require(!lockstatus);

          require( _to != 0x0);
    require(_amount <= balances[msg.sender]);
    require(!locked[msg.sender]);

          balances[msg.sender] = balances[msg.sender].sub(_amount);
          balances[_to] = balances[_to].add(_amount);
          Transfer(msg.sender, _to, _amount);
          return true;
      }
    function haltMintToken() external onlyOwner ifStarted {
    	stopped = true;
    }
    function resumeMintToken() onlyOwner {
    	if(lockstatus) revert();
    	lockstatus = false;
    }
    function changeReceiveWallet(address newWallet) onlyOwner {
    	require(newWallet != 0x0);
    	ethFundMain = newWallet;
    }
    function stopTransferToken() onlyOwner ifStarted {
    	lockstatus = true;
    }
    function setUpgradeAgent(address agent) onlyOwner public {
        require(agent != 0x0);

        require(totalUpgraded == 0);
        UpgradeAgent upgradeAgent = UpgradeAgent(agent);

        require(upgradeAgent.originalCap() == totalSupply);
        require(upgradeAgent.isWhitelisted(this));
        locked[upgradeAgent] = true;
        Upgraded(agent, msg.sender, totalSupply);
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
      return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));

        balances[newOwner] = balances[newOwner].add(balances[owner]);
        balances[owner] = 0;
        owner = newOwner;
        Transfer(owner, newOwner, balances[newOwner]);
    }
    function manualMint(address receiver, uint256 amount) onlyOwner ifStarted {
    	if(lockstatus) revert();
    	doMint(receiver,amount);
    }
    function doMint(address receiver, uint256 amount) internal {
    	require(receiver != address(0));
    	require(amount > 0);

    	balances[receiver] = balances[receiver].add(amount);
    	totalSupply = totalSupply.add(amount);
    	mintedTokens = mintedTokens.add(amount);
    	Minting(receiver, amount);
    	Transfer(0, receiver, amount);
    }
}
