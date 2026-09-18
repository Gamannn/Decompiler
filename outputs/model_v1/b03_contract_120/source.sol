pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Presale {
    using SafeMath for uint256;
    enum State { Presale, Crowdsale }
    State public currentState;
    uint256 public totalSupply;
    address public escrow;
    TokenManager public tokenManager;
    CrowdsaleManager public crowdsaleManager;
    uint256 constant public TOKEN_SUPPLY_LIMIT = 10**18 * 10000000;
    uint256 constant public PRICE = 10**18 * 1000;
    uint256 constant public decimals = 18;
    string constant public name = "GigaHorse";
    string constant public symbol = "GH";
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Burn(address indexed burner, uint256 value);
    event Withdrawal(address indexed beneficiary, uint256 amount);
    event PresaleStarted();
    event CrowdsaleStarted();
    modifier onlyCrowdsaleManager {
        require(msg.sender == crowdsaleManager.getCrowdsaleManager());
        _;
    }
    modifier onlyTokenManager {
        require(msg.sender == tokenManager.getTokenManager());
        _;
    }
    modifier onlyEscrow {
        require(msg.sender == escrow);
        _;
    }
    modifier onlyPresale {
        require(currentState == State.Presale);
        _;
    }
    modifier onlyCrowdsale {
        require(currentState == State.Crowdsale);
        _;
    }
    modifier onlyValidAddress(address _addr) {
        require(_addr != address(0));
        _;
    }

    function getCurrentState() public view returns(State) {
        return currentState;
    }
    function setCrowdsaleManager(address _newCrowdsaleManager) external onlyTokenManager onlyCrowdsale {
        crowdsaleManager = CrowdsaleManager(_newCrowdsaleManager);
    }
    function getCrowdsaleManager() external view returns (address) {
        return crowdsaleManager.getCrowdsaleManager();
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return tokenManager.balanceOf(_owner);
    }
    function withdrawEther() external onlyCrowdsaleManager {
        if (this.balance > 0) {
            escrow.transfer(this.balance);
        }
    }
    function setTokenManager(address _tokenManager) external onlyTokenManager {
        tokenManager = TokenManager(_tokenManager);
    }
    function getPrice() public view returns (uint256) {
        return PRICE;
    }
    function setPresaleState(State newState) external onlyCrowdsaleManager {
        require(newState > State.Presale && newState <= State.Crowdsale);
        require(crowdsaleManager.getCurrentState() == State.Presale || crowdsaleManager.getCurrentState() == State.Crowdsale);
        require(totalSupply == 0);

        if (currentState == State.Presale) {
            require(newState == State.Crowdsale);
        } else if (currentState == State.Crowdsale) {
            require(newState == State.Presale);
        }

        currentState = newState;

        if (newState == State.Presale) {
            PresaleStarted();
        } else if (newState == State.Crowdsale) {
            CrowdsaleStarted();
        }
    }
    function getTokenManager() public view returns (TokenManager) {
        return tokenManager;
    }
    function burnTokens(address _burner) external onlyTokenManager onlyPresale {
        require(balanceOf(_burner) > 0);

        balances[_burner] = 0;
        totalSupply = totalSupply.sub(burnedTokens);
        burnedTokens = burnedTokens.add(burnedTokens);
        Burn(_burner, burnedTokens);
        if(totalSupply == 0){
            currentState = State.Presale;
            PresaleStarted();
        }
    }
    function getTotalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function buyTokens(address _beneficiary) payable public onlyPresale onlyValidAddress(_beneficiary) {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(PRICE).div(10**decimals);
        require(totalSupply.add(tokens) <= TOKEN_SUPPLY_LIMIT);

        balances[_beneficiary] = balances[_beneficiary].add(tokens);
        totalSupply = totalSupply.add(tokens);
        Transfer(this, _beneficiary, tokens);
    }
}
