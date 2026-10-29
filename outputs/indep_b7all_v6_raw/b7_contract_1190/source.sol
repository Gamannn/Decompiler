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
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Crowdsale {
    using SafeMath for uint256;
    uint256 constant public DECIMALS = 1 ether;
    uint256 constant public MAX_SALE_SUPPLY = 1000000000 * DECIMALS;
    address public owner;
    State public currentState = State.Presale;
    ERC20 public token;
    uint256 public totalSaleSupply;
    uint256 public totalFunds;
    uint256 public tokenPrice;
    uint256 public bonus;
    uint256 public currentPrice;
    address public beneficiary;
    mapping(address => uint256) balances;
    address public foundersWallet;
    uint256 public foundersAmount;
    uint256 public maxPreICOSupply;
    uint256 public maxICOFirstSupply;
    uint256 public maxICOSecondSupply;
    uint256 public maxICOThirdSupply;
    uint256 public currentRoundSupply;
    enum State { Presale, ICOFirstRound, ICOSecondRound, ICOThirdRound, Closed }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        require((currentState == State.Presale || currentState == State.ICOFirstRound || currentState == State.ICOSecondRound || currentState == State.ICOThirdRound || currentState == State.Closed));
        require(msg.value >= 0.1 ether);

        buyTokens(msg.sender);
    }
    function buyTokens(address beneficiary) internal {
        require(beneficiary != address(0));

        uint256 weiAmount = msg.value;

        uint256 tokens = getTokenAmount(weiAmount);

        require(tokens > 0);

        require(totalSaleSupply.add(tokens) <= MAX_SALE_SUPPLY);

        processPurchase(beneficiary, tokens);

        forwardFunds();

        emit TokenPurchase(msg.sender, beneficiary, weiAmount, tokens);
    }
    function getTokenAmount(uint256 weiAmount) internal view returns(uint256) {
        return weiAmount.mul(currentPrice).div(DECIMALS);
    }
    function processPurchase(address beneficiary, uint256 tokenAmount) internal {
        require(tokenAmount > 0);

        totalSaleSupply = totalSaleSupply.add(tokenAmount);

        token.mint(beneficiary, tokenAmount);

        updateState();
    }
    function forwardFunds() internal {
        require(beneficiary.send(msg.value));
    }
    function updateState() internal {
        uint256 remainingSupply = MAX_SALE_SUPPLY.sub(totalSaleSupply);

        if (remainingSupply <= maxPreICOSupply && currentState == State.Presale) {
            setState(State.ICOFirstRound);
        } else if (remainingSupply <= maxICOFirstSupply && currentState == State.ICOFirstRound) {
            setState(State.ICOSecondRound);
        } else if (remainingSupply <= maxICOSecondSupply && currentState == State.ICOSecondRound) {
            setState(State.ICOThirdRound);
        } else if (remainingSupply <= maxICOThirdSupply && currentState == State.ICOThirdRound) {
            setState(State.Closed);
        }
    }
    function setBonus(uint256 _bonus) public onlyOwner {
        bonus = _bonus;
    }
    function setStateWithBonus(State newState, uint256 newBonus) external onlyOwner {
        require(newState != State.Closed);

        if (newState == State.Presale) {
            require(currentRoundSupply == 0);
        } else if (newState == State.ICOFirstRound) {
            require(currentRoundSupply == maxPreICOSupply);
        } else if (newState == State.ICOSecondRound) {
            require(currentRoundSupply == maxPreICOSupply + maxICOFirstSupply);
        } else if (newState == State.ICOThirdRound) {
            require(currentRoundSupply == maxPreICOSupply + maxICOFirstSupply + maxICOSecondSupply);
        }

        bonus = newBonus;
        setState(newState);
    }
    function setState(State newState) external onlyOwner {
        if(newState == State.Closed){
            require(totalSaleSupply == MAX_SALE_SUPPLY);
        } else if(newState == State.Presale){
            require(currentRoundSupply == 0);
        } else if(newState == State.ICOFirstRound){
            require(currentRoundSupply == maxPreICOSupply);
        } else if(newState == State.ICOSecondRound){
            require(currentRoundSupply == maxPreICOSupply + maxICOFirstSupply);
        } else if(newState == State.ICOThirdRound){
            require(currentRoundSupply == maxPreICOSupply + maxICOFirstSupply + maxICOSecondSupply);
        }

        currentState = newState;
    }
    function acceptOwnership() public {
      require(msg.sender == owner);
      OwnershipTransferred(owner, beneficiary);
      owner = beneficiary;
    }
    function setPrice(uint256 _currentPrice) external onlyOwner {
        currentPrice = _currentPrice;
    }
    function initialize(ERC20 _token) external onlyOwner {
        require(currentState == State.Presale);

        require(_token != address(0));
        token = _token;

        currentPrice = tokenPrice;

        burn(foundersAmount, foundersWallet);
    }
    function mintPresale(address _beneficiary, uint256 _amount) external onlyOwner {
        require(currentState == State.Presale);

        require(totalSaleSupply.add(_amount) <= maxPreICOSupply);

        totalSaleSupply = totalSaleSupply.add(_amount);
        createTokens(_beneficiary, _amount);
    }
    function createTokens(address _to, uint256 _value) internal {
        require(token != address(0));
        State oldState = currentState;
        currentState = State.Closed;
        token.mint(_to, _value);
        currentState = oldState;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function burn(uint256 _value, address _to) onlyOwner public {
        require(token.burn(_value, _to));
        totalSaleSupply = totalSaleSupply.sub(_value);
    }
}

