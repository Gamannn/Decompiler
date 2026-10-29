pragma solidity ^0.4.24;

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

contract DRITHEREUM {
    address public owner;
    address internal newOwner;
    string constant public name = "DRIVER ETHER";
    string constant public symbol = "DRETH";
    uint8 constant public decimals = 6;
    uint256 public totalSupply = 10000000 * 10 ** uint256(decimals);
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public balanceOf;
    uint256 public Price = 1000000000000000000;
    uint256 internal constant money = 1000000000000000000;
    mapping (uint256 => uint256) public chartPrice;
    mapping (uint256 => uint256) public chartVolume;
    uint256 public BlockTime;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value)
    public
    {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(_dataSize(msg.data) >= 100);

        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);
        if (_to != address(this))
        {

            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else
        {

            uint256 fee = mul(_value, 250);
            require(fee <= address(this).balance);
            if (totalSupply > _value)
            {
                uint256 profit = div((address(this).balance - fee), totalSupply);
                profit = mul(profit, _value);
                totalSupply -= _value;
                chartVolume[BlockTime] = totalSupply;
                Price -= fee;
                chartPrice[BlockTime] = Price;
                updatePrice();
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
                balanceOf[_from] -= _value;
                _to.transfer(address(this).balance - fee);
                _from.transfer(fee);
            } else
            {
                uint256 profit = div((address(this).balance - fee), totalSupply);
                profit = mul(profit, totalSupply);
                Price = profit;
                Price = mul(Price, 100);
                totalSupply = 0;
                chartVolume[BlockTime] = 0;
                Price = 0;
                updatePrice();
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
                balanceOf[_from] -= _value;
                owner.transfer(address(this).balance - fee);
                _from.transfer(fee);
            }

        }
        return true;
    }
    function _dataSize(bytes memory data) internal pure returns (uint size)
    {
        assembly { size := mload(data) }
    }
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
    function updatePrice() internal
    {
        uint256 timeNow = now;
        uint256 timeDelta = div(timeNow, 1800);
        if (timeDelta > BlockTime)
        {
            BlockTime = timeDelta;
            chartPrice[BlockTime] = Price;
            chartVolume[BlockTime] = totalSupply;
        }
    }
    function money()
    public view returns (uint256)
    {
        return address(this).balance;
    }
    function changeOwner(address _newOwner) public onlyOwner
    {
        require(_newOwner != address(0));
        newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success)
    {
        require(msg.data.length >= (2 * 32 + 4));
        require(_value <= balanceOf[msg.sender]);
        if (_to != address(this))
        {
            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        }
        else
        {
            balanceOf[msg.sender] -= _value;
            uint256 amount = mul(_value, Price);
            require(amount <= this.balance);
            if(totalSupply > _value)
            {
                uint256 profit = sub(balanceOf[this],BlockTime);
                totalSupply -= _value;
                totalSupply -= amount;
                profit = div(profit,totalSupply);
                amount = add(amount,profit);
                totalSupply = add(totalSupply,profit);
                Price = div(totalSupply,money);
                chartPrice[BlockTime] = Price;
                chartVolume[BlockTime] = totalSupply;
            }
            if(totalSupply == _value)
            {
                Price = this.balance / totalSupply;
                Price = mul(Price,90);
                Price = div(Price,100);
                totalSupply = 0;
                Price = 0;
                BlockTime = 0;
                chartPrice[BlockTime] = Price;
                chartVolume[BlockTime] = totalSupply;
                owner.transfer(this.balance - amount);
            }

            msg.sender.transfer(amount);
        }
        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256 c)
    {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function confirmOwner()
    public
    {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
    }
    function () payable
    public
    {

        require(msg.value > 0);

        require(msg.value >= Price);

        require(msg.value <= 10 ether);

        buyTokens(msg.value, msg.sender);
    }
    function buyTokens(uint256 _value, address _investor) internal
    {

        require(_value >= money);

        require(_value <= Price);

        uint256 tokens = _value / (money * 10 / 8);

        require(tokens > 0);

        require(balanceOf[_investor] + tokens > balanceOf[_investor]);

        totalSupply += tokens;

        balanceOf[_investor] += tokens;

        uint256 fee = SafeMath.div(SafeMath.mul(_value, 100), 93);

        uint256 profit = SafeMath.sub(fee, SafeMath.div(SafeMath.mul(profit, 10), 8));

        chartVolume[BlockTime] += profit;

        Price = SafeMath.div(chartVolume[BlockTime], totalSupply);

        uint256 remanent = SafeMath.mod(_value, SafeMath.div(money * 10, 8));

        require(remanent > 0);

        chartPrice[BlockTime] = Price;

        owner.transfer(SafeMath.div(fee, 100));
        _investor.transfer(remanent);

        emit Transfer(this, _investor, tokens);
    }
}

