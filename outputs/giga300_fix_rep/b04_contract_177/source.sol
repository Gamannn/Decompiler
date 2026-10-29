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

contract IPSToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "IPSToken";
    string public constant symbol = "ILPS";
    uint256 public constant decimals = 0;
    address public ethFundDeposit;
    address public tokenFundDeposit = 0x0;
    bool public isFinalized = false;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public crowdsaleSupply;
    uint256 public tokenExchangeRate = 1000;
    uint256 public tokenCrowdsaleCap;
    uint256 public checkContractBalance;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function () payable public {
        require(!isFinalized);

        require(block.number >= fundingStartBlock);
        require(block.number < fundingEndBlock);

        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenExchangeRate);
        crowdsaleSupply = crowdsaleSupply.add(tokens);
        require(tokenCrowdsaleCap >= crowdsaleSupply);

        balances[msg.sender] = balances[msg.sender].add(tokens);
        balances[ethFundDeposit] = balances[ethFundDeposit].sub(tokens);

        Transfer(msg.sender, ethFundDeposit, tokens);
    }
    function finalize(uint256 amount) public {
        require(!isFinalized);

        isFinalized = true;

        require(amount < this.balance);

        ethFundDeposit.transfer(amount);
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        if (_amount > balances[_from] || _amount > allowed[_from][msg.sender] || _amount <= 0) {
            return false;
        } else {
            balances[_to] += _amount;
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            Transfer(_from, _to, _amount);
            return true;
        }
    }
    function version() external view returns (string) {
        return name;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (_value > 0 && _value <= balances[msg.sender]) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function updateParams(
        uint256 _crowdsaleSupply,
        uint256 _tokenExchangeRate,
        uint256 _fundingStartBlock,
        uint256 _fundingEndBlock
    ) external {
        require(block.number < fundingStartBlock);
        require(isFinalized == false);

        crowdsaleSupply = _crowdsaleSupply;
        tokenExchangeRate = _tokenExchangeRate;
        fundingStartBlock = _fundingStartBlock;
        fundingEndBlock = _fundingEndBlock;
    }
    function createTokens() payable external {
        require(!isFinalized);

        require(block.number >= fundingStartBlock);
        require(block.number < fundingEndBlock);

        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenExchangeRate);
        crowdsaleSupply = crowdsaleSupply.add(tokens);
        require(tokenCrowdsaleCap >= crowdsaleSupply);

        balances[msg.sender] = balances[msg.sender].add(tokens);
        balances[ethFundDeposit] = balances[ethFundDeposit].sub(tokens);

        Transfer(msg.sender, ethFundDeposit, tokens);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

