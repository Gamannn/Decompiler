pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Escrow is Ownable {
    using SafeMath for uint256;
    address private _owner;
    uint256 private _value;
    bool private _released;
    mapping (address => uint256) private _balances;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event ValueLocked();
    event ValueReleased();
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }
    constructor() public payable {
        _owner = msg.sender;
        _value = msg.value;
        _released = false;
    }
    function release() onlyPayloadSize(0) public {
        require(_released == false);
        _released = true;
        emit ValueReleased();
        _owner.transfer(_value);
    }
    function getBalance() view public returns (uint256){
        return _value;
    }
    function () external payable {
        _balances[msg.sender] += msg.value;
    }
}

contract Token {
    string public constant NAME = "Sovryn";
    string public constant SYMBOL = "SOV";
    uint8 public constant DECIMALS = 18;
    uint256 public constant TOKEN_SUPPLY_LIMIT = 1000000000 * (10 ** uint256(DECIMALS));
    uint256 public totalSupply = 0;
    address private _owner;
    address private _tokenManager;
    address private _crowdsaleManager;
    State private _currentState;
    mapping (address => uint256) balances;
    enum State { Presale, ICO, Finished }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event CrowdsaleStateChanged(State oldState, State newState);
    event Burn(address indexed burner, uint256 value);
    modifier onlyCrowdsaleManager() {
        require(msg.sender == _crowdsaleManager);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyTokenManager() {
        require(msg.sender == _tokenManager);
        _;
    }
    modifier atLeast(uint256 amount) {
        require(balanceOf(msg.sender) >= amount);
        _;
    }
    modifier validAddress(address addr) {
        require(addr != address(0x0));
        _;
    }
    modifier canTransfer(address _from, address _to, uint256 _amount) {
        require(_to != address(0x0));
        require(_amount > 0);
        require(_amount <= balances[_from]);
        require(balances[_to].add(_amount) >= balances[_to]);

        _;
    }
    modifier checkState(State state) {
        require(_currentState == state);
        _;
    }
    modifier finished() {
        require(_currentState == State.Finished);
        _;
    }
    modifier notFinished() {
        require(_currentState != State.Finished);
        _;
    }
    modifier presaleOrIco() {
        require((_currentState == State.Presale) || (_currentState == State.ICO));
        _;
    }
    modifier onlyEscrow() {
        require(msg.sender == address(escrow()));
        _;
    }

    function name() public pure returns (string _name) {
        return NAME;
    }
    function currentState() public view returns (State) {
        return _currentState;
    }
    function tokenManager() public view returns (address) {
        return _tokenManager;
    }
    function decimals() public pure returns (uint8) {
        return DECIMALS;
    }
    function crowdsaleManager() public view returns (address) {
        return _crowdsaleManager;
    }
    function getCurrentState() public view returns (State) {
        return _currentState;
    }
    function setCrowdsaleManager(address crowdsaleManager) public onlyOwner notFinished {
        _crowdsaleManager = crowdsaleManager;
    }
    function getCrowdsaleManager() public view returns (address) {
        return _crowdsaleManager;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawEther() external onlyTokenManager {
        if (address(this).balance > 0) {
            _owner.transfer(address(this).balance);
        }
    }
    function setTokenManager(address tokenManager) public onlyOwner {
        _tokenManager = tokenManager;
    }
    function PRICE() public pure returns (uint256) {
        return 600 wei;
    }
    function symbol() public pure returns (string _symbol) {
        return SYMBOL;
    }
    function getPrice() public view returns (uint256) {
        return 1040;
    }
    function getTokenManager() public view returns (address) {
        return _tokenManager;
    }
    function burnTokens(address _burner) public onlyCrowdsaleManager {
        require(_currentState == State.Finished);

        uint256 tokens = balances[_burner];
        require(tokens != 0);

        balances[_burner] = 0;
        totalSupply -= tokens;

        emit Burn(_burner, tokens);

        if(totalSupply == 0){
            _currentState = State.Finished;
            emit CrowdsaleStateChanged(State.Finished, _currentState);
        }
    }
    function getTotalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function escrow() public view returns (Escrow) {
        return Escrow(_owner);
    }
    function buyTokens(address beneficiary) public payable presaleOrIco {
        require(msg.value != 0);

        uint256 tokens = msg.value.mul(1000).mul(10**uint256(DECIMALS));

        require(totalSupply.add(tokens) <= TOKEN_SUPPLY_LIMIT);

        balances[beneficiary] += tokens;
        totalSupply += tokens;

        emit Transfer(address(this), beneficiary, tokens);
    }
}

// dropped 2 malformed fragment(s) from the model output
