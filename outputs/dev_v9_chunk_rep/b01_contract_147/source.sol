pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ETHERSPIN {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "ETHERSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    address public ethFundDeposit;
    address public SPINFundDeposit;
    bool public isFinalized = false;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    uint256 public constant SPINFund = 100000000000000000000000000;
    uint256 public constant tokenRate = 1000000000000000000000000000;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    string public version = 'v1';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Finalized();
    modifier canTransfer(address _sender) {
        require(!isFinalized);
        _;
    }
    modifier onlyPayloadSize(uint size) {
       if(msg.data.length < size + 4) {
         throw;
       }
       _;
    }
    modifier onlyAfterFundingEnded() {
        require(block.number > fundingEndBlock);
        _;
    }

    function makeTokens()
        payable
        canTransfer(msg.sender)
        onlyAfterFundingEnded
    {
        require(msg.value != 0);

        uint256 tokensToIssue = msg.value.mul(tokenRate);
        uint256 newTotalSupply = totalSupply.add(tokensToIssue);

        require(tokenCreationCap >= newTotalSupply);

        totalSupply = newTotalSupply;
        balances[msg.sender] += tokensToIssue;
        Transfer(msg.sender, this, tokensToIssue);
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) canTransfer(_from) returns (bool success) {

        if (balances[_from] >= _amount && allowed[_from][msg.sender] >= _amount && _amount > 0) {
            balances[_to] += _amount;
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            Transfer(_from, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function finalize() external {
        require(!isFinalized);
        require(msg.sender == ethFundDeposit);

        require((block.number > fundingEndBlock) || (totalSupply == tokenCreationCap));

        isFinalized = true;

        if (!ethFundDeposit.send(this.balance)) {
          throw;
        }
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) canTransfer(msg.sender) returns (bool success) {

        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}

