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

contract ETHSPIN {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    string public constant name = "ETHSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    address public ethFundDeposit = 0x1A784379D99DB42000000;
    address public SPINFundDeposit = 0x1A784379D99DB42000000;
    bool public isFinalized = false;
    uint256 public constant tokenRate = 100000000000000000;
    uint256 public fundingStartBlock = 14000000;
    uint256 public fundingEndBlock = 14000000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function makeTokens() payable external {
        require(!isFinalized);

        require(block.number >= fundingStartBlock && block.number <= fundingEndBlock);

        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenRate).div(1 ether);

        uint256 newTotalSupply = totalSupply.add(tokens);

        require(newTotalSupply < tokenCreationCap);

        totalSupply = newTotalSupply;

        balances[msg.sender] += tokens;

        Transfer(this, msg.sender, tokens);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        if (balances[_from] >= _amount && allowed[_from][msg.sender] >= _amount && _amount > 0) {
            balances[_to] += _amount;
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            emit Transfer(_from, _to, _amount);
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
    function SPINFund() public view returns (address) {
        return SPINFundDeposit;
    }
    function version() public view returns(string) {
        return name;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}
