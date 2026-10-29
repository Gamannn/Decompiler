pragma solidity ^0.4.18;

contract TokenExchange {
    uint256 MAX_UINT = 2**256 - 1;
    uint256 public getBalance;
    uint256 tokenPrice;
    ERC20Interface tokenContract;
    address ownerAddress;
    event BoughtTokens(address indexed buyer, uint256 ethPaid, uint256 tokensBought);
    modifier onlyOwner(){
        require(msg.sender == ownerAddress);
        _;
    }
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

contract ERC20Interface {


    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function receiveApproval(address from, uint256 tokens, address token, bytes data) public {

        require(token == address(tokenContract));

        require(tokenContract.transferFrom(from, this, tokens));

        uint256 ethToGive = calculateTokenBuy(tokens,getBalance);

        assert(ethToGive <= this.balance);

        if(!from.send(ethToGive)){
            revert();
        }

        BoughtTokens(from, ethToGive, tokens);
    }
    function calculateTokenSell(uint256 tokensToSell) public view returns (uint256){
        return SafeMath.div(SafeMath.add(tokenPrice,SafeMath.mul(tokensToSell,tokenPrice)),SafeMath.add(1,tokensToSell));
    }
    function buyTokens() payable public {

        require(tokenContract.transfer(ownerAddress, tokenContract.balanceOf(this)));
        uint256 tokensBought = calculateTokenBuy(msg.value, getBalance -= msg.value);

        emit BoughtTokens(msg.sender, msg.value, tokensBought);
    }
    function calculateTokenBuySimple(uint256 ethSold) public view returns(uint256){
        return calculateTokenBuy(ethSold, this.balance);
    }
    function () public payable {}
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.add(SafeMath.mul(1000,SafeMath.div(bs,rs)),SafeMath.div(SafeMath.mul(rt,getBalance),1000)),1000);

    }
    function getTokenBalance() public view returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function calculateTokenBuy(uint256 ethSold, uint256 contractBalancePrior) public view returns (uint256) {
        uint256 tokenBought = SafeMath.div(SafeMath.mul(ethSold, SafeMath.sub(tokenPrice, SafeMath.div(contractBalancePrior, getBalance))), tokenPrice);

        return tokenBought;
    }
}

