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

contract SPIN {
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
    uint256 public constant tokenRate = 1000000000000000000;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    uint256 public constant SPINFund = 100000000000000000000;
    string public constant version = '1';
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Finalized();
    modifier onlyOwner() {
      require(msg.sender == ethFundDeposit || msg.sender == SPINFundDeposit);
      _;
    }

    function makeTokens() payable external {
      require(isFinalized == false);
      require(block.number >= fundingStartBlock);
      require(block.number <= fundingEndBlock);
      require(msg.value != 0);

      uint256 tokens = msg.value.mul(tokenRate).div(calcTokenPrice());
      tokens = tokens.add(SPINFund);
      require(tokens < tokenCreationCap.sub(totalSupply));
      totalSupply = totalSupply.add(tokens);
      balances[msg.sender] += tokens;
      Transfer(0, msg.sender, tokens);
    }
    function calcTokenPrice() internal view returns (uint256) {
      uint256 stage = 0;
      if (block.number >= fundingStartBlock && block.number < fundingStartBlock+150) {
        stage = 1300;
      } else if (block.number >= fundingStartBlock+150 && block.number < fundingStartBlock+300) {
        stage = 1000;
      } else if (block.number >= fundingStartBlock+300 && block.number < fundingStartBlock+450) {
        stage = 800;
      } else if (block.number >= fundingStartBlock+450 && block.number < fundingStartBlock+600) {
        stage = 600;
      } else {
        stage = 300;
      }
      return stage;
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount)public returns (bool success) {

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
      require(block.number > fundingEndBlock || totalSupply != tokenCreationCap);

      isFinalized = true;
      SPINFundDeposit.transfer(this.balance);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _amount)public returns (bool success) {

        if (balances[msg.sender] >= _amount && _amount > 0) {
            balances[msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(msg.sender, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}
