pragma solidity ^0.4.18;

contract EtherToken {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 public totalSupply;
    uint256[2] private _rates;
    uint256[] private _tiers;
    uint256[] private _times;
    uint256 public submitted;
    uint256 public tier;
    string public name = "Ether Token";
    uint8 public decimals = 8;
    string public symbol = "ETH";
    bool public swap = true;
    bool public wait = false;
    bool public extended = false;
    uint256 public endTime;
    uint256 public startTime;
    uint256 public startBlock;
    uint256 public endBlock;
    uint256 public payRate;
    uint256 public balanceMinusFeesOutstanding;
    uint256 public feesPaid;
    uint256 public feesRemaining;
    uint256 public feesToSwap;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public foundation;
    address public owner;
    address public dev;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event PayEth(uint256 ethValue, uint256 tokenValue);
    event SwapEth(uint256 ethValue, uint256 tokenValue);
    event Wait();
    event Restart();
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyDev() {
        require(msg.sender == dev);
        _;
    }
    modifier onlyFoundation() {
        require(msg.sender == foundation);
        _;
    }

    function () payable external {

        require(msg.sender != address(0) && tier != 5 && !swap && !wait);

        payForTokens(msg.sender, msg.value);
    }
    function payForTokens(address _from, uint256 _value) internal returns (uint256) {
        uint256 remaining = _value;
        uint256 tokensToSend = 0;
        uint256 excess = 0;

        if (submitted + remaining > totalSupply) {
            excess = (submitted + remaining) - totalSupply - 1;
            remaining = remaining - excess;
            _from.transfer(excess);
        }

        submitted += remaining;

        tokensToSend = calculateTokensPurchased(_value, remaining);

        balanceOf[_from] += tokensToSend;

        _rates[1] += tokensToSend;

        PayEth(_value, tokensToSend);

        Transfer(this, _from, tokensToSend);

        return tokensToSend;
    }
    function calculateTokensPurchased(uint256 _eth, uint256 _remaining) internal view returns (uint256) {
        uint256 tokensBought = 0;

        if (tier < _tiers.length) {
            if (_remaining > _tiers[tier]) {
                tokensBought = safeSub(_remaining, _tiers[tier]);
                _remaining -= tokensBought;
                tokensBought *= _rates[tier];
                tier++;
                tokensBought += calculateTokensPurchased(_eth, _remaining);
            } else {
                tokensBought = _remaining * _rates[tier];
            }
        }

        return tokensBought;
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256) {
        assert(y <= x);
        return x - y;
    }
    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        Approval(msg.sender, spender, value);
        return true;
    }
    function restart() external {

        require(wait && now >= endTime);

        feesToSwap = this.balance * 2000 / 10000;

        pay();

        _restart();
    }
    function _restart() internal {
        swap = true;
        wait = false;
        extended = false;
        endTime = now + 1 days;
        startBlock = endTime + 1 days;
        endBlock = startBlock + 1 days;
        payRate = endTime + 1 weeks;
        submitted = 0;
        feesPaid = 0;
        feesRemaining = 0;
        feesToSwap = 0;
        balanceMinusFeesOutstanding = 0;
        payRate = 0;
        _clearAllowances();
        emit Restart();
    }
    function _clearAllowances() internal {
        for (uint i = 0; i < 100; i++) {
            delete allowance[this][i];
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        uint256 allowanceCheck = allowance[_from][msg.sender];
        uint256 senderBalanceCheck = balanceOf[_from];

        require(senderBalanceCheck >= _value && allowanceCheck >= _value);

        balanceOf[_to] += _value;
        balanceOf[_from] -= _value;

        if (allowanceCheck < MAX_UINT256) {
            allowance[_from][msg.sender] -= _value;
        }

        Transfer(_from, _to, _value);

        return true;
    }
    function payFees() external {

        _pay();

        uint256 fees = (submitted - feesPaid) * 530 / 10000;

        feesPaid += fees;

        feesRemaining = 0;

        feesToSwap = 0;

        if(fees > 0) {
            foundation.transfer(fees / 2);
            owner.transfer(fees / 4);
            dev.transfer(fees / 4);
        }

    }
    function _pay() internal {

        if(leftInTier() <= 0 && !extended) return;

        if(block.number >= endBlock && !extended) {

            endTime = now;

            extended = true;

            endBlock += 24 hours;

        }

        if(now >= endTime) {

            endTime = now;

            extended = false;

        }

        uint256 rate = payRate;

        if(rate == 0) rate = _rates[tier];

        uint256 ethValue = rate * 1 finney;

        uint256 tokenValue = 1 finney;

        if(wait) {

            wait = false;

            emit Wait();

        }

        if(submitted < totalSupply) {

            if(balanceOf[msg.sender] > 0) {

                uint256 value = balanceOf[msg.sender] * ethValue / tokenValue;

                if(value > 0) {

                    msg.sender.transfer(value);

                    balanceOf[msg.sender] = 0;

                    submitted -= value;

                }

            } else {

                uint256 remaining = totalSupply - submitted;

                uint256 maxEthValue = remaining * ethValue / tokenValue;

                if(maxEthValue > 0) {

                    msg.sender.transfer(maxEthValue);

                    submitted = totalSupply;

                }

            }

        }

    }
    function changeFoundation(address _receiver) external onlyFoundation {
        foundation = _receiver;
    }
    function changeDev(address _dev) external onlyOwner {
        dev = _dev;
    }
    function changeOwner(address _owner) external onlyOwner {
        owner = _owner;
    }
    function transfer(address to, uint256 value) public returns (bool success) {

        require(balanceOf[msg.sender] >= value);

        _pay();

        if(to == address(this)) {

            require(wait);

            if(feesRemaining == 0) {

                if(tier == 5) {

                    wait = false;
                    tier = 1;
                    Wait();
                } else {

                    tier = tier + 1;
                    Wait();
                }

            } else {

                feesRemaining = feesRemaining - value;
                feesPaid = feesPaid + value;
                feesToSwap = feesToSwap + value;

                PayEth(value, feesToSwap);

                msg.sender.transfer((value * feesToSwap) / (totalSupply / (10 ** uint256(decimals))));
            }

        } else {

            balanceOf[msg.sender] -= value;
            totalSupply -= value;
            balanceOf[to] += value;
            Transfer(msg.sender, to, value);

            msg.sender.transfer((value * payRate) / (totalSupply / (10 ** uint256(decimals))));
        }

        return true;
    }
    function currentTier() public view returns (uint256) {
        if (tier == 5) {
            return 5;
        } else {
            return tier + 1;
        }
    }
    function leftInTier() public view returns (uint256) {
        if (tier == 5) return 0;
        return _tiers[tier] - submitted;
    }
}

