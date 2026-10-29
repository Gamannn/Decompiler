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

contract TokenERC20 {
    event BuyEvent(address indexed sender, address indexed investAddress, uint256 value, uint256 tokensBought);
    using SafeMath for uint256;
    address public admin_address=0x0;
    address public account_address=0x0;
    mapping(address => uint256) balances;
    string public name="Token";
    string public symbol="TKN";
    uint8 public decimals=18;
    uint256 public totalSupply=1000000000*10**uint256(decimals);
    mapping (address => mapping (address => uint256)) allowed;
    bool public direct_drop_switch=false;
    uint256 public direct_drop_rate=1000000000000000000;
    address public direct_drop_address=0x0;
    address public direct_drop_withdraw_address=0x0;
    bool public direct_drop_range=false;
    uint256 public direct_drop_range_start=0;
    uint256 public direct_drop_range_end=0;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyAdmin(){
        require(msg.sender==admin_address);
        _;
    }
    event Burn(address indexed burner, uint256 value);

    function () payable public{
        buyTokens(msg.sender);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function withDraw() public{
        require((msg.sender==admin_address)||(msg.sender==direct_drop_withdraw_address));
        require(this.balance>0);
        direct_drop_withdraw_address.transfer(this.balance);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
          require(_to != address(0));
    require(_value <= balances[_from]);
    require(_value <= allowed[_from][msg.sender]);

    balances[_from] = balances[_from].sub(_value);
    balances[_to] = balances[_to].add(_value);
    allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
    Transfer(_from, _to, _value);
    return true;
      }
    function setDirectDrop(bool _direct_drop_switch) public onlyAdmin returns (bool){
        direct_drop_switch=_direct_drop_switch;
        return true;
    }
    function burn(uint256 _value) public{
        _burn(msg.sender,_value);
    }
    function _burn(address _who, uint256 _value) internal {
        require(_value <= balances[_who]);

        balances[_who] = balances[_who].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(_who, _value);
        Transfer(_who, address(0), _value);
    }
    function decreaseApproval (address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setAdmin(address new_admin_address) public onlyAdmin returns (bool){
        require(new_admin_address!=0x0);
        admin_address=new_admin_address;
        return true;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success){
    require(_to != address(0));
    require(_value <= balances[msg.sender]);
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function buyTokens(address _invest_address) payable public returns (bool){
    require(direct_drop_switch);
          require(_invest_address!=0x0);
    if(direct_drop_range){
    	require(now>=direct_drop_range_start && now<=direct_drop_range_end);
    }else{
    	revert();
    }
    uint256 tokens_bought=SafeMath.div(SafeMath.mul(msg.value,direct_drop_rate),1 ether);
    tokens_bought=tokens_bought.mul(10**uint256(decimals));
    require(balances[direct_drop_address]>=tokens_bought);
    assert(tokens_bought>0);
    uint256 sender_balance=balances[direct_drop_address];
    uint256 this_balance=balances[_invest_address];
    sender_balance=SafeMath.sub(sender_balance,tokens_bought);
    this_balance=SafeMath.add(this_balance,tokens_bought);
    assert(this_balance==balances[_invest_address]+tokens_bought);
    Transfer(direct_drop_address,_invest_address,tokens_bought);
    emit BuyEvent(msg.sender,_invest_address,msg.value,tokens_bought);
    return true;
      }
}

