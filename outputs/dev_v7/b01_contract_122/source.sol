pragma solidity ^0.4.11;

contract CVEN {
    string public constant name = "Concordia Ventures Stabilcoin";
    string public constant symbol = "CVEN";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 0;
    uint256 public mintedTokens = 0;
    uint256 public totalUpgraded = 0;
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
    event Mint(address receiver, uint amount);
    event Burn(address burner, uint balance, uint timestamp);
    event Upgrade(address indexed from, address indexed to, uint value, uint newBalance);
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
    modifier onlyPayloadSize(uint size) {
       if(msg.data.length < size + 4) {
           revert();
       }
       _;
    }

    function getUpgradeState() internal constant returns (bool) {
        return isContract(upgradeAgent) && !stopped;
    }
    function isContract(address _addr) private constant returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function () payable external {
        require(lockstatus == false,"CrowdaleSale is stopping");
        doFallback(msg.sender,msg.value);
    }
    function doFallback(address _from, uint _value) internal {
        require( _from != 0x0, 'Address cant be 0x0');
        require( _value > 0, 'Value should larger than 0');

        balances[_from] = safeAdd(balances[_from], _value);

        totalSupply = safeAdd(totalSupply, _value);
        mintedTokens = safeAdd(mintedTokens, _value);

        Mint(_from, _value);
        Transfer(0x0, _from, _value);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function approve(address _spender, uint _value) public returns (bool success) {
        require(lockstatus == false);

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        require(balances[msg.sender] >= _value);

        require(locked[msg.sender] == false);

        allowed[msg.sender][_spender] = _value;

        Approval(msg.sender, _spender, _value);

        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        require(_to != 0x0, "Receiver can not be 0x0");
        require(lockstatus == false, "Token is locked now");
        require(balances[_from] >= _value, "Source balance is not enough");
        require(allowed[_from][msg.sender] >= _value, "Allowance is not enough");
        require(locked[_from] == false, "From address is locked");

        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);

        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 x, uint256 y) internal pure returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }
    function burn(uint256 _amount) returns (bool success) {
        require(balances[msg.sender] >= _amount);

        require(locked[msg.sender]==false);

        balances[msg.sender] = safeSub(balanceOf(msg.sender), _amount);
        totalSupply = safeSub(totalSupply,_amount);
        Burn(msg.sender, _amount);
        return true;
    }
    function upgrade(uint256 value) external {
        require(value != 0, "Value can not be zero");
        require(balances[msg.sender] >= value, "Balance is not enough");

        require(upgradeAgent != 0x0, "Upgrade agent is not set");

        balances[msg.sender] = safeSub(balanceOf(msg.sender),value);

        totalSupply = safeSub(totalSupply,value);
        totalUpgraded = safeAdd(totalUpgraded,value);

        if (!upgradeAgent.upgradeFrom.value(0)(msg.sender, value)) revert();

        Upgrade(msg.sender, upgradeAgent, value, totalUpgraded);
        Transfer(msg.sender, 0, value);
    }
    function haltTokenTransferFromAddress(address target) external onlyOwner {
        locked[target] = true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(address _from, uint _value) returns (bool success) {
        require(balances[_from] >= _value);

        require(allowed[msg.sender][_from] >= _value);

        require(!locked[_from]);

        balances[_from] = safeSub(balances[_from], _value);
        allowed[msg.sender][_from] = safeSub(allowed[msg.sender][_from], _value);
        totalSupply = safeSub(totalSupply,_value);
        Burn(_from, _value, now);
        return true;
    }
    function startTransferToken() external onlyOwner {
        require(lockstatus);
        lockstatus = false;
    }
    function withdrawTokens() external onlyOwner {
        uint256 etherbalance = this.balance;
        balances[owner] = safeAdd(balances[owner], balances[this]);
        balances[this] = 0;
        Transfer(this, owner, balances[owner]);
    }
    function resumeTokenTransferFromAddress(address _owner) external onlyOwner {
        delete locked[_owner];
    }
    function forwardFunds() external onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() public constant returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint _value) public returns (bool success) {
        require(lockstatus == false);
        require( _to != 0x0);
        require(balances[msg.sender] >= _value);
        require(!locked[msg.sender]);
        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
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
        if (!isContract(upgradeAgent)) {
            revert();
        } else {
            UpgradeAgent upgradeAgentInst = UpgradeAgent(upgradeAgent);
            require(upgradeAgentInst.isUpgradeAgent());
            require(upgradeAgentInst.owner() == msg.sender);

            Upgrade(upgradeAgent, this);
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function assignOwnership(address newowner) onlyOwner {
        require(newowner != 0x0);
        balances[newowner] = safeAdd(balances[newowner], balances[owner]);
        balances[owner] = 0;
        owner = newowner;
        Transfer(msg.sender, newowner, balances[newowner]);
    }
    function manualMint(address target, uint256 amount) external onlyOwner {
        require(lockstatus == false,"CrowdSale is stopping");
        doMint(target, amount);
    }
    function doMint(address _to, uint _amount) internal {

        require( _to != 0x0);

        require( _amount > 0 );

        balances[_to] = safeAdd(balances[_to], _amount);
        totalSupply = safeAdd(totalSupply, _amount);
        mintedTokens = safeAdd(mintedTokens, _amount);

        Mint(_to, _amount);
        Transfer(0x0, _to, _amount);
    }
}

