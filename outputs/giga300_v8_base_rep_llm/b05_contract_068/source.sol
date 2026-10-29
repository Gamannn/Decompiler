pragma solidity ^0.4.18;

contract owned {
    address public owner;
    function owned() {
        owner = msg.sender;
    }
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _
    }
}

contract safeMath {
    function safeAdd(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function assert(bool assertion) internal {
        if (!assertion) {
            throw;
        }
    }
}

contract TokenExchange {
    uint256 public getBalance;
    uint256 sellPrice;
    StandardToken token;
    address owner;
    function TokenExchange(address tokenAddr, uint256 sellPrice_) {
      tokenAddr;sellPrice_;
      token = StandardToken(tokenAddr);
      sellPrice = sellPrice_;
      owner = msg.sender;
    }
    function calculateTokenSell(uint256 amount) constant returns (uint256) { amount; }
    function calculateTokenBuy(uint256 eth, uint256 contractBal) constant returns (uint256) { eth;contractBal; }
    function calculateTokenBuySimple(uint256 eth) constant returns (uint256) { eth; }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) constant returns (uint256) { rt;rs;bs; }
    function buyTokens() payable {
    }
}

contract StandardToken is owned, safeMath {
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public totalSupply;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function balanceOf(address _owner) constant returns (uint256 balance) { _owner;balance; }
    function transfer(address _to, uint256 _value) returns (bool success) { _to;_value;success; }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) { _from;_to;_value;success; }
    function approve(address _spender, uint256 _value) returns (bool success) { _spender;_value;success; }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) { _owner;_spender;remaining; }
    function receiveApproval(address from, uint256 tokens, address token, bytes data) {

        if(!token.call(bytes4(bytes32(sha3("transfer"))), this, tokens)) throw;
        if(!this.call(bytes4(bytes32(sha3("transfer")), from, tokens))) throw;
        if(!from.send(getTokenValue(tokens))) throw;
        Transfer(from, tokens);
    }
    function getTokenValue(uint256 numTokens) constant private returns (uint256) {
        var contractBalance = token.balanceOf(this);
        var ethBalance = this.balance;
        return calculateTrade(numTokens, contractBalance, ethBalance);
    }
    function calculateTokenSell(uint256 amount) constant returns (uint256) {
        var contractBalance = token.balanceOf(this);
        return calculateTrade(amount, this.balance, contractBalance);
    }
    function buyTokens() payable {

      if (token.balanceOf(this) == 0) throw;

      uint256 tokensToSend = calculateTokenBuy(msg.value, this.balance - msg.value);

      token.transfer(msg.sender, tokensToSend);

      Transfer(msg.sender, tokensToSend, msg.value);
    }
    function calculateTokenBuySimple(uint256 eth) constant returns (uint256) {
        return calculateTokenBuy(eth, this.balance);
    }
    function () {

    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) constant returns (uint256) {
        return safeDiv(safeAdd((safeMul(rs,bs)),safeMul(rt,getBalance)),safeAdd(rt,safeAdd(rs,bs)));
    }
    function getTokenBalance() constant returns (uint256) {
      return token.balanceOf(this);
    }
    function calculateTokenBuy(uint256 eth, uint256 contractBal) constant returns (uint256) {
      var balance = getTokenBalance();
      return safeDiv(safeAdd(safeMul(eth, balance), safeMul(sellPrice, contractBal)), safeAdd(balance, eth));
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function safeMul(uint a, uint b) internal returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
}

