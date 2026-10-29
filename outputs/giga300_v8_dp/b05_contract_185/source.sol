pragma solidity ^0.4.11;

library SafeMath { function safeSub(uint256 a, uint256 b) internal pure returns (uint256) { if (a < b) throw; return a - b; } function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; assert(c >= a); return c; } }

contract E93TokenInterface {
    function getRate() constant returns (uint);
}

contract E93Crowdsale {
    uint public totalSupply;
    uint public maxSupply;
    bool public optionsSet;
    address public owner;
    string public name = "Ethereum93";
    string public symbol = "ETH93";
    uint8 public decimals = 18;
    uint public RATE = 1000000000000000000;
    bool public open = false;
    E93TokenInterface public e93Contract;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    modifier isOpen()
    {
        require(open);
        _;
    }
    modifier isClosed()
    {
        require(!open);
        _;
    }
    modifier validAddress(address _address)
    {
        require(_address != 0x0);
        _;
    }

    function approve(address _spender, uint256 _value)
    returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setE93ContractAddress(address newE93ContractAddress)
    onlyOwner
    public
    {
        e93Contract = E93TokenInterface(newE93ContractAddress);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success)
    {
        require(allowance[_from][msg.sender] >= _value && balanceOf[_from] >= _value && _value > 0);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);

        Transfer(_from, _to, _value);

        return true;
    }
    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function withdraw()
    {
        uint amount = safeMul(this.balance, balanceOf[msg.sender]) / maxSupply;
        totalSupply = safeSub(totalSupply, balanceOf[msg.sender]);
        balanceOf[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function safeMul(uint a, uint b) internal returns (uint)
    {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function close()
    onlyOwner
    {
        open = false;
    }
    function topup()
    {

    }
    function contractBalance() constant returns (uint)
    {
        return this.balance;
    }
    function start(uint _maxSupply, uint _rate) onlyOwner
    {
        if(optionsSet == false)
        {
            maxSupply = _maxSupply;
            RATE = _rate;
            optionsSet = true;
        }

        open = true;
    }
    function transfer(address _to, uint256 _value) returns (bool success)
    {
          if (balanceOf[msg.sender] < _value || _value <= 0) throw;
          balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
          balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);
          Transfer(msg.sender, _to, _value);
          return true;
    }
    function assert(bool assertion) internal {
      if (!assertion) {
        throw;
      }
    }
    function checkPayout() constant returns (uint payoutAmount)
    {
        return safeDiv(safeMul(this.balance, balanceOf[msg.sender]), maxSupply);
    }
    function safeDiv(uint a, uint b) internal returns (uint)
    {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function createTokens()
    payable
    isOpen()
    {
        uint tokens = safeMul(msg.value, RATE);

        if ((safeAdd(totalSupply, tokens)) > maxSupply)
        {

            tokens = safeSub(maxSupply, totalSupply);
            balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], safeSub(tokens, msg.value));
            totalSupply = maxSupply;
            msg.sender.transfer(safeDiv(safeSub(tokens, msg.value), RATE));

            owner.transfer(safeDiv(safeSub(safeMul(tokens, RATE), msg.value), RATE));
        } else
        {
            totalSupply = safeAdd(totalSupply, tokens);
            balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokens);
            owner.transfer(msg.value);
        }
    }
}

