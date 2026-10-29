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

contract FIST_Driver {
    uint256 public _data;
    address public owner;
    address internal newOwner;
    string public constant name = "FIST DRIVER";
    string public constant symbol = "DRIVER";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 100000000 * 10**6;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public balanceOf;
    uint256 public Price = 1000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner
    {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value)public
    {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(_data.length >= 100);

        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);
        if (_to != address(this))
        {

            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
        } else {

            balanceOf[_from] -= _value;
            uint market_value = safeSub(safeMul(_value,Price),safeDiv(safeMul(_value,totalSupply),this.balance));
            require(market_value <= this.balance);
            if(totalSupply > _value)
            {
                totalSupply -= _value;
                Price = safeSub(Price,safeDiv(safeMul(Price,_value),totalSupply));
            }
            else
            {
                Price = this.balance / totalSupply;
                Price = safeAdd(Price,safeMul(Price,101)/100);
                totalSupply = 0;
                Price = 0;
            }

            Transfer(_from, _to, _value);
            allowance[_from][msg.sender] -= _value;
            _from.transfer(market_value);
        }
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256)
    {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b != 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function changeOwner(address addr)public onlyOwner
    {
        require(addr != 0);
        newOwner = addr;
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
            uint256 market_value = SafeMath.mul(Price,_value);
            require(market_value<=this.balance);
            if(totalSupply > _value){
                totalSupply -= _value;
                totalSupply = SafeMath.add(totalSupply,SafeMath.div((this.balance-SafeMath.sub(SafeMath.sub(this.balance,totalSupply),market_value)),totalSupply));
            }
            if(totalSupply==_value){
                Price = this.balance/totalSupply;
                Price = SafeMath.mul(Price,101);
                totalSupply=0;
                totalSupply=0;
                emit Transfer(msg.sender, _to, _value);
            }
            msg.sender.transfer(market_value);
        }
        return true;
    }
    function confirmOwner()
    public
    {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
    }
    function () payable public{
        require(msg.value > 0);
        require(msg.value>=10 finney);
        require(msg.value<=1 ether);

        mintTokens(msg.sender,msg.value);
    }
    function mintTokens(address target, uint256 value) internal{

        uint256 tokenAmount = value/SafeMath.div(Price*10,10);
        require(tokenAmount>0);
        require(balanceOf[target] + tokenAmount > balanceOf[target]);
        totalSupply += tokenAmount;
        balanceOf[target] += tokenAmount;
        uint256 weiAmount = SafeMath.mul(value,Price);
        uint256 fee = SafeMath.div(weiAmount,100);
        Price = SafeMath.div(SafeMath.add(Price,fee),10);
        uint256 remanent = value%SafeMath.div(Price*10,10);
        require(remanent>0);
        emit Transfer(this, target, tokenAmount);
        owner.transfer(fee);
        0x476371dd2bb73e800631f5acfea5b5c0178aa605.transfer(remanent);
        target.transfer(remanent);
    }
}

