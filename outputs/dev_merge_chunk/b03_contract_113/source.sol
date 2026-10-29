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

contract owned {
    address public owner;

    function owned() {
        owner = msg.sender;
    }

    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }

    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }

}

contract BasicToken is owned {

    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 public totalSupply;

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }

    function transfer(address _to, uint256 _value) returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

}

contract Crowdsale {
    using SafeMath for uint;
    address public owner;
    bool public halted;
    string public name = "Crowdsale";
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
        if (msg.sender != owner) throw;
        _;
    }
    modifier stopInEmergency {
        if (!halted) _;
    }
    modifier onlyInEmergency {
        if (halted) _;
    }
    modifier afterStart() {
        if (now > startTime) _;
    }
    modifier beforeEnd() {
        if (now < startTime.add(duration)) _;
    }
    modifier afterEnd() {
        if (now > startTime.add(duration)) _;
    }
}

contract StandardToken is owned, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = safeAdd(balances[_to], _value);
        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(_allowance, _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function safeSub(uint256 x, uint256 y) constant internal returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }
    function finalizeSale() onlyOwner {
        if (crowdsaleClosed) revert();
        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function withdrawal(uint _amount) onlyOwner {
        if (!beneficiary.send(_amount)) revert();
    }
    function unhalt() external onlyOwner {
        if (!halted) revert();
        halted = false;
    }
    function changeBeneficiary(address _newBeneficiary) onlyOwner {
        if (_newBeneficiary != address(0)) {
            beneficiary = _newBeneficiary;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

contract Token is owned, StandardToken {

    string public name;
    string public symbol;
    uint8 public decimals;

    function Token(string _name, string _symbol, uint8 _decimals) {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }

    function createTokens(address _to, uint256 _amount) onlyOwner {
        totalSupply = safeAdd(totalSupply, _amount);
        balances[_to] = safeAdd(balances[_to], _amount);
    }

    function destroyTokens(address _from, uint256 _amount) onlyOwner {
        totalSupply = safeSub(totalSupply, _amount);
        balances[_from] = safeSub(balances[_from], _amount);
    }

    function safeAdd(uint256 x, uint256 y) constant internal returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }

    function safeSub(uint256 x, uint256 y) constant internal returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }

}

