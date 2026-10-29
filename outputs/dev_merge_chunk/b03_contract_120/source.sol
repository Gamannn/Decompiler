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

contract Escrow {
    using SafeMath for uint256;
    address owner;
    bool initialized;
    uint256 amountDeposited;
    uint256 amountRefunded;
    uint256 amountReleased;
    mapping(address => uint256) deposits;
    enum State {Active, Refunded, Released}
    State state;
    event Deposit(address indexed sender, uint256 value);
    event Withdrawal(address indexed receiver, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier atState(State _state) {
        require(state == _state);
        _;
    }
    modifier notAtState(State _state) {
        require(state != _state);
        _;
    }
    function Escrow(address _owner) {
        owner = _owner;
    }
    function deposit() payable {
        require(!initialized);
        deposits[msg.sender] = deposits[msg.sender].add(msg.value);
        amountDeposited = amountDeposited.add(msg.value);
        Deposit(msg.sender, msg.value);
    }
    function releaseFunds() onlyOwner atState(State.Active) {
        require(amountReleased < amountDeposited);
        amountReleased = amountReleased.add(deposits[msg.sender]);
        amountRefunded = amountRefunded.add(deposits[msg.sender]);
        deposits[msg.sender] = 0;
        Withdrawal(msg.sender, deposits[msg.sender]);
        if (amountReleased == amountDeposited) {
            state = State.Released;
        }
    }
    function refundFunds() onlyOwner atState(State.Active) {
        require(amountRefunded < amountDeposited);
        amountRefunded = amountRefunded.add(deposits[msg.sender]);
        amountReleased = amountReleased.add(deposits[msg.sender]);
        deposits[msg.sender] = 0;
        Withdrawal(msg.sender, deposits[msg.sender]);
        if (amountRefunded == amountDeposited) {
            state = State.Refunded;
        }
    }
}

contract TokenManager {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public maxTotalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function TokenManager(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply, uint256 _maxTotalSupply) {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        maxTotalSupply = _maxTotalSupply;
        balances[msg.sender] = totalSupply;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(_to != address(0));
        require(_value > 0 && balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(_to != address(0));
        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function mint(address _to, uint256 _amount) onlyOwner returns (bool) {
        require(maxTotalSupply >= totalSupply.add(_amount));
        totalSupply = totalSupply.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Transfer(0x0, _to, _amount);
        return true;
    }
    function burn(address _from, uint256 _amount) onlyOwner returns (bool) {
        require(totalSupply >= _amount);
        totalSupply = totalSupply.sub(_amount);
        balances[_from] = balances[_from].sub(_amount);
        Transfer(_from, 0x0, _amount);
        return true;
    }
    function currentState() constant returns (uint8) {
        return currentState;
    }
    function TOKEN_SUPPLY_LIMIT() constant returns (uint256) {
        return TOKEN_SUPPLY_LIMIT;
    }
    function tokenManager() constant returns (TokenManager) {
        return tokenManager;
    }
    function crowdsaleManager() constant returns (address) {
        return crowdsaleManager;
    }
    function getCurrentState() constant returns (uint8) {
        return currentState;
    }
    function setCrowdsaleManager(address _crowdsaleManager) external {
        require(msg.sender == crowdsaleManager);
        require(currentState <= CLOSED_STATE);
        crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() constant returns (address) {
        return crowdsaleManager;
    }
    function withdrawEther() external {
        require(msg.sender == crowdsaleManager);
        if (this.balance > 0) {
            escrow.call({value: this.balance});
        }
    }
    function setTokenManager(TokenManager _tokenManager) external {
        require(msg.sender == crowdsaleManager);
        tokenManager = _tokenManager;
    }
    function PRICE() constant returns (uint256 price) {
        return PRICE;
    }
    function getPrice() constant returns (uint256 price) {
        return PRICE;
    }
    function setPresaleState(uint8 _newState) external {
        require(msg.sender == crowdsaleManager);
        require(currentState == 0 && (_newState == PRE_SALE_STATE || _newState == ICO_STATE) ||
                currentState == PRE_SALE_STATE && (_newState == ICO_STATE || _newState == CLOSED_STATE) ||
                currentState == ICO_STATE && _newState == CLOSED_STATE);
        require(tokenManager != address(0));

        currentState = _newState;
        CrowdsaleStarted();
    }
    function getTokenManager() external constant returns (TokenManager) {
        return tokenManager;
    }
    function burnTokens(address _burner) external {
        require(msg.sender == crowdsaleManager);
        require(currentState == CLOSED_STATE);
        uint256 tokensToBurn = balanceOf[_burner];
        require(tokensToBurn != 0);
        balanceOf[_burner] = 0;
        totalSupply -= tokensToBurn;
        TokensBurnt(_burner, tokensToBurn);
        if (totalSupply == 0) {
            currentState = PRE_SALE_STATE;
            CrowdsaleClosed();
        }
    }
    function getTotalSupply() external constant returns (uint256) {
        return totalSupply;
    }
    function escrow() external constant returns (Escrow) {
        return Escrow(escrow);
    }
    function buyTokens(address beneficiary) payable {
        require(currentState == PRE_SALE_STATE);
        require(msg.value != 0);
        uint256 amount = msg.value.mul(PRICE).mul(DECIMALS);
        require(totalSupply.add(amount) <= TOKEN_SUPPLY_LIMIT);
        balanceOf[beneficiary] += amount;
        totalSupply += amount;
        TokensBought(beneficiary, amount);
    }
}

