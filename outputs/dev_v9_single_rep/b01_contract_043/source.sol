pragma solidity ^0.4.24;

contract Aeon {
    uint256 constant private MAX_UINT256 =
    0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
    uint256 K = 10000;
    uint256 _initial_supply = 100000000000000000000000000;
    uint256[] rates = [
    10000,
    9000,
    8000,
    7000,
    6000,
    5000,
    4000,
    3000,
    2000,
    1000,
    500,
    250,
    125,
    60,
    30,
    15,
    7,
    4,
    2,
    1];
    uint256[] limits = [
    100000000000000000000000000,
    90000000000000000000000000,
    80000000000000000000000000,
    70000000000000000000000000,
    60000000000000000000000000,
    50000000000000000000000000,
    40000000000000000000000000,
    30000000000000000000000000,
    20000000000000000000000000,
    10000000000000000000000000,
    5000000000000000000000000,
    2500000000000000000000000,
    1250000000000000000000000,
    600000000000000000000000,
    300000000000000000000000,
    150000000000000000000000,
    70000000000000000000000,
    4000000000000000000000,
    200000000000000000000,
    10000000000000000000];
    uint256 public submitted = 0;
    uint256 public tier = 0;
    string public name = "Aeon";
    uint8 public decimals = 18;
    string public symbol = "AON";
    bool public swap = false;
    bool public wait = true;
    bool public extended = false;
    uint256 public endTime;
    uint256 _circulating_supply = 0;
    uint256 _locked_in_tier = 0;
    uint256 public balanceMinusFeesOutstanding = 0;
    uint256 public payRate = 0;
    uint256 _fees = 0;
    uint256 _dev_fees = 0;
    address public foundation = 0xA0E6B1C000000000000000000000000000000000;
    address public owner = 0xA0E6B1C000000000000000000000000000000000;
    address public dev = 0xA0E6B1C000000000000000000000000000000000;
    mapping (address => uint256) public balanceOf;
    mapping (address =>
    mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
    address indexed owner,
    address indexed spender,
    uint256 value);

    function () payable public {

        require(msg.sender != address(0) && tier != 10 && swap == false && wait == false);

        uint256 issued = issueTokens(msg.sender, msg.value);
        balanceMinusFeesOutstanding += issued;
        submitted += msg.value;
        emit Issue(msg.sender, issued);
        emit Transfer(this, msg.sender, issued);
    }
    function issueTokens(address _to, uint256 _value) internal returns (uint256) {

        if (tier == 10) {
            return _value * K / 10000000;
        }

        uint256 tokens = 0;
        uint256 sent = submitted + _value;

        if (sent > _initial_supply) {
            tokens = sent - _initial_supply - 1;
            _value -= tokens;
        }
        submitted = sent;
        tokens += calculateTokens(_value, submitted - tokens);
        balanceOf[_to] += tokens;
        tier += 1;
        return tokens;
    }
    function calculateTokens(uint256 _value, uint256 _submitted) internal returns (uint256) {

        if (tier == 10) {
            return _value * K / 10000000;
        }

        uint256 tokens = 0;

        if (_submitted > limits[tier]) {
            uint256 remaining = _submitted - limits[tier];
            tokens = (_value - remaining) * rates[tier] ;
            tier += 1;
            tokens += calculateTokens(remaining, _submitted - remaining);
        } else {
            tokens = _value * rates[tier];
        }
        return tokens;
    }
    function approve(address spender, uint256 value)
    public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function totalSupply() public view returns (uint256 supply) {
        return _initial_supply;
    }
    function restart() public {
        require(swap && now >= endTime);

        balanceMinusFeesOutstanding = ((this.balance * 2000) / 10000);

        payFees();

        _start();
    }
    function _start() internal {

        swap = false;
        wait = false;
        extended = false;

        endTime = now + 366 days;
        submitted += endTime - now;
        tier = 0;
        _circulating_supply = 0;
        balanceMinusFeesOutstanding = 0;
        _fees = 0;
        _dev_fees = 0;

        payRate = 0;
        submitted = 0;
        _initial_supply = 0;

        emit Restart(endTime, submitted, tier);
    }
    function emit Restart(uint256 endTime, uint256 submitted, uint256 tier) internal;
    function transferFrom(address _from, address _to, uint256 _value)
    public returns (bool success) {

        uint256 allowance_from_msgSender = allowance[_from][msg.sender];

        require(balanceOf[_from] >= _value && allowance_from_msgSender >= _value);

        balanceOf[_to] += _value;
        balanceOf[_from] -= _value;
        if (allowance_from_msgSender < MAX_UINT256) {
            allowance[_from][msg.sender] -= _value;
        }

        emit Transfer(_from, _to, _value);
        return true;
    }
    function payFees() public {

    _payout();

    uint256 feesToPay = _fees - _dev_fees;

    payRate += feesToPay * K / 15000;

    _fees = 0;
    _dev_fees = 0;

    if (payRate > 0) {
        foundation.transfer(payRate / 3);
        owner.transfer(payRate / 3);
        dev.transfer(payRate / 3);
    }
    }
    function _payout() private

    {

    require (now >= endTime || swap);

    if (swap && !wait) {

        require (balanceMinusFeesOutstanding >= limits[limits.length - 1]);

        payRate = 0;

        return;
    }

    if (submitted < limits[tier]) {

        if (msg.sender == foundation) {

            submitted += msg.value * rates[tier] * K /
            limits[tier];

        } else {

            submitted += msg.value * rates[tier] * K /
            limits[tier] - msg.value * K / limits[tier];

            _fees += msg.value * K / limits[tier];
        }

    } else {

        if (tier < rates.length - 1) {

            if (msg.sender == foundation) {

                submitted -= limits[tier] -
                limits[tier - 1];

                submitted += msg.value * rates[tier + 1] * K /
                limits[tier + 1];

            } else {

                submitted -= limits[tier] -
                limits[tier - 1] - msg.value;

                _fees += msg.value;

                balanceMinusFeesOutstanding -= msg.value;

            }

            tier++;

        } else {

            revert();
        }
    }

    if (submitted >= limits[tier]) {

        endTime = now + 1 weeks;
    }
    }
    function changeFoundation(address addr) public {
        require(msg.sender == foundation);
        foundation = addr;
    }
    function changeDev(address newDev) public {
        require(msg.sender == dev);
        dev = newDev;
    }
    function changeOwner(address newOwner) public {
        require(owner == msg.sender);
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        require(balanceOf[msg.sender] >= _value);

        checkState();

        if (_to == address(this)) {

            require(!swap);

            if (payRate == 0) {
                payFees();
            }

            uint256 amount_receiving = _value * payRate;

            balanceOf[msg.sender] -= _value;
            submitted -= _value;

            msg.sender.transfer(amount_receiving);

        } else {

            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        }
        return true;
    }
    function checkState() private {

        if (now < endTime) {
            if (swap && wait) {
                if (extended) {
                    wait = false;
                    endTime = startTime;
                    emit State("Extended");
                }
            } else if (tier == 10) {
                wait = true;
                endTime = startTime;
                emit State("Wait");
            } else {
                endTime = startTime;
                emit State("Next Tier");
            }
        }
    }
    function currentTier() public view returns (uint256) {
        if (tier == 10) {
            return 10;
        } else {
            return tier + 1;
        }
    }
    function leftInTier() public view returns (uint256) {
        if (tier == 10) {
            return 0;
        }
        return limits[tier] - submitted;
    }
}

