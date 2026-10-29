pragma solidity ^0.4.18;

enum State {PreSale, ICO, Finished}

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

contract owned {
    address public owner;

    function owned() public {
        owner = msg.sender;
    }

    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        owner = newOwner;
    }
}

contract Crowdsale {
    modifier atStage(State _state) { _; }
    using SafeMath for uint256;
    State public state = State.PreSale;
    uint256 public startTime;
    uint256 public totalRaised;
    uint256 public currentBalance;
    uint256 public preSaledeadline;
    uint256 public ICOdeadline;
    uint256 public completedAt;
    Token public tokenReward;
    address public creator;
    string public campaignUrl;
    uint256 public constant version = 1;
    uint256[] public prices = [
        1000,
        1000,
        1000,
        1000
    ];
    enum State {PreSale, ICO, Finished}
    event LogContribution(address indexed contributor, uint256 weiAmount, uint256 tokenAmount);
    event LogRefund(address indexed contributor, uint256 weiAmount);
    event LogStateChange(State oldState, State newState);
    modifier atStage(State _state) {
        require(state == _state);
        _;
    }
}

contract Token is owned {
    using SafeMath for uint256;
    mapping(address => bool) icoContributors;
    mapping(address => uint256) balances;
    uint256 totalSupply_;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyIcoContributors(){
        require(icoContributors[msg.sender]);
        _;
    }

    function balanceOf(address _owner) public view returns (uint256 balance){
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool){
        require(_to != address(0));
        require(_value > 0 && _value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function mint(address _to, uint256 _amount) onlyOwner public returns(bool){
        require(_to != address(0));
        require(_amount > 0);

        balances[_to] = balances[_to].add(_amount);
        totalSupply_ = totalSupply_.add(_amount);
        Transfer(this, _to, _amount);
        return true;
    }
    function burn(address _from, uint256 _amount) onlyOwner public returns(bool){
        require(_from != address(0));
        require(_amount > 0 && _amount <= balances[_from]);

        balances[_from] = balances[_from].sub(_amount);
        totalSupply_ = totalSupply_.sub(_amount);
        Transfer(_from, this, _amount);
        return true;
    }
    function setIcoContributor(address _contributor, bool _status) onlyOwner public{
        icoContributors[_contributor] = _status;
    }
    function getTotalSupply() public view returns(uint256){
        return totalSupply_;
    }
    function checkIfFundingCompleteOrExpired() public {
        if(now > preSaledeadline && now < ICOdeadline){

            state = State.Finished;
        }else if(now > ICOdeadline && state == State.ICO){
            state = State.Finished;
            completedAt = now;
            LogStateChange(state, State.Finished);
            finish();
        }
    }
    function finish() internal {
        require(state == State.Finished);
        uint256 tokens = tokenReward.balanceOf(this);
        tokenReward.burn(this, tokens);
        creator.transfer(this.balance);
        LogRefund(creator, this.balance);
        LogTotalTokensSold(tokens);
    }
    function LogTotalTokensSold(uint256 _tokens) internal {
        LogRefund(tokenReward.owner(), _tokens);
        LogContribution(tokenReward.owner(), _tokens, _tokens);
    }
    function finished() public atStage(State.Finished) {
        uint256 tokensLeft = tokenReward.balanceOf(this);
        currentBalance = 0;
        tokenReward.mint(creator, tokensLeft);
        creator.transfer(this.balance);
        LogRefund(creator, this.balance);
        LogStateChange(state, State.Finished);
    }
    function () external payable {
        revert();
    }
}


// dropped 1 malformed fragment(s) from the model output
