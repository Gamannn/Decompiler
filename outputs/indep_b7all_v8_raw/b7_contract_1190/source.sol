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

contract ICO {
    using SafeMath for uint256;
    uint256 constant public DECIMALS = 10**18;
    uint256 constant public MAX_SALE_SUPPLY = 100000000*DECIMALS;
    address public owner;
    State public currentState = State.Presale;
    ERC20 public token;
    address public beneficiary;
    uint256 public totalSaleSupply;
    uint256 public totalFunds;
    uint256 public tokenPrice;
    uint256 public bonus;
    uint256 public currentPrice;
    address public founderWallet;
    mapping(address => uint256) balances;
    address public foundersWallet;
    uint256 public foundersAmount;
    uint256 public maxPreICOSupply;
    uint256 public maxICOFirstSupply;
    uint256 public maxICOSecondSupply;
    uint256 public maxICOThirdSupply;
    uint256 public currentRoundSupply;
    enum State { Presale, ICOFirstRound, ICOSecondRound, ICOThirdRound, ICOFourthRound, Closed }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier atState(State _state){
        require(_state == currentState);
        _;
    }

    function () external payable {
        require((currentState > State.Presale && currentState < State.Closed));
        bool accepted = false;
        if(currentState == State.ICOFirstRound || currentState == State.ICOFourthRound){
            accepted = true;
        }else if(currentState == State.ICOSecondRound){
            accepted = currentRoundSupply <= maxICOSecondSupply;
        }else if(currentState == State.ICOThirdRound){
            accepted = currentRoundSupply <= maxICOThirdSupply;
        }else if(currentState == State.ICOFourthRound){
            accepted = currentRoundSupply <= maxICOFirstSupply;
        }
        require(accepted);
        require(msg.value >= 0.001 ether);

        buyTokens();
    }
    function buyTokens() internal {
        require(token != address(0));

        uint256 tokens = msg.value.mul(DECIMALS).div(currentPrice);
        require(tokens.add(totalSaleSupply) <= MAX_SALE_SUPPLY);

        uint256 amountToSend = tokens;
        if(currentState == State.ICOFirstRound){
            require(amountToSend.add(maxICOFirstSupply) <= maxICOFirstSupply);
        }else if(currentState == State.ICOSecondRound){
            require(amountToSend.add(maxICOSecondSupply) <= maxICOSecondSupply);
        }else if(currentState == State.ICOThirdRound){
            require(amountToSend.add(maxICOThirdSupply) <= maxICOThirdSupply);
        }else if(currentState == State.ICOFourthRound){
            require(amountToSend.add(maxICOFirstSupply) <= maxICOFirstSupply);
        }

        totalSaleSupply = totalSaleSupply.add(amountToSend);
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalFunds = totalFunds.add(msg.value);
        createTokens(amountToSend, msg.sender);
        founderWallet.transfer(msg.value);
        TokenPurchase(msg.sender, amountToSend);
    }
    function createTokens(uint256 _tokens, address _to) internal atState(State.Presale) {
        require(_tokens.add(maxPreICOSupply) <= maxPreICOSupply);
        super.createTokens(_tokens, _to);
    }
    function setBonus(uint256 _bonus) external onlyOwner{
        bonus = _bonus;
    }
    function setStateWithBonus(State _newState, uint256 _newBonus) external onlyOwner {
        bonus = _newBonus;
        setState(_newState);
    }
    function setState(State _newState) external onlyOwner {
        if(currentState == State.Presale && _newState == State.ICOFirstRound){
            require(totalSaleSupply < maxPreICOSupply);
        } else if(currentState == State.ICOFirstRound && _newState == State.ICOSecondRound){
            require(totalSaleSupply >= maxPreICOSupply && totalSaleSupply < maxPreICOSupply+maxICOFirstSupply);
        } else if(currentState == State.ICOSecondRound && _newState == State.ICOThirdRound){
            require(totalSaleSupply >= maxPreICOSupply+maxICOFirstSupply && totalSaleSupply < maxPreICOSupply+maxICOFirstSupply+maxICOSecondSupply);
        } else if(currentState == State.ICOThirdRound && _newState == State.ICOFourthRound){
            require(totalSaleSupply >= maxPreICOSupply+maxICOFirstSupply+maxICOSecondSupply && totalSaleSupply < MAX_SALE_SUPPLY);
        } else if(currentState == State.ICOFourthRound && _newState == State.Closed){
            require(totalSaleSupply == MAX_SALE_SUPPLY);
        } else if(currentState != State.Closed && _newState == State.Presale){
            revert();
        }
        currentState = _newState;
    }
    function acceptOwnership() public {
        require(msg.sender == owner);
        OwnershipTransferred(owner, beneficiary);
        owner = beneficiary;
    }
    function setPrice(uint256 _tokenPrice) external onlyOwner{
        tokenPrice = _tokenPrice;
    }
    function initialize(ERC20 _token) external onlyOwner atState(State.Presale) {
        require(_token != address(0));
        token = _token;
        currentPrice = tokenPrice;
        burn(foundersWallet,foundersAmount);
    }
    function mintPresale(address _to, uint256 _amount) external onlyOwner atState(State.Presale) {
        require(totalSaleSupply.add(_amount) <= MAX_SALE_SUPPLY);
        totalSaleSupply = totalSaleSupply.add(_amount);
        createTokens(_to,_amount);
    }
    function burn(uint256 _value, address _to) onlyOwner public{
        require(token.burn(_value,_to));
        totalSaleSupply = totalSaleSupply.sub(_value);
    }
}

