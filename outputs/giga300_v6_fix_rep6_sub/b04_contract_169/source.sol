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

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    string public name;
    uint256 public startsAt;
    uint256 public endsAt;
    uint256 public TokenPerETH;
    uint256 public MAX_GOAL_EBC;
    bool public finalized;
    uint256 public tokensSold;
    uint256 public weiRaised;
    uint256 public investorCount;
    mapping (address => uint256) public investedAmountOf;
    mapping (address => uint256) public tokenAmountOf;
    State public state;
    enum State { Active, Expired, Closed }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Finalized();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier atState(State _state) {
        require(state == _state);
        _;
    }

    function () external payable {
        buy();
    }
    function setRate(uint256 _TokenPerETH) external onlyOwner atState(State.Active) {
        require(_TokenPerETH > 0);

        emit RateUpdated(TokenPerETH, _TokenPerETH);
        TokenPerETH = _TokenPerETH;
    }
    function RateUpdated(uint256 oldRate, uint256 newRate) public;
    function kill() onlyOwner public {
        selfdestruct(owner);
    }
    function finalize(address beneficiary) external onlyOwner atState(State.Active) {
        state = State.Closed;
        token.finalize();

        beneficiary.transfer(this.balance);
    }
    function setEndsAt(uint256 _endsAt) external onlyOwner atState(State.Active) {
        require(_endsAt < now);
        endsAt = _endsAt;
        emit EndsAtChanged(endsAt);
    }
    function EndsAtChanged(uint256 _endsAt) public;
    function buy() payable public atState(State.Active) {
        require(now > startsAt && now < endsAt);
        require(tokensSold <= MAX_GOAL_EBC);

        address investor = msg.sender;
        uint256 weisent = msg.value;

        if(investedAmountOf[investor] == 0){
            investorCount++;
        }

        investedAmountOf[investor] += weisent;
        tokenAmountOf[investor] += weisent * TokenPerETH;

        tokensSold += weisent * TokenPerETH;
        weiRaised += weisent;

        InvestedLog(investor, weisent, weisent * TokenPerETH);

        token.transfer(investor, weisent * TokenPerETH);
    }
    function InvestedLog(address _investor, uint256 _wei, uint256 _token) internal;
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

