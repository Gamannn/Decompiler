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

contract ETHSPIN {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "ETHERSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    address public ethFundDeposit;
    address public SPINFundDeposit;
    bool public isFinalized = false;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public constant tokenRate = 1000000000000000000;
    uint256 public constant SPINFund = 10000000000000000000000000;
    string public constant version = '1';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }

    function makeTokens() payable external{
    require(!isFinalized);

          require(block.number >= fundingStartBlock);
          require(block.number <= fundingEndBlock);
          require(msg.value != 0);

          uint256 tokensToIssue = msg.value.mul(tokenRate).div(1 ether);

          uint256 newTotalSupply = totalSupply.add(tokensToIssue);

    require(newTotalSupply < tokenCreationCap);

    totalSupply = newTotalSupply;

    balances[msg.sender] += tokensToIssue;

    Transfer(msg.sender, address(0), tokensToIssue);
      }
    function approve(address _spender, uint256 _amount) returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _amount
    ) onlyPayloadSize(3) returns (bool success) {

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
    require(isFinalized == false);
          require(msg.sender == ethFundDeposit);

    if ((block.number <= fundingEndBlock) && (totalSupply != tokenCreationCap)) { revert(); }

    isFinalized = true;

    ethFundDeposit.transfer(this.balance);
      }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _amount) onlyPayloadSize(2) returns (bool success) {

        if (balances[msg.sender] >= _amount && _amount > 0) {
            balances[msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(msg.sender, _to, _amount);
            return true;
        } else { return false; }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}
