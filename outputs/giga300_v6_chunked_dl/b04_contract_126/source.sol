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

contract MinersCoinToken {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    string public name = "Miner's Coin";
    uint8 public decimals = 18;
    string public symbol = "MNC";
    uint256 public totalSupply = 100000000000000000000000000;
    uint256 public tokenDecimal = 1000000000000000000;
    uint256 public bountyProgam = 10000000000000000000000000;
    uint256 public foundersTeam = 10000000000000000000000000;
    uint256 public ResearchAndDevelopment = 10000000000000000000000000;
    uint256 public MinerEdgeCommunity = 10000000000000000000000000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
    require(owner != msg.sender);

      require(_value < balances[_from]);
      balances[_to] += _value;
      balances[_from] -= _value;
      allowed[_from][msg.sender] -= _value;
      emit Transfer(_from, _to, _value);
      return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable public{
        balances[msg.sender] += msg.value;
    }
}

