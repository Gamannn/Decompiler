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

contract Crowdsale {
    using SafeMath for uint256;
    State public state = State.PreSale;
    uint256 public startTime;
    uint256 public totalRaised;
    uint256 public currentBalance;
    uint256 public preSaledeadline;
    uint256 public ICOdeadline;
    uint256 public completedAt;
    ERC20 public tokenReward;
    address public creator;
    string public campaignUrl;
    uint256[4] public prices = [
        0.000000000000000000,
        0.000000000000000000,
        0.000000000000000000,
        0.000000000000000000
    ];
    enum State {PreSale, ICO, Finished}
    event LogContribution(address indexed addr, uint256 amount, uint256 tokens);
    event LogStateChange(State oldState, State newState);
    modifier atStage(State stage) {
        require(state == stage);
        _;
    }
    modifier afterDeadline() {
        require(now > ICOdeadline || now > preSaledeadline);
        _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    mapping(address => bool) allowedIssuers;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 totalSupply_;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyAllowedIssuers() {
        require(allowedIssuers[msg.sender]);
        _;
    }

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function issueTokens(address _to, uint256 _amount) external onlyOwner returns(bool){
        balances[_to] = balances[_to].add(_amount);
        totalSupply_ = totalSupply_.add(_amount);
        return true;
    }
    function destroyTokens(address _who, uint256 _value) external onlyOwner returns(bool){
        balances[_who] = balances[_who].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        return true;
    }
    function version() public constant returns (uint256) {
        return 1;
    }
    function checkIfFundingCompleteOrExpired() public {
        if (now > preSaledeadline && now < ICOdeadline) {
            state = State.Finished;
        } else if (now > ICOdeadline) {
            finish();
        }
    }
    function finish() internal {
        state = State.Finished;
        completedAt = now;
        emit LogStateChange(state, State.Finished);

        uint256 remanent = currentBalance;
        currentBalance = 0;
        tokenReward.issueTokens(address(tokenReward), remanent);
        creator.transfer(address(this).balance);
        emit LogTransferToCreator(address(tokenReward), remanent);
        emit LogTransferToCrowdsale(address(this).balance);
    }
    function emitLogTransferToCreator(address _addr, uint256 _tokens) internal {
        emit LogTransferToCreator(_addr, _tokens);
    }
    function emitLogTransferToCrowdsale(uint256 _amount) internal {
        emit LogTransferToCrowdsale(_amount);
    }
    function finished() public atStage(State.Finished) {
        uint256 tokens = tokenReward.balanceOf(this);

        tokenReward.transfer(creator, tokens);

        creator.transfer(this.balance);

        LogTransfer(tokenReward, tokens);
        LogFinished(tokens);
    }
    function LogTransfer(ERC20 token, uint256 amount) internal{
        Transfer(token, this, amount);
    }
    function LogFinished(uint256 tokens) internal{
        LogStateChange(state, state);
    }
    function () payable public {
        revert();
    }
    function contribute() public payable atStage(State.Finished) {
        uint256 tokens = totalRaised.add(msg.value.mul(prices[0]));
        require(tokens <= tokenReward.totalSupply());
        tokenReward.issueTokens(msg.sender, tokens);
        LogContribution(msg.sender, msg.value, tokens);
        LogStateChange(state, state);
    }
}

