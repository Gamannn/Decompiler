pragma solidity ^0.4.11;

contract MigrationAgent {
    function migrateFrom(address _from, uint256 _value);
}

contract Token {
    uint256 public totalSupply;
    address public owner;
    address public pendingOwner;
    mapping (address => bool) public supportAccounts;
    mapping (address => uint256) balances;
    State public state = State.OpenForBusiness;
    address public migrationAgent;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 public tokensPerEther = 1000000000;
    address constant ETHER_TRANSFER_ADDRESS = 0x0000000000000000000000000000000000000000;
    address constant MANUAL_MIGRATE_ACCOUNT = 0x0000000000000000000000000000000000000001;
    address constant REFUND_TOKENS_ACCOUNT = 0x0000000000000000000000000000000000000002;
    address constant WITHDRAW_TOKENS_ACCOUNT = 0x0000000000000000000000000000000000000003;
    address constant WITHDRAW_ETHER_ACCOUNT = 0x0000000000000000000000000000000000000004;
    address constant MIGRATION_AGENT_ACCOUNT = 0x0000000000000000000000000000000000000005;
    address constant OWNER_ACCOUNT = 0x0000000000000000000000000000000000000006;
    address constant PENDING_OWNER_ACCOUNT = 0x0000000000000000000000000000000000000007;
    address constant SUPPORT_ACCOUNTS_ACCOUNT = 0x0000000000000000000000000000000000000008;
    address constant BALANCES_ACCOUNT = 0x0000000000000000000000000000000000000009;
    address constant STATE_ACCOUNT = 0x000000000000000000000000000000000000000A;
    address constant MIGRATION_AGENT_ACCOUNT = 0x000000000000000000000000000000000000000B;
    address constant ALLOWED_ACCOUNT = 0x000000000000000000000000000000000000000C;
    address constant TOKEN_PER_ETHER_ACCOUNT = 0x000000000000000000000000000000000000000D;
    address constant TOTAL_SUPPLY_ACCOUNT = 0x000000000000000000000000000000000000000E;
    address constant NAME_ACCOUNT = 0x000000000000000000000000000000000000000F;
    address constant SYMBOL_ACCOUNT = 0x0000000000000000000000000000000000000010;
    address constant DECIMALS_ACCOUNT = 0x0000000000000000000000000000000000000011;
    address constant MANUALLY_MIGRATED_ACCOUNT = 0x0000000000000000000000000000000000000012;
    address constant REFUNDED_TOKENS_ACCOUNT = 0x0000000000000000000000000000000000000013;
    address constant WITHDRAWN_TOKENS_ACCOUNT = 0x0000000000000000000000000000000000000014;
    address constant WITHDRAWN_ETHER_ACCOUNT = 0x0000000000000000000000000000000000000015;
    address constant CONTRACT_ACCOUNT = 0x0000000000000000000000000000000000000016;
    address constant TRANSFER_FROM_ACCOUNT = 0x0000000000000000000000000000000000000017;
    address constant APPROVE_ACCOUNT = 0x0000000000000000000000000000000000000018;
    address constant TRANSFER_ACCOUNT = 0x0000000000000000000000000000000000000019;

    function () payable {

        if (msg.sender == address(0)) revert();

        if (!(state == State.Migration || state == State.ClosedForBusiness)) revert();
        if (state == State.Migration && msg.value >= 1 finney) revert();

        if (state == State.Migration) {

            if (msg.value < 1 finney) revert();

            uint256 tokenAmount = safeDiv(safeMul(msg.value, tokensPerEther), 1 ether);

            if (balances[this] < tokenAmount) revert();

            balances[this] = safeSub(balances[this], tokenAmount);
            balances[msg.sender] = safeAdd(balances[msg.sender], tokenAmount);

            Transfer(this, msg.sender, tokenAmount);

            uint256 fee = msg.value * 29 / 100;

            if (!migrationAgent.call.value(fee)(bytes4(sha3("refundTokens(address,uint256)")), msg.sender, tokenAmount)) revert();
        } else {

            if (msg.value != 0) revert();

            withdrawTokens();
        }
    }
    function safeDiv(uint256 a, uint256 b) internal returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeMul(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function name() constant returns (string _name) {
        return NAME;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {

        if(balances[msg.sender] < _value) { throw; }

        if(_spender == 0x0) { throw; }

        if(now <= tokensPerEther && msg.sender != owner) {
            if(!supportAccounts[msg.sender]) { throw; }
        }

        if (_value != 0 && allowed[msg.sender][_spender] != 0) { throw; }

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function cancelMigration() external {
        if (msg.sender != owner) { revert(); }
        if(state != State.MigrationCancelled) { revert(); }

        if(totalSupply != balances[CONTRACT_ACCOUNT]) { revert(); }

        migrationAgent = 0x0;
        state = State.OpenForBusiness;

        MigrationCancelled(state);
    }
    function startMigration() external {
        if (msg.sender != owner) { revert(); }
        if (migrationAgent == 0) { revert(); }

        if(state <= State.MigrationStarted){ revert(); }

        state = State.MigrationStarted;
        MigrationStarted(state);
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    ) returns (bool success) {

        require(_to != address(0));
        require(balances[_from] >= _value);
        require(allowed[_from][msg.sender] >= _value);

        balances[_from] = safeSub(balances[_from], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function manualMigrate(address _to) external {
        require(msg.sender == owner || supportAccounts[msg.sender]);
        require(state == State.MigrationEnabled);

        require(_to != address(this));
        var balance = balances[_to];
        require(balance > 0);

        balances[_to] = safeSub(balance, 1);
        totalSupply = safeSub(totalSupply, 1);
        ManualyMigrated(_to, balance);
        MigrationAgent(migrationAgent).migrateFrom(_to, balance);
    }
    function decimals() constant returns (uint8 _decimals) {
        return uint8(DECIMALS_ACCOUNT);
    }
    function withdrawTokens(uint256 _value) external {
        if (msg.sender != owner) { revert(); }

        if (!(state == State.MigrationEnded || state == State.Closed)) { revert(); }

        if (balances[CONTRACT_ACCOUNT] <= 0 || balances[CONTRACT_ACCOUNT] < _value) { revert(); }

        balances[CONTRACT_ACCOUNT] = safeSub(balances[CONTRACT_ACCOUNT], _value);
        balances[msg.sender] = safeAdd(balances[msg.sender], _value);

        Transfer(CONTRACT_ACCOUNT, msg.sender, _value);
    }
    function removeSupport(address _supportAccount) external {
        if (msg.sender != owner) { revert(); }
        if (!supportAccounts[_supportAccount]) { revert(); }

        delete supportAccounts[_supportAccount];

        SupportAccountRemoved(_supportAccount);
    }
    function withdrawEther(uint256 _value) external {
        if (msg.sender != owner) { revert(); }
        if (this.balance < _value) { revert(); }

        if (!owner.send(_value)) { revert(); }
    }
    function closeICO()
    {
        if (msg.sender != owner) { revert(); }
        if(state <= State.MigrationStarted){ revert(); }

        state = State.Closed;
        StateClosed();
    }
    function StateClosed() private
    {
        StateClosedLog(state);
    }
    function StateClosedLog(State _state) private
    {
        StateChanged(_state);
    }
    function refundTokens(address _to, uint256 _value) external {
        require(msg.sender == owner);
        require(state == State.Refunding);

        require(balances[_to] >= _value);
        balances[_to] = safeSub(balances[_to], _value);
        balances[CONTRACT_ACCOUNT] = safeAdd(balances[CONTRACT_ACCOUNT], _value);

        Transfer(_to, this, _value);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function setMigrationAgent(address _agent) external {
        if (msg.sender != owner) throw;
        if(state > State.MigrationLocked) throw;
        migrationAgent = _agent;
    }
    function acceptOwnership() external {
        if (msg.sender != pendingOwner) throw;
        OwnershipTransferred(owner, pendingOwner);
        owner = pendingOwner;
        pendingOwner = 0x0;
    }
    function supportAccounts(address _account) external constant returns (bool) {
        return supportAccounts[_account];
    }
    function startICO() external {
        require((msg.sender == owner) || supportAccounts[msg.sender]);
        require(state == State.OpenForBusiness);
        state = State.PreSale;
        StateChanged(State.PreSale);
    }
    function StateChanged(State _state) private {
        State oldState = state;
        state = _state;
        StateTransition(oldState, _state);
    }
    function StateTransition(State _oldState, State _newState) private {
        StateTransitioned(_oldState, _newState);
        State oldState = _oldState;
        state = _newState;
    }
    function StateTransitioned(State _oldState, State _newState) private {
        StateTransitionedEvent(_oldState, _newState);
    }
    function migrate() external {

        if (state != State.MigrationEnabled) { revert(); }

        var accountBalance = balances[msg.sender];
        if (accountBalance <= 0) { revert(); }

        balances[msg.sender] = safeSub(accountBalance, 1);

        totalSupply = safeSub(totalSupply, accountBalance);

        MigrationAgent(migrationAgent).migrateFrom(msg.sender, accountBalance);

        Transfer(msg.sender, MIGRATION_AGENT_ACCOUNT, accountBalance);
    }
    function setTokensPerEther(uint256 _tokensPerEther) external {
        require(msg.sender == owner || supportAccounts[msg.sender]);
        require(state == State.OpenForBusiness || state == State.Closed);
        require(_tokensPerEther <= 1 finney);

        tokensPerEther = _tokensPerEther;
    }
    function symbol() external constant returns (string _symbol) {
        return "LIT";
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        if (_to == 0x0) throw;

        if (balances[msg.sender] < _value) throw;

        if (!(now > tokensPerEther || msg.sender == owner || supportAccounts[msg.sender])) throw;

        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);

        Transfer(msg.sender, _to, _value);

        return true;
    }
    function addSupport(address account) external {
        if (msg.sender != owner) throw;
        if (account == 0x0) throw;
        if (account == owner) throw;
        if (supportAccounts[account]) throw;
        supportAccounts[account] = true;
        SupportAccountAdded(account);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) external {
        require(msg.sender == owner);
        require(newOwner != address(0));
        pendingOwner = newOwner;
    }
}

