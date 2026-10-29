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

contract DRTHEREM {
    using SafeMath for uint256;
    address public owner;
    address private newOwner;
    string public constant name = "DRITHERE";
    string public constant symbol = "DRTHER";
    uint8 public constant decimals = 6;
    uint256 _totalSupply = 100000000000000000000000000;
    uint256 public Price = 1000000000000000000;
    mapping(address => mapping (address => uint256)) allowed;
    mapping(address => uint256) balances;
    uint256 public money = 0;
    uint256 public totalSupply = _totalSupply;
    uint256[10] public chartPrice = [
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000,
    1000000000000000000];
    uint256[10] public chartVolume = [
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000,
    100000000000000000000000000];
    uint256 public BlockTime;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        if (_to != address(this)) {
            require(balances[_to].add(_value) > balances[_to]);
        } else {
            require(chartVolume[9] >= _value);

            uint256 market_value = chartVolume[9];

            uint256 amount = _value.mul(market_value).div(totalSupply.sub(chartVolume[9]));
            money = money.add(amount);
            totalSupply = totalSupply.sub(_value);
            market_value = market_value.sub(amount);
            chartVolume[9] = market_value;
            updateBlockTime();
            emit Transfer(_from, _to, _value);
            allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
            return true;
        }
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function updateBlockTime() internal {
        uint256 time = now;
        if (time > BlockTime) {
            BlockTime = time;
            price = price;
            uint256 amount = price.mul(balanceOf(address(this))).div(totalSupply);
            chartVolume[9] = chartVolume[9].sub(amount);
            totalSupply = totalSupply.sub(amount);
            price = price.add(price.mul(balanceOf(address(this))).div(totalSupply));
            updateBlockTime();
        }
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function changeOwner(address _owner) public onlyOwner{
        require(_owner != address(0));
        newOwner = _owner;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);
        if (_to != address(this)) {
            require(_value + balances[_to] >= balances[_to]);
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        } else {
            require(Price > _value);
            uint256 amount = _value.mul(chartVolume[chartVolume.length - 1]).div(totalSupply.sub(_value));
            require(amount <= this.balance);
            money += amount;
            totalSupply -= _value;
            Price = this.balance.div(totalSupply);
            chartPrice.push(Price);
            chartVolume.push(money);
            BlockTime = now;
            emit Transfer(msg.sender, _to, _value);

            if (totalSupply == 0) {
                Price = this.balance.div(money);
                chartPrice[0] = Price;
                chartVolume[0] = money;
                BlockTime = now;
            }
            msg.sender.transfer(amount);
        }
        return true;
    }
    function confirmOwner() public {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function () payable public{
        require(msg.value > 0);
        require(msg.value >= Price);
        require(msg.value <= Price*10);

        buyTokens(msg.value,msg.sender);
    }
    function buyTokens(uint256 tokens, address investor) private{

        require(tokens >= Price);
        require(tokens <= Price*10);

        uint256 tokenAmount = tokens.div(10);

        require(tokenAmount > 0);

        require(balances[investor].add(tokenAmount) > balances[investor]);

        totalSupply += tokenAmount;
        balances[investor] += tokenAmount;

        money += tokens.mul(10).div(8);
        money = money.sub(money.mul(totalSupply).div(_totalSupply));

        require(money>0);
        chartVolume[BlockTime%10]+=money;
        chartPrice[BlockTime%10]=money.mul(_totalSupply).div(totalSupply);

        require(chartPrice[BlockTime%10]>0);

        updateChart();

        investor.transfer(tokens.mod(money));
    }
    function updateChart() private{

        BlockTime=now;
        chartVolume[BlockTime%10]=money;
        chartPrice[BlockTime%10]=money.mul(_totalSupply).div(totalSupply);
    }
}

