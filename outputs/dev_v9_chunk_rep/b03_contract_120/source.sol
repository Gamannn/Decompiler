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
        return "SquarEx PreSale Round SQEX Token";
    }
    function getCurrentState() constant returns (State) {
        return currentState;
    }
    function setCrowdsaleManager(address newCrowdsaleManager) onlyCrowdsaleManager inState(State.Paused) {
        crowdsaleManager = newCrowdsaleManager;
    }
    function getCrowdsaleManager() constant returns (address) {
        return crowdsaleManager;
    }
    function withdrawEther() onlyCrowdsaleManager {

        if (this.balance > 0) {
            escrow.transfer(this.balance);
        }
    }
    function setTokenManager(address _tokenManager) external onlyCrowdsaleManager {
        tokenManager = ERC20(_tokenManager);
    }
    function symbol() constant returns (string) {
        return "SQEX";
    }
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
            crowdsaleManager == 0x0)
            throw;

        currentState = _newState;
        NewState(_newState);
    }
    function getTokenManager()
        constant
        returns (ERC20)
    {
        return tokenManager;
    }
    function burnTokens(address _from) external onlyCrowdsaleManager inState(State.Paused) {

        var amount = balanceOf[_from];
        if (amount == 0) throw;

        balanceOf[_from] = 0;
        totalSupply -= amount;
        Burn(_from, amount);

        if (totalSupply == 0) {
            currentState = State.Closed;
            NewState(currentState);
        }
    }
    function Burn(address _from, uint256 _value) private {
        if (balanceOf[_from] < _value) throw;
        balanceOf[_from] -= _value;
        totalSupply -= _value;
        Transfer(_from, 0x0, _value);
    }
    function getTotalSupply() constant returns (uint256 supply) {
        return totalSupply;
    }
    function buyTokens(address beneficiary) external inState(State.Running) payable {
        if (msg.value == 0) throw;
        uint256 tokensToBuy = msg.value * PRICE;
        if (tokensToBuy + totalSupply > TOKEN_SUPPLY_LIMIT) throw;
        balanceOf[beneficiary] += tokensToBuy;
        totalSupply += tokensToBuy;
        Purchase(beneficiary, tokensToBuy);
    }
    function Purchase(address _buyer, uint256 _value) private {
        if ((_value / (PRICE * 1 ether)) + totalSupply / (TOKEN_SUPPLY_LIMIT / 1 ether) > 100) throw;
        if (tokenManager.transferFrom(this, _buyer, _value)) {
            totalSupply += _value;
            Transfer(0x0, this, _value);
            Transfer(this, _buyer, _value);
        } else {
            throw;
        }
    }
}

