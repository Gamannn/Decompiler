pragma solidity ^0.4.18;

contract Token {

    function balanceOf(address _owner) constant returns (uint256);
    function transfer(address _to, uint256 _value) returns (bool);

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

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

}

contract Exchange {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 feeMakeOrder = 10;
    uint256 feeCancelOrder = 10;
    Token tokenContract;
    address ownerAddress;
    event BuyEvent(address indexed buyer, uint256 eth, uint256 tokens);
    event SellEvent(address indexed seller, uint256 eth, uint256 tokens);
    modifier onlyOwner(){
        require(msg.sender == ownerAddress);
        _;
    }

    function receiveApproval(address _from, uint256 _tokens, address _token, bytes _data) public payable{
        require(_from == msg.sender);
        uint256 amountToPay = calculateTokenBuy(_tokens, this.balance);
        tokenContract.transferFrom(_from, this, _tokens);
        _from.transfer(amountToPay);
    }
    function calculateTokenSell(uint256 tokensToSell) public view returns (uint256){
        uint256 tokens = tokenContract.balanceOf(this);
        uint256 ethBalance = this.balance;
        return calculateTrade(tokensToSell, tokens, ethBalance);
    }
    function buyTokens() payable{
        uint256 ethValue = msg.value;
        uint256 tokenValue = safeSub(getBalance(),ethValue);
        tokenContract.transfer(msg.sender,safeMul(tokenValue,ethValue));
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x < y) assert(false);
        return x - y;
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (y == 0) {
          assert(x == 0);
          return 0;
        } else {
          z = x * y;
          assert(z / y == x);
          return z;
        }
    }
    function calculateTokenBuySimple(uint256 eth) public view returns(uint256){
        return calculateTokenBuy(eth,this.balance);
    }
    function () payable {}
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) view public returns(uint256){

        uint256 _rt = SafeMath.mul(rt,feeMakeOrder);
        uint256 _rs = SafeMath.mul(rs,feeCancelOrder);
        uint256 numerator = SafeMath.add(_rs,SafeMath.div(SafeMath.mul(bs,_rt),SafeMath.sub(MAX_UINT256,_rs)));
        return SafeMath.div(numerator, SafeMath.add(100,feeMakeOrder));
    }
    function getTokenBalance() view public returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function calculateTokenBuy(uint256 eth, uint256 contractBalance) public view returns (uint256) {
        uint256 tokenSupply = tokenContract.balanceOf(this);
        return calculateTrade(eth, tokenSupply, contractBalance);
    }
}

