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
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract PreSale {
    event RateSet(uint256 oldRate, uint256 newRate);
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    string public name = "PreSale";
    uint256 public startsAt;
    uint256 public endsAt;
    uint256 public TokenPerETH;
    uint256 public MAX_GOAL_EBC;
    State public state;
    uint256 public tokensSold;
    uint256 public weiRaised;
    uint256 public investorCount;
    mapping (address => uint256) public investedAmountOf;
    mapping (address => uint256) public tokenAmountOf;
    enum State {Active, Finalized}
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event LogFunded(address indexed _from, uint256 _value, uint256 _tokens);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier atState(State _state){
        require(state == _state);
        _;
    }

    function () external payable {
        buy();
    }
    function setRate(uint256 _TokenPerETH) onlyOwner atState(State.Active) public{
        require(_TokenPerETH > 0);
        emit LogRateSet(TokenPerETH, _TokenPerETH);
        TokenPerETH = _TokenPerETH;
    }
    function emitLogRateSet(uint256 oldRate, uint256 newRate) private {
        emit LogRateSet(oldRate, newRate);
    }
    function LogRateSet(uint256 oldRate, uint256 newRate) private {
        emit RateSet(oldRate, newRate);
    }
    function kill() onlyOwner public {
        selfdestruct(owner);
    }
    function finalize(address _owner) external onlyOwner atState(State.Active) {
        require(endsAt < now);

        state = State.Finalized;

        token.transferOwnership(_owner);

        _owner.transfer(this.balance);
    }
    function setEndsAt(uint256 _endsAt) public onlyOwner atState(State.Inactive) {
        require(_endsAt >= now);
        endsAt = _endsAt;
        emit EndDateUpdated(endsAt);
    }
    function buy() payable public atState(State.Active){

        require(now > startsAt && now < endsAt);

        require(tokensSold <= MAX_GOAL_EBC);

        address investor = msg.sender;
        uint256 value = msg.value;

        if(investedAmountOf[investor] == 0) investorCount++;

        uint256 tokens = value.mul(TokenPerETH);

        investedAmountOf[investor] += value;
        tokenAmountOf[investor] += tokens;
        tokensSold += tokens;
        weiRaised += value;

        LogFunded(investor, value, tokens);

        token.transfer(investor, tokens);
    }
    function finalized() public constant returns(bool) {
        return state == State.Finalized;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      owner = newOwner;
    }
}

