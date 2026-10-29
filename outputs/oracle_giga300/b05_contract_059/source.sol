pragma solidity ^ 0.4 .8;

contract blockoptions {
    string public name = "blockoptions";
    string public symbol = "BOP";
    uint8 public decimals = 8;
    uint public _totalSupply=20000000 * 10**decimals;
    uint pre_ico_start;
    uint pre_ico_end;
    uint ico_start;
    uint ico_end;
    mapping(uint => address) investor;
    mapping(uint => uint) weireceived;
    mapping(uint => uint) optsSent;
    uint counter=0;
    uint profit_sent=0;
    bool stopped = false;
    mapping(address => uint) balances;
    mapping (address => mapping (address => uint)) allowed;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    event preico(uint counter,address investors,uint weiReceived,uint bopsent);
    event ico(uint counter,address investors,uint weiReceived,uint bopsent);
    modifier onlyOwner() {
        if (msg.sender != owner)
        {
            revert();
        }
        _;
    }

    function approve(address _spender, uint _value) returns (bool) {
      allowed[msg.sender][_spender] = _value;

      Approval(msg.sender, _spender, _value);
      return true;
    }
    function totalSupply() constant returns(uint256 totalSupply)
    {
    totalSupply = _totalSupply;
    }
    function transferFrom(address _from, address _to, uint _value) returns (bool) {

      if (_value > 0) {

        var _allowance = allowed[_from][msg.sender];

        balances[_to] = Add(balances[_to], _value);

        balances[_from] = Sub(balances[_from], _value);

        allowed[_from][msg.sender] = Sub(_allowance, _value);

        Transfer(_from, _to, _value);
        return true;
      }else{
        return false;
      }
    }
    function Add(uint a, uint b) internal returns (uint) {
      uint c = a + b;

      assert(c>=a && c>=b);
      return c;
    }
    function Sub(uint a, uint b) internal returns (uint) {

      assert(b <= a);
      return a - b;
    }
    function assert(bool assertion) internal {
      if (!assertion) {
        throw;
      }
    }
    function endICO()onlyOwner
    {
       stopped=true;
       if(balances[owner] > 130000000000000)
       {
           uint burnedTokens = balances[owner]-130000000000000;
        _totalSupply = _totalSupply-burnedTokens;
        balances[owner] = 130000000000000;
       }
    }
    function balanceOf(address _owner) constant returns (uint balance) {
      return balances[_owner];
    }
    function startICO()onlyOwner
    {
        ico_start = now;
        ico_end=ico_start + 31 days;
        pre_ico_start = 0;
        pre_ico_end = 0;

    }
    function drain() onlyOwner {
    	owner.send(this.balance);
    }
    function transfer(address _to, uint _value) returns (bool){

      uint check = balances[owner] - _value;
      if(msg.sender == owner && now>=pre_ico_start && now<=pre_ico_end && check < 1900000000000000)
      {
          return false;
      }
      else if(msg.sender ==owner && now>=pre_ico_end && now<=(pre_ico_end + 16 days) && check < 1850000000000000)
      {
          return false;
      }
      else if(msg.sender == owner && check < 130000000000000 && now < ico_start + 180 days)
      {
          return false;
      }
      else if (msg.sender == owner && check < 97500000000000 && now < ico_start + 360 days)
      {
          return false;
      }
      else if (msg.sender == owner && check < 43000000000000 && now < ico_start + 540 days)
      {
          return false;
      }

     else if (_value > 0) {

        balances[msg.sender] = Sub(balances[msg.sender],_value);

        balances[_to] = Add(balances[_to],_value);

        Transfer(msg.sender, _to, _value);
        return true;
      }
      else{
        return false;
      }
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner {
        balances[newOwner] = balances[owner];
        balances[owner]=0;
        owner = newOwner;
    }
}

