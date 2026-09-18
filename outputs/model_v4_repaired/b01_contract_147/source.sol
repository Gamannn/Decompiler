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
    uint public constant decimals = 18;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    uint256 public constant tokenRate = 1000000000000000000;
    address public ethFundDeposit;
    address public SPINFundDeposit;
    bool public isFinalized = false;
    uint public fundingStartBlock;
    uint public fundingEndBlock;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    modifier validDestination(address addr){
      require(addr != address(0x0));
      require(addr != address(this));
      _;
    }

    function makeTokens() payable external{
      require(!isFinalized);
      require(block.number >= fundingStartBlock && block.number <= fundingEndBlock);
      require(msg.value > 0);

      uint256 tokens = msg.value.mul(tokenRate).div(1 ether);
      uint256 checkedSupply = totalSupply.add(tokens);

      require(tokenCreationCap > checkedSupply);

      totalSupply = checkedSupply;
      balances[msg.sender] += tokens;
      Transfer(msg.sender, this, tokens);
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
      allowed[msg.sender][_spender] = _amount;
      Approval(msg.sender, _spender, _amount);
      return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

      if (balances[_from] >= _amount
          && allowed[_from][msg.sender] >= _amount
          && _amount > 0) {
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
      require(block.number > fundingEndBlock && totalSupply != tokenCreationCap);

      isFinalized = true;
      ethFundDeposit.transfer(this.balance);
    }
    function SPINFund() public constant returns (uint256) {
      return 1000000000000000000;
    }
    function version() external view returns(string) {
      return "1.0";
    }
    function balanceOf(address _owner) constant public returns (uint256 balance) {
      return balances[_owner];
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
      if (_amount > 0 && balances[msg.sender] >= _amount) {
        balances[msg.sender] -= _amount;
        balances[_to] += _amount;
        Transfer(msg.sender, _to, _amount);
        return true;
      } else {
        return false;
      }
    }
    function allowance(address _owner, address _spender) view public returns (uint remaining) {
      return allowed[_owner][_spender];
    }
}
