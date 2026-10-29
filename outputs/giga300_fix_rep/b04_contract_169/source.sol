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

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    string public name;
    uint256 public startsAt;
    uint256 public endsAt;
    uint256 public TokenPerETH;
    uint256 public MAX_GOAL_EBC;
    State public state;
    uint256 public tokensSold;
    uint256 public weiRaised;
    uint256 public investorCount;
    mapping(address => uint256) public investedAmountOf;
    mapping(address => uint256) public tokenAmountOf;
    enum State { BeforeStart, Running, Finalized }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Invest(address indexed investor, uint256 value);
    event GoalReached(uint256 amountRaised);
    event NewRate(uint256 rate);
    event EndStateChanged(State previousState, State newState);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => bool) frozenAccount;
    event FrozenFunds(address target, bool frozen);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier canTransfer(address _from, uint256 _value) {
        require(!frozenAccount[_from]);
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        _;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public canTransfer(msg.sender, _value) returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public canTransfer(_from, _value) returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        emit FrozenFunds(target, freeze);
    }
    function () external payable {
        invest(msg.sender);
    }
    function setRate(uint256 _rate) external onlyOwner {
        require(state == State.BeforeStart);
        require(_rate > 0);

        emit NewRate(_rate);
        TokenPerETH = _rate;
    }
    function kill() onlyOwner public {
        selfdestruct(owner);
    }
    function finalize(address beneficiary) onlyOwner public {
        require(endsAt < now);

        state = State.Finalized;

        token.freezeAccount(this, false);

        beneficiary.transfer(address(this).balance);
    }
    function setEndsAt(uint256 _endsAt) public onlyOwner {
        require(state == State.BeforeStart);
        require(_endsAt < now);

        endsAt = _endsAt;
        emit NewRate(endsAt);
    }
    function buy() public payable {
        invest(msg.sender);
    }
    function finalized() public view returns (bool) {
        return state == State.Finalized;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      owner = newOwner;
    }
}

