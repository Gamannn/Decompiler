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

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    event Approval(address indexed owner, address indexed spender, uint256 value);
    enum State { PRESALE, ICO, CLOSED }
    event TokenPurchase(
        address indexed purchaser,
        uint256 amount
    );

    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    function name() public pure returns (string _name) {
        return "SquarEx Private Round SQEX Token";
    }
    function currentState() public view returns(State) {
        return currentState;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function tokenManager() public view returns (address _tokenManager) {
        return tokenManager;
    }
    function decimals() public view returns (uint8) {
        return 18;
    }
    function crowdsaleManager() external view returns (address) {
        return crowdsaleManager;
    }
    function getCurrentState() public view returns(State) {
        return currentState;
    }
    function setCrowdsaleManager(address _crowdsaleManager) public {
        require(msg.sender == crowdsaleManager);

        require(currentState != State.FINISHED);

        crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() public view returns (address) {
        return crowdsaleManager;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function withdrawEther() external {
        require(msg.sender == crowdsaleManager);

        if (this.balance > 0) {
            escrow.transfer(this.balance);
        }
    }
    function setTokenManager(address _tokenManager) public {
        require(msg.sender == crowdsaleManager);

        tokenManager = _tokenManager;
    }
    function PRICE() public pure returns (uint256 price) {
        return 670;
    }
    function symbol() public pure returns (string _symbol) {
        return "SQEX";
    }
    function getPrice() public view returns (uint256 price) {
        return 1700;
    }
    function setPresaleState(State _currentState) external {
        require(msg.sender == crowdsaleManager);

        bool validTransition =
            (
                (currentState == State.PRESALE && _currentState == State.PREICO) ||
                (currentState == State.PREICO && _currentState == State.ICO) ||
                (currentState == State.ICO && _currentState == State.FINISHED)
            );

        if (!validTransition) {
            revert();
        }

        currentState = _currentState;
        emit PresaleStateChanged(_currentState);
    }
    function getTokenManager() public view returns (address) {
        return tokenManager;
    }
    function burnTokens(address _owner) external {
        require(msg.sender == crowdsaleManager);

        require(currentState > State.PRESALE);

        uint256 tokensToBurn = balanceOf[_owner];

        require(tokensToBurn != 0);

        balanceOf[_owner] = 0;

        totalSupply -= tokensToBurn;

        Burn(_owner, tokensToBurn);

        if(totalSupply == 0){
            currentState = State.FINISHED;
            Finished();
        }
    }
    function getTotalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function escrow() external view returns (address) {
        return escrow;
    }
    function buyTokens(address _owner) payable public {
        require(currentState == State.PRESALE);

        require(msg.value != 0);

        uint256 tokens = msg.value.mul(1000).mul(1 ether);

        require(totalSupply.add(tokens) <= TOKEN_SUPPLY_LIMIT);

        balanceOf[_owner] += tokens;
        totalSupply += tokens;

        emit TokenPurchase(_owner, tokens);
    }
}


// dropped 1 malformed fragment(s) from the model output
