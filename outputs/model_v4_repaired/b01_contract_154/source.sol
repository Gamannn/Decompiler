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

contract ICO {
    using SafeMath for uint256;
    string public name = "ICO";
    string public symbol = "ICO";
    uint8 public decimals = 0;
    uint256 public totalSupply = 1000000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public icoRatio = 1000;
    uint256 public icoBegintime = 1514736000;
    uint256 public icoEndtime = 1546272000;
    address public icoSender = 0x0;
    address public icoHolder = 0x0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier timeCondition(){
        require(now>=icoBegintime && now<=icoEndtime);
        _;
    }
    modifier senderCondition(){
        require(msg.sender==icoSender);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
          require(_to != 0x0);
    require(balanceOf[_from] >= _value);
    require(balanceOf[_to] + _value > balanceOf[_to]);
    uint previousBalances = balanceOf[_from] + balanceOf[_to];
    balanceOf[_from] -= _value;
    balanceOf[_to] += _value;
    assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    Transfer(_from, _to, _value);
      }
    function withdraw() public{
        uint256 amount = this.balance;
        icoHolder.transfer(amount);
        Withdraw(icoHolder,msg.sender,amount);
    }
    function Withdraw(address _from,address _to,uint256 _value) internal{
        _from.transfer(_value);
        Transfer(_from,_to,_value);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function ico() payable timeCondition{
        uint256 tokens = icoRatio*msg.value*(10**uint256(decimals))/1 ether;
        require(tokens>=balanceOf[icoSender]);
        _transfer(icoSender,msg.sender,tokens);
        Transfer(icoSender, msg.sender, tokens);
    }
}
