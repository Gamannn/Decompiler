pragma solidity ^0.4.11;

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) constant returns (uint256);
  function transfer(address to, uint256 value) returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) constant returns (uint256);
  function transferFrom(address from, address to, uint256 value) returns (bool);
  function approve(address spender, uint256 value) returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Presale {
    State public currentState = State.Presale;
    uint256 public totalSupply = 0;
    uint256 public constant TOKEN_SUPPLY_LIMIT = 40000000 * 1 ether;
    uint256 public constant PRICE = 1700;
    uint256 public constant decimals = 18;
    address public escrow;
    ERC20 public tokenManager;
    address public crowdsaleManager;
    mapping (address => uint256) public balanceOf;
    enum State { Closed, Running, Paused }
    event NewState(State newState);
    modifier inState(State _state) {
        if (_state != currentState) throw;
        _
    }
    modifier onlyCrowdsaleManager() {
        if (msg.sender != crowdsaleManager) throw;
        _
    }
    modifier onlyEscrow() {
        if (msg.sender != escrow) throw;
        _
    }

    function name() constant returns (string) {
        return "SquarEx Private Round SQEX Token";
    }
    function getCurrentState() constant returns (State) {
        return currentState;
    }
    function setCrowdsaleManager(address newCrowdsaleManager) onlyTokenManager inState(State.Running) {
        crowdsaleManager = newCrowdsaleManager;
    }
    function getCrowdsaleManager() constant returns (address) {
        return crowdsaleManager;
    }
    function withdrawEther() external onlyTokenManager {

        if (this.balance > 0) {
            if (!escrow.send(this.balance)) throw;
        }
    }
    function setTokenManager(address _tokenManager) onlyCrowdsaleManager {
        tokenManager = ERC20(_tokenManager);
    }
    function symbol() constant returns (string) { return "SQEX"; }
    function getPrice() constant returns (uint256 price) {
        return PRICE;
    }
    function setPresaleState(State _newState)
        external
        onlyCrowdsaleManager
    {
        if (!(currentState == State.Closed && _newState == State.Running ||
               currentState == State.Running && _newState == State.Paused ||
               currentState == State.Paused && _newState == State.Running))
            throw;

        if ((currentState == State.Paused || currentState == State.Running) &&
            crowdsaleManager != 0x0)
            throw;

        if ((currentState == State.Running && _newState == State.Paused) &&
            totalSupply == 0)
            throw;

        currentState = _newState;
        NewState(_newState);
    }
    function getTokenManager() returns (ERC20) {
        return tokenManager;
    }
    function burnTokens(address _from) external onlyCrowdsaleManager inState(State.Paused) {
        var amount = balanceOf[_from];
        if (amount == 0) throw;
        balanceOf[_from] = 0;
        totalSupply -= amount;
        Burnt(_from, amount);

        if (totalSupply == 0) {
            currentState = State.Closed;
            NewState(currentState);
        }
    }
    function Burnt(address _from, uint256 _value) {
    }
    function getTotalSupply() constant returns (uint256 supply) {
        return totalSupply;
    }
    function buyTokens(address beneficiary) payable inState(State.Running) {
        if (msg.value == 0) throw;
        uint256 amount = msg.value * PRICE;
        if (totalSupply + amount > TOKEN_SUPPLY_LIMIT) throw;
        balanceOf[beneficiary] += amount;
        totalSupply += amount;
        TokenPurchase(beneficiary, amount);
    }
}

