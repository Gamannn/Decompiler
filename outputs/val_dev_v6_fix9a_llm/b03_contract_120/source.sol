pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Escrow {
    using SafeMath for uint256;
    address private _owner;
    uint256 private _totalAmount;
    uint256 private _amountPaid;
    mapping(address => uint256) private _balances;
    State private _state;
    enum State {Active, Closed, Refunded}
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier validState(State _expectedState) {
        require(_state == _expectedState);
        _;
    }
    modifier activeOnly() {
        require(_state == State.Active);
        _;
    }
    modifier closedOnly() {
        require(_state == State.Closed);
        _;
    }
    modifier refundedOnly() {
        require(_state == State.Refunded);
        _;
    }
    modifier canRefund() {
        require(_amountPaid < _totalAmount);
        _;
    }
    modifier canClose() {
        require(_amountPaid == _totalAmount);
        _;
    }
    modifier canTransfer(address _to) {
        require(_balances[msg.sender] > 0 && _balances[_to].add(_balances[msg.sender]) <= _balances[_to]);
        _;
    }
    modifier canReceive() {
        require(_state != State.Closed);
        _;
    }
    modifier refundable() {
        require(_amountPaid < _totalAmount);
        _;
    }
    modifier nonRefundable() {
        require(_amountPaid == _totalAmount);
        _;
    }
    modifier onlyEscrow() {
        require(msg.sender == address(this));
        _;
    }
    modifier onlyOwnerOrEscrow() {
        require(msg.sender == _owner || msg.sender == address(this));
        _;
    }
    event Burn(address indexed burner, uint256 value);

    function totalAmount() public view returns (uint256) {
        return _totalAmount;
    }
    function amountPaid() public view returns (uint256) {
        return _amountPaid;
    }
    function balances(address _who) public view returns (uint256) {
        return _balances[_who];
    }
    function state() public view returns (State) {
        return _state;
    }
    function setTotalAmount(uint256 _value) external onlyOwner {
        _totalAmount = _value;
    }
    function setState(State _newState) external onlyOwner {
        _state = _newState;
    }
    function receiveFunds(address _from, uint256 _value) external payable onlyOwner {
        _balances[_from] = _balances[_from].add(_value);
        _amountPaid = _amountPaid.add(_value);
    }
    function release(address _to, uint256 _value) external onlyOwner activeOnly canTransfer(_to) {
        _balances[_to] = _balances[_to].sub(_value);
        _balances[address(this)] = _balances[address(this)].add(_value);
        _amountPaid = _amountPaid.sub(_value);
    }
    function close() external onlyOwner canClose {
        _state = State.Closed;
    }
    function refund() external onlyOwner canRefund {
        _state = State.Refunded;
    }
    function refundTo(address _to, uint256 _value) external onlyOwner refundedOnly canTransfer(_to) {
        _balances[_to] = _balances[_to].sub(_value);
        _balances[address(this)] = _balances[address(this)].add(_value);
        _amountPaid = _amountPaid.sub(_value);
    }
    function name() public pure returns (string) {
        return "Squra Exchange Right SQEX Token";
    }
    function getCurrentState() public view returns (State) {
        return currentState;
    }
    function setCrowdsaleManager(address _crowdsaleManager) external {
        require(msg.sender == tokenManager);
        require(currentState != State.Presale);
        crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() public view returns (address) {
        return crowdsaleManager;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balanceOf[_owner];
    }
    function withdrawEther() external {
        require(msg.sender == crowdsaleManager);

        if (this.balance > 0) {
            escrow.call.value(this.balance)();
        }
    }
    function setTokenManager(address _tokenManager) external {
        require(msg.sender == crowdsaleManager);
        tokenManager = _tokenManager;
    }
    function symbol() public view returns (string) {
        return "SQEX";
    }
    function getPrice() public view returns (uint256) {
        return PRICE;
    }
    function setPresaleState(setPresaleState _newState) external {
        require(msg.sender == crowdsaleManager);

        bool isValidTransition =
            ((currentState == PresaleState.None && _newState == PresaleState.Presale) ||
             (currentState == PresaleState.Presale && _newState == PresaleState.Ico) ||
             (currentState == PresaleState.Ico && _newState == PresaleState.Finished));

        require(isValidTransition);

        currentState = PresaleState(_newState);
        emit PresaleStateChanged(currentState);
    }
    function PresaleStateChanged(State _newState) public;
    function getTokenManager() public view returns (address) {
        return tokenManager;
    }
    function burnTokens(address _account) external {
        require(msg.sender == crowdsaleManager);
        require(currentState == State.PresaleClosed);

        uint256 tokens = balanceOf[_account];

        require(tokens != 0);

        balanceOf[_account] = 0;
        totalSupply -= tokens;

        Burn(_account, tokens);

        if (totalSupply == 0) {
            currentState = State.Finished;
            Finished();
        }
    }
    function getTotalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function buyTokens(address _beneficiary) external payable {
        require(currentState == State.Presale);

        require(msg.value != 0);

        uint256 tokens = msg.value.mul(PRICE).mul(10 ** uint256(decimals));

        require(totalSupply + tokens <= TOKEN_SUPPLY_LIMIT);

        balanceOf[_beneficiary] += tokens;
        totalSupply += tokens;

        emit TokensBought(_beneficiary, tokens);
    }
    event TokensBought(address indexed _beneficiary, uint256 _tokens);
}

contract TokenCrowdsale is Escrow {
    using SafeMath for uint256;
    State public currentState;
    uint256 public totalSupply;
    address public escrow;
    address public tokenManager;
    address public crowdsaleManager;
    mapping(address => uint256) public balanceOf;
    uint256 constant public TOKEN_SUPPLY_LIMIT = 1000000000000000000000000000;
    uint256 constant public PRICE = 1700;
    uint8 constant public decimals = 18;
    uint256 constant public MAX_TOKENS_PER_ACCOUNT = 100000000000000000000000000;
    uint256 constant public MIN_TOKENS_PER_ACCOUNT = 10000000000000000000000000;
    uint256 constant public PRESALE_START_TIME = 1514736000;
    uint256 constant public PRESALE_END_TIME = 1517414400;
    uint256 constant public ICO_START_TIME = 1517496000;
    uint256 constant public ICO_END_TIME = 1520088000;
    uint256 constant public WHITELISTED_BONUS = 20;
    uint256 constant public WHITELISTED_MIN_TOKENS = 10000000000000000000000000;
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}


