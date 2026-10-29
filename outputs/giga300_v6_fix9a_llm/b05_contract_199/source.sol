pragma solidity ^0.4.24;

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

contract DRITHEREUM {
    address public owner;
    address internal newOwner;
    string public constant name = "DRITHEREUM";
    string public constant symbol = "DRETH";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 100000000 * 10 ** uint256(decimals);
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public balanceOf;
    uint256 public Price = 1000000000000000000;
    uint256 internal money_ = 0;
    uint256 internal constant maxRate = 1000000000000000000;
    uint256 internal constant minRate = 1000000000000000000;
    uint256 internal constant rateStep = 1000000000000000000;
    mapping (uint256 => uint256) public chartPrice;
    mapping (uint256 => uint256) public chartVolume;
    uint256 public BlockTime;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        if (_to != address(this)) {
            require(balanceOf[_to] + _value > balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            balanceOf[_from] -= _value;
            uint256 amount = SafeMath.div(SafeMath.mul(_value, Price), maxRate);
            require(amount <= address(this).balance);

            if (totalSupply > _value) {
                uint256 calcPrice = SafeMath.sub(Price, SafeMath.div(SafeMath.mul((SafeMath.sub(totalSupply, _value) - balanceOf[address(this)]), Price), SafeMath.sub(totalSupply, _value)));
                Price = calcPrice;
                chartPrice[BlockTime] = Price;
                chartVolume[BlockTime] = totalSupply;
                BlockTime = now;
            }

            emit Transfer(_from, _to, _value);
            allowance[_from][msg.sender] -= _value;
        }

        if (totalSupply == _value) {
            Price = SafeMath.div(address(this).balance, totalSupply);
            Price = SafeMath.mul(Price, 100);
            Price = SafeMath.div(Price, 100);
            totalSupply = 0;
            Price = 0;
            BlockTime = 0;
            chartPrice[BlockTime] = Price;
            chartVolume[BlockTime] = totalSupply;
            msg.sender.transfer(address(this).balance - amount);
        }

        _from.transfer(amount);
        return true;
    }
    function money() public view returns (uint256) {
        return this.balance;
    }
    function changeOwner(address _newOwner) public onlyOwner {
        require(_newOwner != address(0));
        newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_value <= balanceOf[msg.sender]);
        if (_to != address(this)) {
            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        } else {
            balanceOf[msg.sender] -= _value;
            uint256 market_value = SafeMath.mul(Price, _value);
            require(market_value <= address(this).balance);
            if (totalSupply > _value) {
                uint256 profit = SafeMath.sub(SafeMath.sub(address(this).balance, Price), SafeMath.sub(totalSupply, _value));
                totalSupply -= _value;
                Price = SafeMath.div(SafeMath.add(profit, Price), totalSupply);
                chartPrice[BlockTime] = Price;
                chartVolume[BlockTime] = totalSupply;
                BlockTime = now;
            }
            if (totalSupply == _value) {
                Price = address(this).balance / totalSupply;
                Price = SafeMath.div(SafeMath.mul(Price, 100), 99);
                totalSupply = 0;
                Price = 0;
                chartPrice[BlockTime] = Price;
                chartVolume[BlockTime] = totalSupply;
                owner.transfer(address(this).balance - market_value);
            }
            msg.sender.transfer(market_value);
            emit Transfer(msg.sender, _to, _value);
        }
        return true;
    }
    function confirmOwner() public {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
    }
    function () payable public {
        require(msg.value > 0);
        require(msg.value >= minRate);
        require(msg.value <= maxRate);

        buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address _investor, uint256 _invest) internal {

        require(_invest >= minRate);
        require(_invest <= maxRate);

        uint256 tokens = _invest / (10 * totalSupply / 8);

        require(tokens > 0);

        require(balanceOf[_investor] + tokens > balanceOf[_investor]);

        totalSupply += tokens;
        balanceOf[_investor] += tokens;

        uint256 fee = SafeMath.div(SafeMath.mul(_invest, 100), 1000);

        money_ += fee;

        totalSupply = SafeMath.div(SafeMath.mul(totalSupply, money_), 10 * totalSupply / 8);

        require(fee % (totalSupply / 1000000000000000000) != 0);

        updateChart();

        emit Transfer(this, _investor, tokens);

        owner.transfer(SafeMath.div(SafeMath.mul(fee, 6), 100));

        _investor.transfer(fee % (totalSupply / 1000000000000000000));
    }
    function updateChart() internal {
        uint256 currentTime = now;

        if(currentTime > BlockTime){
            BlockTime = currentTime;
            chartPrice[BlockTime] = totalSupply;
            chartVolume[BlockTime] = money_;
        }
    }
}

