pragma solidity ^0.4.25;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ALFA {
    using SafeMath for uint256;
    uint256 internal Bank=0;
    string public constant name="OnUp TOKEN";
    string public constant symbol="OnUp";
    uint8  public constant decimals=6;
    uint256 public price=700000000;
    uint256 public totalSupply;
    mapping(address=>mapping(address=>uint256))public allowance;
    mapping(address=>uint256)public balanceOf;
    address  ref1 = 0x0000000000000000000000000000000000000000;
    address  ref2 = 0x0000000000000000000000000000000000000000;
    address  ref3 = 0x0000000000000000000000000000000000000000;
    address  ref4 = 0x0000000000000000000000000000000000000000;
    address  ref5 = 0x0000000000000000000000000000000000000000;
    address public owner;
    address internal constant insdr = 0xaB85Cb1087ce716E11dC37c69EaaBc09d674575d;
    address internal constant advrt = 0x28fF20D2d413A346F123198385CCf16E15295351;
    address internal constant spcnv = 0x516e0deBB3dB8C2c087786CcF7653fa0991784b3;
    mapping (address => address) public referrerOf;
    mapping (address => uint256) public prevOf;
    mapping (address => uint256) public summOf;
    event Approval(address indexed owner,address indexed spender,uint value);
    event Transfer(address indexed from,address indexed to,uint value);
    modifier onlyPayloadSize(uint size){require(msg.data.length >= size + 4); _;}

    function approve(address _spender,uint _value)public{allowance[msg.sender][_spender]=_value; emit Approval(msg.sender,_spender,_value);}
    function transferFrom(address _from,address _to,uint _value)
    public onlyPayloadSize(3*32)returns(bool success){
        require(balanceOf[_from]>=_value);require(allowance[_from][msg.sender]>=_value);
        if(_to!=address(this)){
            if(msg.sender==spcnv){require(_value<10000001);}
            require(balanceOf[_to]+_value>=balanceOf[_to]);
            balanceOf[_from]-=_value;balanceOf[_to]+=_value;
            allowance[_from][msg.sender]-=_value;
            emit Transfer(_from,_to,_value);
        }else{require(_from!=spcnv);
        balanceOf[_from]-=_value;uint256 change=_value.mul(price);
        require(address(this).balance>=change);
        if(totalSupply>_value){
            uint256 plus=(address(this).balance-Bank).div(totalSupply);
            Bank-=change;
            totalSupply-=_value;
            Bank+=(plus.mul(_value));
            price=Bank.div(totalSupply);
            emit Transfer(_from,_to,_value);
            allowance[_from][msg.sender]-=_value;}
        if(totalSupply==_value){
            price=address(this).balance.div(totalSupply);
            price=(price.mul(101)).div(100);totalSupply=0;Bank=0;
            emit Transfer(_from,_to,_value);allowance[_from][msg.sender]-=_value;
            owner.transfer(address(this).balance - change);}
        _from.transfer(change);}return true;
    }
    function transfer(address _to,uint _value)
    public onlyPayloadSize(2*32)returns(bool success){
      require(balanceOf[msg.sender]>=_value);
      if(_to!=address(this)){
          if(msg.sender==spcnv){require(_value<10000001);}
          require(balanceOf[_to]+_value>=balanceOf[_to]);
          balanceOf[msg.sender] -=_value;
          balanceOf[_to]+=_value;
          emit Transfer(msg.sender,_to,_value);
      }else{require(msg.sender!=spcnv);
      balanceOf[msg.sender]-=_value;uint256 change=_value.mul(price);
      require(address(this).balance>=change);
      if(totalSupply>_value){
          uint256 plus=(address(this).balance-Bank).div(totalSupply);
          Bank-=change;totalSupply-=_value;Bank+=(plus.mul(_value));
          price=Bank.div(totalSupply);
          emit Transfer(msg.sender,_to,_value);}
      if(totalSupply==_value){
          price=address(this).balance.div(totalSupply);
          price=(price.mul(101)).div(100);totalSupply=0;Bank=0;
          emit Transfer(msg.sender,_to,_value);
          owner.transfer(address(this).balance-change);}
      msg.sender.transfer(change);}return true;
    }
    function()payable public{
        require(msg.value >= 10000000000000000);
        require(msg.value <= 30000000000000000000);
        require(isContract(msg.sender)==false);
        if( msg.sender!=insdr ){
            ref1=0x0000000000000000000000000000000000000000;
            ref2=0x0000000000000000000000000000000000000000;
            ref3=0x0000000000000000000000000000000000000000;
            ref4=0x0000000000000000000000000000000000000000;
            ref5=0x0000000000000000000000000000000000000000;
            if(msg.sender!= advrt && msg.sender!=owner){CheckPrivilege();}else{mintTokens();}
        }else{Bank+=(msg.value.div(100)).mul(90);price=Bank.div(totalSupply);}
    }
}
