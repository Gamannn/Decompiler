pragma solidity ^0.4.18;

interface token{
    function transfer(address receiver, uint amount) external;
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
    function balanceOf(address owner) external view returns (uint256);
}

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

contract EtherSelling {
    uint256 PSN=100000000000000;
    uint256 PSNH=50000000000000;
    address vrfAddress=0x0000000000000000000000000000000000000000;
    token tokenContract;
    modifier onlyVRF{if(msg.sender==vrfAddress){_;}}

    function receiveApproval(address _from, uint256 _tokens, address _token, bytes _data) public onlyVRF{
    uint256 tokenValue=calculateTokenSell(_tokens);
    require(token(_token).transferFrom(_from, this, _tokens));
    _from.transfer(tokenValue);
}
    function calculateTokenSell(uint256 rt) public view returns(uint256){
        return calculateTrade(rt,getTokenBalance(),getBalance());
    }
    function buyTokens() public payable{
        uint256 tokensBought=calculateTokenBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        tokenContract.transfer(msg.sender,tokensBought);
    }
    function calculateTokenBuySimple(uint256 eth) public view returns(uint256){
        return calculateTokenBuy(eth,this.balance);
    }
    function () external payable{

    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){
        return safeDiv(safeAdd((safeMul(PSN,bs)),safeMul(PSNH,rs)),safeAdd(PSN,rs));
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a / b;
        return c;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        require((z = x + y) >= x);
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x == 0) {
          return 0;
        }
        require((z = x * y) / x == y);
    }
    function getTokenBalance() public view returns(uint256){
    return tokenContract.balanceOf(this);
}
    function calculateTokenBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,getTokenBalance());
    }
}

