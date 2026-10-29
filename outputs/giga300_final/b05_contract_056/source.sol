pragma solidity ^0.4.18;

contract EthexToken {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 _totalSupply;
    uint256[] _balances;
    uint256[] _fees;
    uint256 _submitted;
    uint256 public tier;
    string public name;
    uint8 public decimals;
    string public symbol;
    bool public swap;
    bool public wait;
    bool public extended;
    uint256 public endTime;
    uint256 public payRate;
    uint256 public balanceMinusFeesOutstanding;
    uint256 public balanceOfEthex;
    uint256 public balanceOfFoundation;
    uint256 public balanceOfDev;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    address public foundation;
    address public dev;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4){
            throw;
        }
        _;
    }

    function () payable external {

        if(msg.sender != 0x0 && tier == 5 && !swap && !wait){

            uint256 feesPaid = 0;

            if(_submitted <= _totalSupply){

                if(msg.value > _totalSupply - _submitted){

                    uint256 excess = msg.value - (_totalSupply - _submitted - 1);

                    msg.sender.transfer(excess);

                    feesPaid += excess;
                    _submitted += msg.value - excess;
                }else{

                    _submitted += msg.value;
                    _submitted = submitTokens(msg.value, _submitted - feesPaid);
                }

            }else{

                _submitted += msg.value;
                feesPaid += submitTokens(msg.value, _submitted - feesPaid);
            }

            balances[msg.sender] += feesPaid;
            _balances[0] += feesPaid;

            Transfer(msg.sender, this, feesPaid);
            Transfer(this, msg.sender, feesPaid);
        }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public constant returns (uint256 totalSupply) { totalSupply; }
    function restart() external {

        require(wait && now >= endTime);

        balanceMinusFeesOutstanding = this.balance * 1500 / 10000;
        distribute();
        wait = false;
        swap = false;
        extended = false;
        endTime = now + 1 months;
        payRate = endTime + 1 months;
        balanceOfEthex = payRate + 1 months;
        balanceOfFoundation = balanceOfEthex + 1 months;
        balanceOfDev = balanceOfEthex + 1 months;
        _submitted = 0;
        _totalSupply = 0;
        balanceOfEthex = 0;
        emit Transfer(0, owner, endTime);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        if(balances[_from] >= _value && _allowance >= _value) {
            balances[_to] += _value;
            balances[_from] -= _value;
            if (_allowance < MAX_UINT256) {
                allowed[_from][msg.sender] -= _value;
            }
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function payFees() {

        updateBalance();

        uint256 feesOwed = (_submitted - balanceMinusFeesOutstanding) * 546 / 10000;

        balanceOfEthex += feesOwed / 2;
        balanceOfFoundation += feesOwed / 4;
        balanceOfDev += feesOwed / 4;

        if(feesOwed > 0){

            owner.transfer(balanceOfEthex / 2);

            foundation.transfer(balanceOfFoundation);

            dev.transfer(balanceOfDev);
        }

    }
    function updateBalance() internal {

        balanceMinusFeesOutstanding = _submitted - (_balances[0] + _balances[1] + _balances[2]);

        balanceOfEthex = 0;
        balanceOfFoundation = 0;
        balanceOfDev = 0;

    }
    function changeFoundation(address newFoundation) external {
        if(msg.sender != owner) throw;
        foundation = newFoundation;
    }
    function submitted() returns (uint256 amountSubmitted) {
        return _submitted;
    }
    function balanceOf(address who) constant returns (uint256) {
        return balances[who];
    }
    function changeDev(address newDev) external {
        require(msg.sender == dev);
        dev = newDev;
    }
    function changeOwner(address newOwner) external {
        if(msg.sender != owner) throw;
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        require(balances[msg.sender] >= _value);

        update();

        if (_to == address(this)) {

            if (!wait) throw;

            if (balanceOfEthex == 0) {

                balanceOfEthex += _value * 33 / 10000;

                balanceMinusFeesOutstanding -= balanceOfEthex;

                balanceOfEthex = this.balance - balanceMinusFeesOutstanding;

                balanceOfEthex /= balanceMinusFeesOutstanding;

                return true;
            }

            else {

                return false;
            }
        }

        else {

            balances[msg.sender] -= _value;
            _totalSupply -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);

            if(!msg.sender.send(_value * balanceOfEthex / 1 ether)) throw;

            return true;
        }
    }
    function update() private {

        if (now < endTime && !wait && !extended) {

            if (tier == 5) {

                wait = true;
                endTime = now;
                LogWait();
            }

            else if (submitted == 5) {

                wait = true;
                endTime = now;
                LogWait();
            }

            else {

                endTime = endTime + 1 days;
                LogExtend();
            }
        }

        else if (wait && !extended) {

            if (tier == 5) {

                extended = true;
                endTime = now;
                balanceOfEthex = balanceOfEthex;
                LogEnd();
            }

            else if (submitted == 5) {

                extended = true;
                endTime = now;
                balanceOfEthex = balanceOfEthex;
                LogEnd();
            }

            else {

                endTime = endTime + 1 days;
                balanceOfEthex = balanceOfEthex;
                LogExtend();
            }
        }

        else if (extended) {

            balanceOfEthex = balanceOfEthex;
            endTime = endTime;
            LogEnd();
        }
    }
    function currentTier() returns (uint256) {
        if(tier == 5) return 5;
        else return tier + 1;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier() returns (uint256) {
        if(tier == 5) return 0;
        else return _balances[tier] - _submitted;
    }
}

