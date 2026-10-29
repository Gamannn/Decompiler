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
    uint256 private _icoStart;
    uint256 private _icoEnd;
    uint256 private _icoPrice;
    uint256 private _icoMaxAmount;
    mapping(address => uint256) balances;
    mapping(address => uint256) balancesForSale;
    mapping(address => uint256) balancesLocked;
    uint256 private _icoRaised;
    uint256 private _icoMinAmount;
    bool private _icoActive;
    mapping(address => uint256) balancesForSaleLocked;
    mapping(address => mapping(address => uint256)) allowed;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        if (_value > 0) {
            var remainingAllowance = allowed[_from][msg.sender];
            balancesForSale[_to] = balancesForSale[_to].add(_value);
            balancesForSale[_from] = balancesForSale[_from].sub(_value);
            allowed[_from][msg.sender] = remainingAllowance.sub(_value);

            emit Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function endICO() external onlyOwner {
        _icoActive = true;
        if (balancesForSale[owner] > 10000000000000000000){
            _totalSupply -= balancesForSale[owner];
            balancesForSale[owner] = 10000000000000000000;
            _totalSupply += balancesForSale[owner];
        }
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balancesForSale[_owner];
    }
    function startICO() external onlyOwner {
        _icoStart = now;
        _icoEnd = now + 1 weeks;
        _icoRaised = 0;
        _icoMaxAmount = 0;
    }
    function drain() external onlyOwner {
        owner.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        uint256 amount = balances[msg.sender].sub(_value);

        if ((msg.sender == owner && now < _icoEnd && now > _icoEnd + 1 weeks && amount >= 0.000000000000000001 ether) ||
            (msg.sender == owner && now < _icoEnd + 1 weeks && now > _icoEnd + 2 weeks && amount >= 0.000000000000000001 ether) ||
            (msg.sender == owner && now < _icoEnd + 2 weeks && now > _icoEnd + 3 weeks && amount >= 0.000000000000000001 ether) ||
            (msg.sender == owner && now < _icoEnd + 3 weeks && now > _icoEnd + 4 weeks && amount >= 0.000000000000000001 ether)) {
            return false;
        } else if (msg.sender == owner && now < _icoEnd + 4 weeks && amount >= 0.000000000000000001 ether) {
            return false;
        } else if (msg.sender == owner && now < _icoEnd + 4 weeks + 1 days && amount >= 0.000000000000000001 ether) {
            return false;
        } else if (msg.sender == owner && now < _icoEnd + 4 weeks + 2 days && amount >= 0.000000000000000001 ether) {
            return false;
        } else if (msg.sender == owner && now < _icoEnd + 4 weeks + 3 days && amount >= 0.000000000000000001 ether) {
            return false;
        } else if (amount >= 0.000000000000000001 ether) {
            balancesForSaleLocked[msg.sender] = balancesForSaleLocked[msg.sender].sub(_value);
            balancesForSale[_to] = balancesForSale[_to].add(_value);
            emit Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

