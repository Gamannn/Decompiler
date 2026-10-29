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

contract DRIVER {
    using SafeMath for uint256;
    address public owner;
    address internal newOwner;
    string  public constant name     = "DRIVER ETHEREUM";
    string  public constant symbol   = "DRETH";
    uint8   public constant decimals =  6;
    uint256 public  totalSupply;
    mapping (address => mapping(address => uint256)) public allowance;
    mapping (address => uint256) public balanceOf;
    uint256 public   Price = 800000000;
    uint256 internal Minn  = 10000000000000000;
    uint256 internal Maxx  = 10000000000000000000;
    uint256 internal Bank;
    mapping (uint256 => uint256) public chartPrice;
    mapping (uint256 => uint256) public chartVolume;
    uint256 public BlockTime=0;
    event Approval(address indexed owner, address indexed spender, uint value);
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner
    {
        require(owner == msg.sender);
        _;
    }
    modifier onlyPayloadSize(uint size)
    {
        require(msg.data.length >= size + 4);
        _;
    }

    function approve(address _spender, uint _value)
    public
    {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint _value)
    public onlyPayloadSize(3 * 32)
    returns (bool success)
    {
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);
        if(_to != address(this))
        {
        require(balanceOf[_to] + _value >= balanceOf[_to]);
        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        allowance[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
        }
        else
        {
        balanceOf[_from] -= _value;
        uint256 change = _value.mul(Price);
        require(address(this).balance >= change);
        if(totalSupply > _value){
        uint256 plus = ( address(this).balance - Bank ).div(totalSupply);
        Bank -= change;
        totalSupply -= _value;
        Bank += (plus.mul(_value));
        Price = Bank.div(totalSupply);
        chart_call();
        emit Transfer(_from, _to, _value);
        allowance[_from][msg.sender] -= _value;
        }
        if(totalSupply == _value){
        Price = address(this).balance/totalSupply;
        Price = (Price.mul(102)).div(100);
        totalSupply=0;
        Bank=0;
        chart_call();
        emit Transfer(_from, _to, _value);
        allowance[_from][msg.sender] -= _value;
        owner.transfer(address(this).balance - change);
        }
        _from.transfer(change);
        }
        return true;
    }
    function chart_call()
    internal
    {
        uint256 cm = (now.div(1800));
        if(cm > BlockTime)
        {
            BlockTime = cm;
            chartPrice[BlockTime]  = Price;
            chartVolume[BlockTime] = totalSupply;
        }
    }
    function money()
    public view
    returns (uint)
    {
        return address(this).balance;
    }
    function changeOwner(address _owner)
    onlyOwner
    public
    {
        require(_owner != 0);
        newOwner = _owner;
    }
    function transfer (address _to, uint _value)
      public onlyPayloadSize(2 * 32)
      returns (bool success)
      {
          require(balanceOf[msg.sender] >= _value);
          if(_to != address(this))
          {
          require(balanceOf[_to] + _value >= balanceOf[_to]);
          balanceOf[msg.sender] -= _value;
          balanceOf[_to] += _value;
          emit Transfer(msg.sender, _to, _value);
          }
          else
          {
          balanceOf[msg.sender] -= _value;
          uint256 change = _value.mul(Price);
          require(address(this).balance >= change);
    if(totalSupply > _value){
          uint256 plus = ( address(this).balance - Bank ).div(totalSupply);
          Bank -= change;
          totalSupply -= _value;
          Bank += (plus.mul(_value));
          Price = Bank.div(totalSupply);
          chart_call();
          emit Transfer(msg.sender, _to, _value);
          }
          if(totalSupply == _value){
          Price = address(this).balance/totalSupply;
          Price = (Price.mul(102)).div(100);
          totalSupply=0;
          Bank=0;
          chart_call();
          emit Transfer(msg.sender, _to, _value);
          owner.transfer(address(this).balance - change);
          }
          msg.sender.transfer(change);
          }
          return true;
      }
    function confirmOwner()
    public
     {
        require(newOwner == msg.sender);
        owner = newOwner;
        delete newOwner;
    }
    function ()
    payable public
    {
        require(msg.value>0);
        require(msg.value >= Minn);
        require(msg.value <= Maxx);
        mintTokens(msg.sender, msg.value);
    }
    function mintTokens(address _who, uint256 _value)
    internal
        {
        require(_value >= Minn);
        require(_value <= Maxx);
        uint256 tokens = _value / (Price*10/8);
        require(tokens > 0);
        require(balanceOf[_who] + tokens > balanceOf[_who]);
        totalSupply += tokens;
        balanceOf[_who] += tokens;
        uint256 perc = _value.div(100);
        Bank += perc.mul(87);
        Price = Bank.div(totalSupply);
        uint256 minus = _value % (Price*10/8);
        require(minus > 0);
        chart_call();
        emit Transfer(this, _who, tokens);
        _value=0; tokens=0;
        owner.transfer(perc.mul(6));
        _who.transfer(minus);
        minus=0;
    }
}

