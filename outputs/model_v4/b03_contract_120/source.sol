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

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(
    address indexed owner,
    address indexed spender,
    uint256 value
  );
}

contract Escrow {
    using SafeMath for uint256;
    State public state;
    enum State { Active, Inactive }
    mapping (address => uint256) public deposited;
    address public manager;
    modifier onlyManager() {
      require(msg.sender == manager);
      _;
    }
    modifier inState(State _state) {
      require(state == _state);
      _;
    }
    modifier notInState(State _state) {
      require(state != _state);
      _;
    }

    function deposit() public payable onlyManager inState(State.Active) {
      deposited[msg.sender] = deposited[msg.sender].add(msg.value);
    }
    function withdraw() public onlyManager inState(State.Inactive) {
      msg.sender.transfer(deposited[msg.sender]);
      deposited[msg.sender] = 0;
    }
    function activate() public onlyManager inState(State.Inactive) {
      state = State.Active;
    }
    function deactivate() public onlyManager inState(State.Active) {
      state = State.Inactive;
    }
    function name() public pure returns(string) {
      return "Squrex Private Round SOVEX Token";
    }
    function currentState() public view returns (CrowdsaleState) {
      return CrowdsaleState(currentState_);
    }
    function totalSupply() public view returns (uint256) {
      return totalSupply;
    }
    function TOKEN_SUPPLY_LIMIT() public pure returns (uint256) {
      return TOKEN_SUPPLY_LIMIT_;
    }
    function tokenManager() public view returns (TokenManager) {
      return TokenManager(tokenManagerAddress);
    }
    function decimals() public pure returns (uint8) {
      return 18;
    }
    function crowdsaleManager() public view returns (CrowdsaleManager) {
      return CrowdsaleManager(crowdsaleManagerAddress);
    }
    function getCurrentState() public view returns (PresaleState) {
      return crowdsaleManager().getCurrentState();
    }
    function setCrowdsaleManager(address _crowdsaleManager) external onlyOwner inState(State.Paused) {
      crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() public view returns (address) {
      return crowdsaleManager;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
      return balances[_owner];
    }
    function withdrawEther() external onlyOwner {
      if (address(this).balance > 0) {
        escrow.deposit.value(address(this).balance)();
      }
    }
    function setTokenManager(address _tokenManager) external onlyOwner {
      TokenManager = _tokenManager;
      emit TokenManagerChanged(_tokenManager);
    }
    function PRICE() public pure returns (uint256) {
      return PRICE;
    }
    function symbol() public pure returns (string _symbol) {
      return symbol;
    }
    function getPrice() public pure returns (uint256 price) {
      return PRICE;
    }
    function getTokenManager() public view returns (TokenManager) {
      return tokenManager;
    }
    function burnTokens(address _holder) external onlyOwner inState(State.Finished) {
      uint256 tokens = balances[_holder];
      require(tokens > 0);

      balances[_holder] = 0;
      totalSupply -= tokens;

      Burn(_holder, tokens);

      if (totalSupply == 0) {
        state = State.Burned;
        CrowdsaleStateChanged(State.Finished, State.Burned);
      }
    }
    function getTotalSupply() public view returns (uint256) {
      return totalSupply;
    }
    function escrow() public view returns (Escrow) {
      return escrow;
    }
    function buyTokens(address beneficiary) public payable {
      require(currentState() == PresaleState.Presale);
      require(msg.value != 0);

      uint256 tokens = msg.value.mul(1000).mul(10**18);
      require(totalSupply.add(tokens) <= TOKEN_SUPPLY_LIMIT);

      balances[beneficiary] += tokens;
      totalSupply += tokens;
      emit TokenPurchase(msg.sender, beneficiary, msg.value, tokens);
    }
}

// dropped 1 malformed fragment(s) from the model output
