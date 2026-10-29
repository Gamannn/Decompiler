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

contract CVEN {
    event UpgradedMessage(uint256);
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
    bool public lockstatus = true;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    mapping (address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    event Mint(address indexed to, uint256 amount);
    event MintFinished();
    event Upgrade(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier canUpgrade() {
        require(getUpgradeState());
        _;
    }
    modifier stopInEmergency {
        require(!stopped);
        _;
    }
    modifier onlyInEmergency {
        require(stopped);
        _;
    }
    modifier onlyPayloadSize(uint size) {
       if(msg.data.length < size + 4) {
           revert();
       }
       _;
    }

    function getUpgradeState () public constant returns(bool) {
        return lockstatus;
    }
    function () payable external {
        require(lockstatus == false,"Crowdale is stopping");
        forwardFunds();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
    require(lockstatus == false,"Token is locked now");
    require((_spender != address(0)), 'Address cannot be 0x0');
    require(_value <= balances[msg.sender]);
    require(locked[msg.sender] == false,'Sender address is locked');

    allowed[msg.sender][_spender] = _value;
    Approval(msg.sender, _spender, _value);
    return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
    require(_to != 0x0);

    require(lockstatus == false);

    require(balances[_from] >= _value);

    require(allowed[_from][msg.sender] >= _value);

    require(locked[_from] == false);

    balances[_from] = balances[_from].sub(_value);
    allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(_from, _to, _value);
    return true;
    }
    function burn(uint256 _value) returns (bool success) {
        require(_value <= balances[msg.sender]);
        require(locked[msg.sender] == false);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(burner, _value);
        return true;
    }
    function upgrade(uint256 value) public {
        require(value != 0);
        require(value <= balances[msg.sender]);
        require(upgradeAgent != 0x0);

        balances[msg.sender] = balances[msg.sender].sub(value);
        totalSupply = totalSupply.sub(value);
        totalUpgraded = totalUpgraded.add(value);
        Upgrade(upgradeAgent, msg.sender, value);
        Transfer(msg.sender, 0, value);
    }
    function haltTokenTransferFromAddress(address _addr) external onlyOwner {
        locked[_addr] = true;
    }
    function balanceOf(address who) constant returns (uint256);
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
    function startTransferToken() external onlyOwner{
        require(lockstatus);
        lockstatus = false;
    }
    function withdrawTokens() external onlyOwner {
        uint256 remanentBalance = balances[this];
        balances[owner] = balances[this].add(balances[this]);
        balances[this] = 0;
        Transfer(this, owner, remanentBalance);
    }
    function resumeTokenTransferFromAddress(address _addr) external onlyOwner {
        delete locked[_addr];
    }
    function forwardFunds() public onlyOwner{
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() constant returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint _value) public returns (bool success) {
    require(lockstatus == false,"Token is locked now");
    require( _to != 0x0, 'Receiver can not be 0x0');
    require(_value <= balances[msg.sender]);
    require(!locked[msg.sender]);

    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);

    Transfer(msg.sender, _to, _value);
    return true;
    }
    function haltMintToken() external onlyOwner {
        require(lockstatus == false);
        lockstatus = true;
    }
    function resumeMintToken() external onlyOwner {
        require(lockstatus);
        lockstatus = false;
    }
    function changeReceiveWallet(address newWallet) onlyOwner {
         require(newWallet != 0x0);
         ethFundMain = newWallet;
    }
    function stopTransferToken() external onlyOwner {
    require(lockstatus == false);
    lockstatus = true;
    }
    function setUpgradeAgent(address agent) external onlyOwner {
        require(agent != 0x0);
        require(totalUpgraded == 0);
        upgradeAgent = agent;

        if (!UpgradeAgent(upgradeAgent).isUpgradeAgent()) {
            throw;
        }

        if (upgradeAgent != address(this)) {
            throw;
        }

        UpgradedMessage("This is not a right agent");
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
      return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) onlyOwner {
    require(newOwner != 0x0);
    uint256 balance = balances[owner];
    balances[newOwner] = balances[newOwner].add(balance);
    balances[owner] = 0;
    owner = newOwner;
    Transfer(msg.sender, newOwner);
    }
    function manualMint(address receiver, uint256 amount) onlyOwner {
         require(!lockstatus,"CordSale is stopping");
         super.mint(receiver, amount);
    }
}

