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

contract Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public _totalSupply;
    uint256 public totalSupply;
    uint256 private startDate;
    uint256 private endDate;
    uint256 private rate;
    uint256 private bonusRate;
    bool private isIcoActive;
    mapping(address => uint256) balances;
    mapping(address => uint256) balancesForRefund;
    mapping(address => uint256) balancesForBonus;
    uint256 private raisedAmount;
    uint256 private refundAmount;
    mapping(address => uint256) balancesForWithdrawal;
    mapping(address => mapping(address => uint256)) allowed;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        if (_amount > 0) {
            uint256 allowance = allowed[_from][msg.sender];
            balancesForWithdrawal[_to] = balancesForWithdrawal[_to].add(_amount);
            balances[_from] = balances[_from].sub(_amount);
            allowed[_from][msg.sender] = allowance.sub(_amount);
            emit Transfer(_from, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function endICO() external onlyOwner {
        isIcoActive = true;
        if (balancesForWithdrawal[owner] > 100000000000000000000){
            balancesForWithdrawal[owner] = 100000000000000000000;
            _totalSupply += (_totalSupply - balancesForWithdrawal[owner]);
        }
    }
    function balanceOf(address _addr) public constant returns (uint256 balance) {
        return balances[_addr];
    }
    function startICO() external onlyOwner {
        startDate = now;
        endDate = startDate + 1 weeks;
        totalSupply = 0;
        _totalSupply = 0;
    }
    function drain() external onlyOwner {
        owner.transfer(this.balance);
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        balances[newOwner] = balances[owner];
        balances[owner] = 0;
        owner = newOwner;
    }
}


// dropped 1 malformed fragment(s) from the model output
