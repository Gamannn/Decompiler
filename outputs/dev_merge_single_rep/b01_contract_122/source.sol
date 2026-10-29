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

contract Covenants {
    using SafeMath for uint256;
    string public constant name = "Codiac Ventures Stabilcoin";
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
    modifier canUpgrade() {
        require(getUpgradeState());
        _;
    }
    modifier cannotUpgrade() {
        require(!getUpgradeState());
        _;
    }
    modifier stopInEmergency {
        if (!stopped) {
            _;
        } else {
            throw;
        }
    }
    modifier onlyInEmergency {
        if (stopped) {
            _;
        } else {
            throw;
        }
    }
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            throw;
        }
        _;
    }

    function getUpgradeState() private constant returns (bool) {
        return this != upgradeAgent && address(upgradeAgent) != 0x0;
    }
    function () payable external {
        require(lockstatus == false, "Crowdale is stopping");
        forwardFunds();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(lockstatus == false);
        require((_spender != address(0)));
        require(_value <= balances[msg.sender]);
        require(locked[msg.sender] == false);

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
    function burn(uint _value) returns (bool success) {
        require(_value <= balances[msg.sender]);
        require(locked[msg.sender] == false);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
        return true;
    }
    function upgrade(uint256 value) payable canUpgrade {
        require(value <= balances[msg.sender]);
        require(upgradeAgent != 0x0);

        balances[msg.sender] = balances[msg.sender].sub(value);
        totalSupply = totalSupply.sub(value);
        totalUpgraded = totalUpgraded.add(value);
        UpgradeAgent(upgradeAgent).upgradeFrom(msg.sender, value);
        Upgrade(msg.sender, upgradeAgent, value);
        Transfer(msg.sender, 0x0, value);
    }
    function haltTokenTransferFromAddress(address _addr) external onlyOwner {
        locked[_addr] = true;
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
        require(msg.sender == owner,"Only owner is allowed");
        uint256 etherBalance = balances[this];
        balances[owner] = balances[this].add(etherBalance);
        balances[this] = 0;
        Transfer(this, owner, etherBalance);
    }
    function resumeTokenTransferFromAddress(address _owner) external onlyOwner {
        delete locked[_owner];
    }
    function forwardFunds() external onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() constant returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint _value) stopInEmergency returns (bool success) {
        require(_to != address(0));
        require(_value > 0x0);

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
    function changeReceiveWallet(address newEthFundMain) onlyOwner {
        require(newEthFundMain != 0x0);
        ethFundMain = newEthFundMain;
    }
    function stopTransferToken() external onlyOwner {
        require(!lockstatus);
        lockstatus = true;
    }
    function setUpgradeAgent(address agent) external onlyOwner {
        require(agent != 0x0);

        require(totalUpgraded == 0);

        upgradeAgent = agent;

        if (!upgradeAgent(upgradeAgent).isUpgradeAgent()) {

            throw;
        }

        if (UpgradeAgent(upgradeAgent).getCurrentToken() != address(this)) {

            throw;
        }

        Upgrade(upgradeAgent, msg.sender, 0);
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function assignOwnership(address newowner) onlyOwner {
        require(newowner != 0x0);
        var senderBalance = balances[owner];
        balances[newowner] = senderBalance.add(balances[owner]);
        balances[owner] = 0;
        owner = newowner;
        Transfer(msg.sender, owner, balances[owner]);
    }
    function manualMint(address receiver, uint amount) onlyOwner {
        require(!lockstatus,"CrawdleSale is stopping");
        doMint(receiver, amount);
    }
    function doMint(address receiver, uint amount) private {
        require(receiver != 0x0, "Address can not be 0x0");
        require(amount > 0, "Value should larger than 0");

        balances[receiver] = balances[receiver].add(amount);
        totalSupply = totalSupply.add(amount);
        mintedTokens = mintedTokens.add(amount);

        Mint(receiver, amount);
        Transfer(0x0, receiver, amount);
    }
}

