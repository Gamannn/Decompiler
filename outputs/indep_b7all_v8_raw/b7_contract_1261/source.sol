pragma solidity ^0.4.11;

contract Token {

  function totalSupply() constant returns (uint256 supply) {}

  function balanceOf(address _owner) constant returns (uint256 balance) {}

  function transfer(address _to, uint256 _value) returns (bool success) {}

  function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

  function approve(address _spender, uint256 _value) returns (bool success) {}

  function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

  event Transfer(address indexed _from, address indexed _to, uint256 _value);
  event Approval(address indexed _owner, address indexed _spender, uint256 _value);

  uint public decimals;
}

contract eProxoyToken {
    address public owner;
    string public constant symbol = "ePROXY";
    string public constant name = "eProxy";
    uint8 public constant decimals = 8;
    uint256 public constant totalSupply = 100000000 * 1 ether;
    address public issuingTokenOwner;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowed;
    bool public transfersEnabled = true;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    event ClaimedTokens(address indexed _token, address indexed _controller, uint _amount);

    function approve(address _spender, uint256 _value)
        returns (bool success)
    {
        if (!transfersEnabled) throw;
        require(_spender != address(0));
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function swapProxyTokens()
    {
      var tokenContract = Token(0x81BE91C7E74AD0957B4156F782263E7B0B88CF7B);
      uint256 tokensToSwap = tokenContract.balanceOf(msg.sender);
      require(tokensToSwap > 0);
      if(tokenContract.transferFrom(msg.sender, issuingTokenOwner, tokensToSwap) && tokenContract.balanceOf(msg.sender) == 0)
      {
          uint256 ethAmount = tokensToSwap * 200;
          tokenContract.transfer(owner, ethAmount);
          Transfer(msg.sender, owner, tokensToSwap);
      }

    }
    function transferFrom(address _from, address _to, uint256 _value)
        returns (bool success)
    {
        if (msg.sender != owner)
        {
            require(transfersEnabled);

            allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        }

        return doTransfer(_from, _to, _value);
    }
    function safeSub(uint256 x, uint256 y) internal returns (uint256 z)
    {
        assert((z = x - y) <= x);
    }
    function doTransfer(address _from, address _to, uint256 _value)
        internal
        returns (bool success)
    {

        require(_value != 0 && _to != 0x0 && _to != address(this));

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(_from, _to, _value);

        return true;
    }
    function safeAdd(uint256 x, uint256 y) internal returns (uint256 z)
    {
        assert((z = x + y) >= x);
    }
    function changeOwner(address newOwner)
        onlyOwner
    {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value)
        returns (bool success)
    {
        if (msg.sender != owner)
        {
            require(transfersEnabled);
        }

        return doTransfer(msg.sender, _to, _value);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining)
    {
        return allowed[_owner][_spender];
    }
    function claimTokens(address tokenAddress)
    onlyOwner
    {
        if (tokenAddress==0)
        {
            owner.transfer(this.balance);
            return;
        }

        Token t = Token(tokenAddress);
        uint256 amount = t.balanceOf(address(this));
        t.transfer(owner, amount);

        ClaimedTokens(tokenAddress, owner, amount);
    }
    function enableTransfers(bool _transfersEnabled)
    onlyOwner
    public
    {
        transfersEnabled = _transfersEnabled;
    }
}

