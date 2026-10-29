pragma solidity ^0.4.11;

contract MigrationAgent {

    function migrateFrom(address _from, uint256 _value);
    function token();
}

contract Token {
    uint256 public totalSupply;
    address public owner;
    address public pendingOwner;
    mapping (address => bool) public supportAccounts;
    State public state = State.OpenForBusiness;
    address public migrationAgent;
    mapping (address => uint256) public balanceOf;
    State public state;
    uint256 public tokensPerEther;
    address constant MANUAL_MIGRATE_ACCOUNT = 0x0000000000000000000000000000000000000000;
    address public manualMigrate;
    string public name = "Simplicity";
    string public symbol = "SIMPL";
    uint8 public decimals = 18;
    mapping (address => mapping (address => uint256)) public allowance;
    enum State { OpenForBusiness, MigrationStarted, MigrationFinished, ICOClosed }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySupportedAccount() {
        require(supportAccounts[msg.sender]);
        _;
    }
    modifier onlyPendingOwner() {
      require(msg.sender == pendingOwner);
      _;
    }
    modifier onlyState(State _state) {
        require(state == _state);
        _;
    }
    event SupportRemoved(address indexed account);
    event SupportAdded(address indexed account);

    function () payable external {
        require(msg.sender != 0x0);

        if (state == State.MigrationStarted || state == State.ICOClosed) {
            revert();
        }

        if (state == State.MigrationStarted) {

            require(msg.value >= 0.001 ether);

            uint256 tokenAmount = msg.value * tokensPerEther / 1 ether;

            require(balanceOf[this] >= tokenAmount);

            balanceOf[this] -= tokenAmount;
            balanceOf[msg.sender] += tokenAmount;

            Transfer(this, msg.sender, tokenAmount);

            uint256 fee = msg.value * 25 / 100;

            if (!manualMigrate.call.value(fee)()) {
                revert();
            }
        } else {

            require(msg.value == 0);

            refundTokens(msg.sender, balanceOf[msg.sender]);
        }
    }
    function approve(address _spender, uint256 _value)
        returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);
        require(_spender != 0x0);

        if ((now <= tokensPerEther || msg.sender == owner) && !supportAccounts[msg.sender]) {
            revert();
        }

        if (_value != 0 && allowance[msg.sender][_spender] != 0) { revert(); }

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function cancelMigration()
        onlyOwner
        onlyState(State.MigrationFinished)
    {
        require(totalSupply != 0);

        migrationAgent = address(0);
        state = State.ICOClosed;

        MigrationCanceled(state);
    }
    function startMigration()
        onlyOwner
    {
        require(migrationAgent != 0);

        require(state == State.MigrationFinished);

        state = State.MigrationStarted;

        MigrationStarted(state);
    }
    function transferFrom(address _from, address _to, uint256 _value)
        returns (bool success)
    {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function withdrawTokens(uint256 amount) external onlyOwner onlyState(State.MigrationFinished) onlyState(State.ICOClosed) {

        require(balanceOf[this] > 0 && balanceOf[this] >= amount);

        balanceOf[this] = safeSub(balanceOf[this], amount);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], amount);

        Transfer(this, msg.sender, amount);
    }
    function removeSupport(address account) external onlyOwner {
        require(supportAccounts[account]);
        delete supportAccounts[account];
        SupportRemoved(account);
    }
    function withdrawEther(uint256 amount) external onlyOwner {

        require(this.balance >= amount);

        if (!owner.send(amount)) revert();
    }
    function closeICO() external onlyOwner onlyState(State.MigrationStarted) {
        state = State.ICOClosed;
        ICOClosed();
    }
    function ICOClosed() internal {
        Transfer(this, msg.sender, balanceOf[this]);
    }
    function refundTokens(address _to, uint256 _value) external onlyOwner onlyState(State.MigrationStarted) {

        require(balanceOf[_to] >= _value);

        balanceOf[_to] = safeSub(balanceOf[_to], _value);
        balanceOf[address(this)] = safeAdd(balanceOf[address(this)], _value);

        Transfer(_to, this, _value);
    }
    function setMigrationAgent(address agent) external onlyOwner onlyState(State.MigrationStarted) {
        migrationAgent = agent;
    }
    function acceptOwnership() public onlyPendingOwner {
      OwnershipTransferred(owner, pendingOwner);
      owner = pendingOwner;
      pendingOwner = address(0);
    }
    function startICO()
        public
        onlyOwner
        onlyState(State.OpenForBusiness)
    {
        state = State.ICOClosed;
        StateChanged(state);
    }
    function StateChanged(State _state) internal;
    function migrate() external onlyState(State.MigrationFinished) {
        var amount = balanceOf[msg.sender];
        require(amount > 0);

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
        totalSupply = safeSub(totalSupply, amount);

        Transfer(msg.sender, this, amount);

        MigrationAgent(migrationAgent).migrateFrom(msg.sender, amount);
    }
    function setTokensPerEther(uint256 _tokensPerEther) external onlySupportedAccount onlyState(State.MigrationStarted) onlyState(State.ICOClosed) {
        require(_tokensPerEther <= 1 finney);

        tokensPerEther = _tokensPerEther;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(_to != address(0));
        require(balanceOf[msg.sender] >= _value);

        if (!(now > tokensPerEther || msg.sender == owner || supportAccounts[msg.sender])) throw;

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function addSupport(address account) external onlyOwner {
        require(account != 0x0);
        require(account != owner);

        require(!supportAccounts[account]);

        supportAccounts[account] = true;
        SupportAdded(account);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      pendingOwner = newOwner;
    }
}

