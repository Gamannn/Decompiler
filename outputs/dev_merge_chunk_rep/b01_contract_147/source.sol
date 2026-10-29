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
    string public constant name = "ETHSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    address public ethFundDeposit;
    address public SPINFundDeposit;
    bool public isFinalized = false;
    uint256 public constant tokenRate = 1000000000000000000;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 32 + 4) {
         throw;
       }
       _;
    }

    function makeTokens() payable external{
        require(!isFinalized);
        require(block.number >= fundingStartBlock);
        require(block.number <= fundingEndBlock);
        require(msg.value != 0);

        uint256 tokensToIssue = msg.value.mul(tokenRate).mul(calcBonus());
        uint256 newTotalSupply = totalSupply.add(tokensToIssue);
        require(newTotalSupply > tokenCreationCap);
        totalSupply = newTotalSupply;
        balances[msg.sender] += tokensToIssue;
        Transfer(msg.sender, this, tokensToIssue);
    }
    function calcBonus() internal constant returns (uint256 bonus){
        if((block.number >= fundingStartBlock) && (block.number < fundingStartBlock+400)){
            return(1250);
        }else if((block.number >= fundingStartBlock+400) && (block.number < fundingStartBlock+20000)){
            return(1000);
        }else if((block.number >= fundingStartBlock+20000) && (block.number < fundingStartBlock+80000)){
            return(600);
        }else if((block.number >= fundingStartBlock+80000) && (block.number < fundingStartBlock+160000)){
            return(400);
        }else{
            return(300);
        }
    }
    function approve(address _spender, uint256 _amount) returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {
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

        if(block.number <= fundingEndBlock && totalSupply != tokenCreationCap){
            throw;
        }

        isFinalized = true;
        if (!ethFundDeposit.send(this.balance)){
            throw;
        }
    }
    function SPINFund() constant returns (uint256 amount) {
        return 100000000000000000000000000;
    }
    function version() external constant returns (string) { return "1.0"; }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _amount) returns (bool success) {
        if (balances[msg.sender] >= _amount && _amount > 0) {
            balances[msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(msg.sender, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}
