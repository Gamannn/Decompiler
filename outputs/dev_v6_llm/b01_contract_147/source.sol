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
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "ETHSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    address public ethFundDeposit;
    address public SPINFundDeposit;
    bool public isFinalized = false;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    uint256 public constant tokenRate = 1000000000000000000;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Finalized();
    modifier canTransfer(address _sender, uint256 _value) {
        require(_value <= balances[_sender]);
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier atLeast(uint amount) {
        require(msg.value >= amount);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == ethFundDeposit || msg.sender == SPINFundDeposit);
        _;
    }
    modifier onlyBeforeFundingEnds() {
        require(block.number < fundingEndBlock);
        _;
    }
    modifier onlyAfterFundingStarts() {
        require(block.number > fundingStartBlock);
        _;
    }

    function makeTokens()
    public
    payable
    onlyBeforeFundingEnds
    onlyAfterFundingStarts
    atLeast(1 finney)
    {
        uint256 tokensToIssue = calculateTokenAmount(msg.value);

        require(tokenCreationCap > totalSupply.add(tokensToIssue));

        totalSupply = totalSupply.add(tokensToIssue);
        balances[msg.sender] += tokensToIssue;
        Transfer(this, msg.sender, tokensToIssue);
    }
    function calculateTokenAmount(uint256 _weiAmount)
    internal
    view
    returns (uint256)
    {

        if (block.number >= fundingStartBlock && block.number < fundingStartBlock + 150) {
            return 1275;
        } else if (block.number >= fundingStartBlock + 150 && block.number < fundingStartBlock + 600) {
            return 999;
        } else if (block.number >= fundingStartBlock + 600 && block.number < fundingStartBlock + 2400) {
            return 684;
        } else if (block.number >= fundingStartBlock + 2400 && block.number < fundingStartBlock + 9600) {
            return 400;
        } else {
            return 500;
        }
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public canTransfer(_from, _value) returns (bool success) {
        if (_value > 0 && _from != address(0) && _to != address(0) && _from != _to) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        }
        return true;
    }
    function finalize() external {
        require(!isFinalized);
        require(msg.sender == ethFundDeposit);
        require(block.number > fundingEndBlock || totalSupply != tokenCreationCap);

        isFinalized = true;
        ethFundDeposit.transfer(this.balance);
    }
    function SPINFund() external constant returns (uint256) {
        return 1000000000000000000000000000;
    }
    function version() external view returns (string) { return name; }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public canTransfer(msg.sender, _value) returns (bool success) {
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

