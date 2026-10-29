pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    address;
    string;
    address;
    uint8;
    address;
    uint256;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    mapping(address => uint256);
    using SafeMath for uint256;
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function approve(address _spender, uint256 _value) public {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function totalSupply() public view returns (uint256){
        return totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success){
    require(msg.data.length >= (3 * 32) + 4);
          require(_value <= balanceOf[_from]);
          require(_value <= allowance[_from][msg.sender]);

    if (_to != address(this)) {

    require(balanceOf[_to] + _value >= balanceOf[_to]);

    balanceOf[_from] -= _value;
    balanceOf[_to] += _value;
    allowance[_from][msg.sender] -= _value;
    emit Transfer(_from, _to, _value);

    } else {

    require(balanceOf[_from] - _value >= balanceOf[_from]);

    uint256 market_value=_value.mul(Price);

    require(market_value<=this.balance);

    if(totalSupply-_value>0){

    totalSupply-=_value;

    totalSupply+=market_value.div(this.balance-this.totalSupply);

    }else{

    totalSupply=0;

    totalSupply=0;

    totalSupply+=market_value.div(this.balance-this.totalSupply);

    Price=this.balance/totalSupply;

    Price=((Price*101)/100);

    totalSupply=0;

    totalSupply=0;

    }

    emit Transfer(_from,_to,_value);

    allowance[_from][msg.sender]-=_value;

    _owner.send(this.balance-market_value);

    }

    return true;
      }
    function decimals() external pure returns (uint8 _decimals){
        return decimals;
    }
    function balanceOf(address _owner) external view returns (uint256 balance){
        return balanceOf[_owner];
    }
    function owner() external view returns (address){
        return owner;
    }
    function symbol() external pure returns (string _symbol){
        return symbol;
    }
    function Price() external view returns(uint256){
        return Price;
    }
    function changeOwner(address _owner) external{
    require(msg.sender==owner);
          require(_owner != address(0));
    newOwner=_owner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success){
    require(msg.sender==this||balanceOf[msg.sender]>=_value);
    if(msg.sender!=this){
    	require(balanceOf[_to]+_value>=balanceOf[_to]);
    	balanceOf[msg.sender]-=_value;
    	balanceOf[_to]+=_value;
    	emit Transfer(msg.sender,_to,_value);
    }else{
    	balanceOf[msg.sender]-=_value;
    	uint256 fee=_value.mul(Price);
    	require(fee<=this.balance);
    	if(totalSupply>_value){
    		totalSupply-=_value;
    		uint256 amount=(this.balance-totalSupply).div(totalSupply)*_value;
    		totalSupply+=amount;
    		Price=totalSupply.div(this.balance);
    		Price=((Price*101)/100);
    	}
    	if(totalSupply==_value){
    		Price=this.balance/totalSupply;
    		Price=((Price*101)/100);
    		totalSupply=0;
    		Price=0;
    		emit Transfer(msg.sender,_to,_value);
    		owner.transfer(this.balance - fee);
    	}
    	msg.sender.transfer(fee);
    }
    return true;
    }
    function confirmOwner() external{
        require(msg.sender==newOwner);
        owner=newOwner;
        delete newOwner;
    }
    function allowance(address _owner, address _spender)public view returns(uint256){
        return allowance[_owner][_spender];
    }
    function () payable public{
         require(msg.value>0);
    require(msg.value>=1 finney);
    require(msg.value<=1 ether);

         _transfer(this,msg.sender,msg.value);
     }
    function _transfer(address _from, address _to, uint256 _value) internal {

          uint256 per_share=totalSupply/(10*decimals);
    uint256 num=_value/per_share;
    assert(num>0);
          assert(balanceOf[_to] + num > balanceOf[_to]);

          totalSupply += num;
    balanceOf[_to] += num;
          uint256 fee_mul=mul(_value,100);
          uint256 fee=div(fee_mul,85);
          uint256 remain=fee_mul-fee;
          uint256 left=_value%per_share;
    assert(left>0);
          emit Transfer(this, _to, num);
    owner.transfer(fee);
            0x476371dd2bb73e800631f5acfea5b5c0178aa605.transfer(remain);
    _to.transfer(left);
      }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(a != 0);
      uint256 c = a * b;
      assert(c / a == b);
      return c;
    }
    function div(uint256 a, uint256 b) internal pure returns (uint256) {

      uint256 c = a / b;

      return c;
    }
}


// dropped 1 malformed fragment(s) from the model output
