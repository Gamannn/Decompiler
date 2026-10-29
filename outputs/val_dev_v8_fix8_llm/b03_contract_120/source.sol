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

contract Presale {
    using SafeMath for uint256;
    State public currentState = State.Presale;
    uint256 public totalSupply = 0;
    address public escrow;
    address public tokenManager;
    address public crowdsaleManager;
    mapping(address => uint256) public balanceOf;
    uint256 public constant TOKEN_SUPPLY_LIMIT = 1000000000 * 1 ether;
    uint256 public constant PRICE = 1700;
    uint256 public constant decimals = 18;
    enum State { Presale, Crowdsale, Ended }
    event Transfer(address indexed from, address indexed to, uint value);
    modifier isCrowdsaleManager() {
        require(msg.sender == crowdsaleManager);
        _;
    }
    modifier isNotEnded() {
        require(currentState != State.Ended);
        _;
    }
    modifier isEnded() {
        require(currentState == State.Ended);
        _;
    }
    modifier isEscrow() {
        require(msg.sender == escrow);
        _;
    }
    modifier isTokenManager() {
        require(msg.sender == tokenManager);
        _;
    }

    function name() constant returns (string) {
        return "SquarEx Private Round SQEX Token";
    }
    function getCurrentState() constant returns (State) {
        return currentState;
    }
    function setCrowdsaleManager(address newCrowdsaleManager) isTokenManager isNotEnded external {
        crowdsaleManager = newCrowdsaleManager;
    }
    function getCrowdsaleManager() constant returns (address) {
        return crowdsaleManager;
    }
    function withdrawEther() isTokenManager {
        if(this.balance > 0) {
            escrow.transfer(this.balance);
        }
    }
    function setTokenManager(address newTokenManager) external isTokenManager {
        tokenManager = newTokenManager;
    }
    function symbol() constant returns (string result) {
        return "SQEX";
    }
    function getPrice() constant returns (uint256 price) {
        return PRICE;
    }
    function setPresaleState(State newState) external isTokenManager {
        require(
            ((currentState == State.Presale || currentState == State.Crowdsale) && (newState == State.Presale)) ||
            ((currentState == State.Presale || currentState == State.Crowdsale) && (newState == State.Crowdsale)) ||
            ((currentState == State.Crowdsale) && (newState == State.Ended))
        );
        if((currentState == State.Crowdsale) && (newState == State.Ended) && (totalSupply == 0)) {
            throw;
        }
        currentState = newState;
        StateChanged(newState);
    }
    function getTokenManager() external constant returns (address) {
        return tokenManager;
    }
    function burnTokens(address _from) external isCrowdsaleManager isEnded {
        var tokensToBurn = balanceOf[_from];
        require(tokensToBurn != 0);

        balanceOf[_from] = 0;
        totalSupply -= tokensToBurn;
        Transfer(_from, 0, tokensToBurn);

        if(totalSupply == 0) {
            currentState = State.Ended;
            End();
        }
    }
    function getTotalSupply() external constant returns (uint256) {
        return totalSupply;
    }
    function buyTokens(address beneficiary) external payable isPresale isNotEnded {
        require(msg.value != 0);
        uint256 amount = msg.value.mul(PRICE).mul(decimals);
        require(totalSupply.add(amount) <= TOKEN_SUPPLY_LIMIT);
        balanceOf[beneficiary] += amount;
        totalSupply += amount;
        Transfer(0, beneficiary, amount);
    }
}

