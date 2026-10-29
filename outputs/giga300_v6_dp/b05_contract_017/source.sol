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

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenSale {
    event onBuyToken(address indexed sender, uint256 indexed value, uint256 amount);
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    uint256 public sellPrice;
    uint256 public minLot;
    address public constant payto1 = 0x4DF46817DC0E8DD69D7DA51B0E2347F5EFDB9671;
    address public constant payto2 = 0xD58F863DE3BB877F24996291CC3C659B3550D58E;
    address public constant payto3 = 0x574C4Db1E399859753A09D65B6C5586429663701;
    uint256 public constant share1 = 800;
    uint256 public constant share2 = 100;
    uint256 public constant share3 = 5;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function WithdrawEther(uint256 amount) onlyOwner public returns (bool){
        if(this.balance < amount){
            owner.transfer(amount);
            return true;
        }else{
            return false;
        }
    }
    function BuyToken () payable public{
        uint256 amount = msg.value.div(sellPrice);
        uint256 tokens = token.balanceOf(this);

        if (msg.value > tokens*sellPrice){
            amount = msg.value - tokens*sellPrice;
        }

        if(amount>0){
            msg.sender.transfer(amount);
        }

        if(amount<=minLot){return;}

        token.transfer(msg.sender,amount);

        payto1.transfer((msg.value*share1)/1000);
        payto2.transfer((msg.value*share2)/1000);
        payto3.transfer((msg.value*share3)/1000);

        emit onBuyToken(msg.sender,msg.value,amount);
    }
    function SetPrice(uint256 _newSellPrice) public onlyOwner{
        sellPrice = _newSellPrice * 1 ether;
    }
    function WithdrawToken(uint256 amount) onlyOwner public returns (bool success) {
        return token.transfer(owner, amount);
    }
    function SetMinLot(uint256 newMinLot) public onlyOwner{
        if(newMinLot>=5){
            minLot = newMinLot;
        }else revert();
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable public{
        BuyToken();
    }
}

