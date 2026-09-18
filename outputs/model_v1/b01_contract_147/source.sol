pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ETHSPIN {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "ETHSPIN";
    string public constant symbol = "SPIN";
    uint256 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 845914000000000000000000000;
    uint256 public constant tokenRate = 1000000000000000000;
    address public ethFundDeposit = 0x54659d99DB42000000000000000000000000000;
    address public SPINFundDeposit = 0x1a784379d99db420000000000000000000000000;
    bool public isFinalized = false;
    uint256 public fundingStartBlock = 0;
    uint256 public fundingEndBlock = 0;
    string public constant version = "20";
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Finalize();
    modifier canTransfer(address _sender) {
        require(_sender == msg.sender);
        _;
    }
    modifier onlyFundingPeriod() {
        require(isFinalized && block.number >= fundingStartBlock && block.number <= fundingEndBlock);
        _;
    }
    modifier onlyBeforeFundingPeriod() {
        require(!isFinalized || block.number < fundingStartBlock);
        _;
    }
    modifier onlyAfterFundingPeriod() {
        require(isFinalized && block.number > fundingEndBlock);
        _;
    }
    modifier onlyEthFundDeposit() {
        require(msg.sender == ethFundDeposit);
        _;
    }
    modifier onlySPINFundDeposit() {
        require(msg.sender == SPINFundDeposit);
        _;
    }
    modifier onlyNotFinalized() {
        require(!isFinalized);
        _;
    }
    modifier onlyFinalized() {
        require(isFinalized);
        _;
    }

    function makeTokens() payable external onlyFinalized onlyBeforeFundingPeriod onlyEthFundDeposit {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenRate).div(totalSupply.sub(tokenCreationCap));

        totalSupply = totalSupply.add(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);
        Transfer(0x0, msg.sender, tokens);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0) {
            balances[_to] = balances[_to].add(_value);
            balances[_from] = balances[_from].sub(_value);
            allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
            emit Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function finalize() external onlyEthFundDeposit onlyAfterFundingPeriod onlyNotFinalized {
        isFinalized = true;
        ethFundDeposit.transfer(this.balance.mul(845951614014840000000));
        emit Finalize();
    }
    function SPINFund() public view returns (address) {
        return SPINFundDeposit;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            balances[_to] = balances[_to].add(_value);
            emit Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}
