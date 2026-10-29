pragma solidity ^0.4.18;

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

interface IERC223Receiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

interface ContractReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

contract Token {
    using SafeMath for uint256;
    address public owner;
    uint256 public lockedSupply;
    mapping(address => LockData) private balances;
    string public name = "Token";
    string public symbol = "TKN";
    uint8 public decimals = 18;
    uint256 public totalSupply;
    address public fundsWallet;
    uint256 constant MAX_UINT = 2**256 - 1;
    mapping(address => uint256) public releaseTimeOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event LockedTransfer(address indexed from, address indexed to, uint256 value, uint256 releaseTime);
    event ReleasedLock(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    struct LockData {
        uint256 amount;
        uint256 releasedAmount;
    }

    function () external payable {
        require(msg.sender != address(0));
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require((_value == 0) || (allowance[msg.sender][_spender] == 0));

        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function lockBalance(address _to, uint256 _value, uint256 _releaseTime) external {
        require(msg.sender != address(0) && _value > 0 && _releaseTime > 0 && getBalance(msg.sender) < _value);

        require(releaseTimeOf[msg.sender] <= now || balances[msg.sender].amount == 0);

        releaseTimeOf[msg.sender] = now;
        balances[_to].amount = balances[_to].amount.add(_value);
        balances[_to].releasedAmount = balances[_to].releasedAmount.add(_value);
        balances[msg.sender].amount = balances[msg.sender].amount.sub(_value);
        balances[msg.sender].releasedAmount = balances[msg.sender].releasedAmount.sub(_value);

        lockedSupply = lockedSupply.add(balanceOf(msg.sender));
        emit LockedTransfer(msg.sender, _to, _value, _releaseTime);
    }
    function getBalance(address _owner) internal view returns (uint256) {
        return balanceOf(_owner);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(releaseTimeOf[_from] < now || _from == fundsWallet);

        if (isContract(_to)) {
            IERC223Receiver receiver = IERC223Receiver(_to);
            receiver.tokenFallback(_from, _value, "");
        }

        balances[_from].amount = balances[_from].amount.sub(_value);
        balances[_to].amount = balances[_to].amount.add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function isContract(address _addr) private view returns (bool is_contract) {
        uint length;
        assembly {
            length := extcodesize(_addr)
        }
        return length > 0;
    }
    function releaseLockedBalance() external {
        address _owner = msg.sender;
        require(_owner != address(0) && balanceOf(_owner) > 0 && releaseTimeOf[_owner] <= now);

        uint256 amount = balanceOf(_owner);
        _releaseLockedBalance(amount);
    }
    function _releaseLockedBalance(uint256 _amount) internal {
        releaseTimeOf[msg.sender] = now;
        lockedSupply = lockedSupply.sub(_amount);
        emit ReleasedLock(msg.sender, msg.sender, balances[msg.sender].amount);
        balances[msg.sender] = LockData(0, 0);
    }
    function lockedBalanceOf(address _owner) external view returns (uint256) {
        return balances[_owner].amount;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return releaseTimeOf[_owner];
    }
    function changeFundsWallet(address newWallet) external {
        require(msg.sender == fundsWallet && releaseTimeOf[fundsWallet] == 0);
        releaseTimeOf[newWallet] = releaseTimeOf[fundsWallet];
        releaseTimeOf[fundsWallet] = 0;
        fundsWallet = newWallet;
        lockedSupply = 1;
    }
    function transferdata(address _to, uint256 _value, bytes _data) public {
        require(_value > 0);

        if(isContract(_to)) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        releaseTimeOf[msg.sender] = releaseTimeOf[msg.sender].sub(_value);
        releaseTimeOf[_to] = releaseTimeOf[_to].add(_value);

        emit ReleasedLock(msg.sender, _to, _value);
    }
    function transferMultiple(
        address[] _to,
        uint256[] _value,
        uint256 _releaseTime
    )
    public
    returns(bool success)
    {
        require(_to.length > 0 && _to.length == _value.length);

        for (uint i = 0; i < _to.length; i++) {
            require(_to[i] != 0x0);
            require(!isContract(_to[i]));
            require(isContract(_value[i]));

            emit LockedTransfer(msg.sender, _to[i], _value[i], _releaseTime);

            balances[_to[i]].amount += _value[i];
            emit Transfer(msg.sender, _to[i], _value[i]);
        }

        require(balanceOf(msg.sender) >= balances[msg.sender].releasedAmount.add(_releaseTime));

        balances[msg.sender].releasedAmount = balances[msg.sender].releasedAmount.add(_releaseTime);

        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(releaseTimeOf[msg.sender] < now);

        bool isContract = isContract(_to);

        if(isContract) {
            IERC223Receiver receiver = IERC223Receiver(_to);
            receiver.tokenFallback.value(0)(msg.sender, _value, "");
        }

        balances[msg.sender].amount = balances[msg.sender].amount.sub(_value);
        balances[_to].amount = balances[_to].amount.add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
}

