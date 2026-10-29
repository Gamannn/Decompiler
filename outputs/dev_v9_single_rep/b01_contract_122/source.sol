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

    function isUpgradeAgent() public constant returns (bool) {
        return true;
    }

    function upgradeFrom(address _from, uint256 _value) public payable returns (bool);

}

contract CVC {
    using SafeMath for uint256;
    string public constant name = "Concordia Ventures Stablecoin";
    string public constant symbol = "CVE";
    uint8 public constant decimals = 18;
    uint public _totalsupply = 100000000000000000000000000;
    uint public mintedTokens = 0;
    uint public totalUpgraded = 0;
    address public owner;
    address public ethFundMain;
    address public upgradeAgent;
    bool public stopped = false;
    bool public lockstatus = true;
    mapping(address => uint) public balances;
    mapping(address => mapping (address => uint)) public allowed;
    mapping(address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    event Minting(address receiver, uint amount);
    event Burnt(uint amount);
    event Upgraded(address publicAccount, uint balance);
    modifier onlyOwner() {
       require(msg.sender == owner);
       _;
    }
    modifier canMint(){
        require(!stopped);
        _;
    }
    modifier canTransfer(address _sender){
        require(!stopped);
        require(!locked[_sender]);
        _;
    }

    function () payable canMint{
        forwardFunds();
    }
    function approve(address _spender, uint _value) public canTransfer(msg.sender) returns (bool success) {
       require((_value != 0) && (allowed[msg.sender][_spender] != 0));
       allowed[msg.sender][_spender] = _value;
       Approval(msg.sender, _spender, _value);
       return true;
    }
    function totalSupply() constant returns (uint supply) {
        return _totalsupply;
    }
    function transferFrom(address _from, address _to, uint _value)public returns (bool success) {
       require(_to != 0x0);
    require(lockstatus==false);
       require(_value <= balances[_from]);
       require(_value <= allowed[_from][msg.sender]);
       require(locked[_from]==false);

       balances[_from] = balances[_from].sub(_value);
       allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
       balances[_to] = balances[_to].add(_value);
       Transfer(_from, _to, _value);
       return true;
     }
    function burn(uint _amount) public returns (bool success) {
        require(_amount <= balances[msg.sender]);
        require(locked[msg.sender] == false);
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        _totalsupply = _totalsupply.sub(_amount);
        Burnt(_amount);
        return true;
    }
    function upgrade(uint _amount) public{
        require(_amount != 0);
        require(_amount <= balances[msg.sender]);

        if (upgradeAgent == 0x0) {
            throw;
        } else {
            balances[msg.sender] = balances[msg.sender].sub(_amount);
            _totalsupply = _totalsupply.sub(_amount);
            totalUpgraded = totalUpgraded.add(_amount);
            upgradeAgent.upgradeFrom(msg.sender,_amount);
            Upgraded(msg.sender, _amount);
            Transfer(msg.sender,0x0,_amount);
        }
    }
    function haltTokenTransferFromAddress(address _addr) external onlyOwner{
        locked[_addr] = true;
    }
    function balanceOf(address _owner) constant returns (uint balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint _value) returns (bool success) {
        require(balances[_from] >= _value);
        require(_value <= allowed[_from][msg.sender]);
        require(locked[_from]==false);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        _totalsupply = _totalsupply.sub(_value);
        Burnt(_value);
        return true;
    }
    function startTransferToken() external onlyOwner{
        require(lockstatus);
        lockstatus = false;
    }
    function withdrawTokens() external {
    require(msg.sender == owner);
          uint balance = balances[this];
          balances[owner] = balances[this].add(balances[owner]);
          balances[this] = 0;
          Transfer(this, owner, balance);

      }
    function resumeTokenTransferFromAddress(address _owner) external onlyOwner{
        delete locked[_owner];
    }
    function forwardFunds() external onlyOwner{
        ethFundMain.transfer(this.balance);
    }
    function transfer(address _to, uint _value) canTransfer(msg.sender) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function haltMintToken() external onlyOwner{
    require(!lockstatus);
          lockstatus = true;
      }
    function resumeMintToken() external onlyOwner{
    require(lockstatus);

    lockstatus=false;
    }
    function changeReceiveWallet(address newWallet) onlyOwner{
       require(newWallet != 0x0);
       ethFundMain = newWallet;
    }
    function stopTransferToken() onlyOwner{
        require(!lockstatus);
        lockstatus = true;
    }
    function setUpgradeAgent(address agent) public onlyOwner {
        require(agent != 0x0);
        require(totalUpgraded == 0);
        UpgradeAgent upgAgent = UpgradeAgent(agent);
        require(upgAgent.isUpgradeAgent());
        require(upgAgent.upgradeFrom(this, balances[this]) == this);
        Upgraded(address(0), balances[address(0)]);
        upgradeAgent = agent;
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) onlyOwner{
       require( newOwner != 0x0);
       uint senderBalance=balances[owner];
       balances[newOwner] = (balances[newOwner]).add(balances[owner]);
       balances[owner]=0;
       owner = newOwner;
       Transfer(owner,newOwner,senderBalance);

    }
    function manualMint(address receiver, uint256 amount) onlyOwner canMint{
        super.mint(receiver,amount);
    }
}

