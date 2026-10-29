pragma solidity ^0.4.18;

contract Ownable { }

contract OracleInterface { }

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

contract PreICO is OracleInterface {
    using SafeMath for uint256;
    address public owner;
    State public state = State.PreICO;
    mapping(address => uint256) balances;
    mapping(address => uint256) soldTokens;
    Token public token;
    uint256 public startPreICO;
    uint256 public startICO;
    uint256 public period;
    uint256 public collectedCent;
    uint256 public priceUSD;
    uint256 public constant rateCent = 10**18*1000;
    uint256 public constant ICOTokenHardCap = 10**18*10000000000;
    uint256 public constant preICOTokenHardCap = 10**18*2500000000;
    address public oracle;
    enum State {PreICO, ICO, CompanySell, Finish}
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event ChangeState(State oldState, State newState);
    event Mint(address indexed to, uint256 amount);
    event MintFinished();
    event UsdSale(address indexed user, uint256 weiAmount, uint256 tokensAmount);
    event Double(address indexed user, uint256 tokensAmount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier atState(State _state){
        require(state == _state);
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract MintableToken is StandardToken, Ownable, PreICO {
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event Mint(address indexed to, uint256 amount);
    event MintFinished();

    bool public mintingFinished = false;

    modifier canMint() {
        require(!mintingFinished);
        _;
    }

    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply_ = totalSupply_.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(0x0, _to, _amount);
        return true;
    }

    function finishMinting() onlyOwner canMint public returns (bool) {
        mintingFinished = true;
        MintFinished();
        return true;
    }
}

contract StandardToken is ERC20, BasicToken, PreICO, MintableToken {
    mapping (address => mapping (address => uint256)) internal allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function () external payable {
        buyTokens();
    }
    function setPriceUSD(uint256 _priceUSD) external {
        require(msg.sender == oracle || msg.sender == owner);
        priceUSD = _priceUSD;
    }
    function finishPreIco() external onlyOwner atState(State.PreICO) {
        changeState(State.ICO);
        oracle.transfer(this.balance);
    }
    function pausePreSale() external onlyOwner atState(State.PreICO) {
        setState(State.CompanySell);
    }
    function setState(State _newState) internal {
        State oldState = state;
        state = _newState;
        ChangeState(oldState, _newState);
    }
    function changeOracle(address _oracle) external onlyOwner{
        require(_oracle != address(0));
        oracle = _oracle;
    }
    function pauseSale() external onlyOwner atState(State.CompanySell) {
        setState(State.PreICO);
    }
    function startCompanySell() external onlyOwner atState(State.CompanySell) {
        setState(State.CompanySell);
    }
    function finishMinting() onlyOwner public {
        token.finishMinting();
    }
    function startIco(uint256 _startICO, uint256 _period) external onlyOwner{
        require(_period > 0);
        require(state == State.ICO || state == State.CompanySell || state == State.Finish);
        startICO = now;
        startPreICO = _startICO;
        period = _period;
        changeState(State.ICO);
    }
    function changeState(State _newState) internal {
        State oldState = state;
        state = _newState;
        ChangeState(oldState, _newState);
    }
    function getDouble() external atState(State.CompanySell) {
        if(state == State.CompanySell){
            uint256 tokensAmount = soldTokens[msg.sender];
            soldTokens[msg.sender] = 0;
            token.mint(msg.sender, tokensAmount);
            soldTokens[msg.sender] += tokensAmount;
        }
        state = State.Finish;
    }
    function usdSale(address _investor, uint256 _weiAmount) external onlyOwner{
        uint256 tokensAmount = _weiAmount.mul(100).mul(rateCent);
        collectedCent += tokensAmount;
        uint256 tokens = token.mint(_investor, tokensAmount);
        if(state == State.Finish || state == State.CompanySell){
            soldTokens[_investor] += tokensAmount;
            soldTokens += tokensAmount;
        }else{
            balances[_investor] += tokensAmount;
            soldTokens += tokensAmount;
        }
    }
    function finishICO() external onlyOwner atState(State.ICO) {
        changeState(State.CompanySell);
        oracle.transfer(this.balance);
    }
    function startPreIco(uint256 _startPreICO, uint256 _period) external onlyOwner{
        require(_period > 0);
        require(state == State.PreICO || state == State.CompanySell);

        period = _period;
        startPreICO = now;
        collectedCent = _period * priceUSD;
        ChangeState(state, State.PreICO);
    }
    function mintTokens() payable public atState(State.PreICO) atState(State.CompanySell) {
        require(now < startPreICO+period && now < startICO+period);

        require(priceUSD < getPrice());

        require(mintingFinished == false);

        state = State.PreICO;

        uint256 weiAmount = msg.value;

        uint256 tokensAmount = weiAmount.mul(rateCent).div(priceUSD);

        uint256 maxTokensAmount = getMaxTokensAmount();

        if(tokensAmount > maxTokensAmount){

            tokensAmount = maxTokensAmount;
        }

        uint256 tokensAmountLeft = maxTokensAmount.sub(tokensAmount);

        uint256 weiAmountLeft = weiAmount.sub(tokensAmount.mul(priceUSD).div(rateCent));

        msg.sender.transfer(weiAmountLeft);

        token.mint(msg.sender, tokensAmount);

        collectedCent += tokensAmount.mul(priceUSD).div(rateCent);
        soldTokens += tokensAmount;

        if(state == State.PreICO){
            balances[msg.sender] += tokensAmount;
        }else{
            soldTokens[msg.sender] += tokensAmount;
        }

        state = State.Finish;
    }
    function getPrice() internal view returns (uint256) {
        return oracle.getPriceUSD();
    }
    function getMaxTokensAmount() internal view returns (uint256) {
        if(state == State.PreICO){
            return preICOTokenHardCap.sub(soldTokens);
        }else{
            return ICOTokenHardCap.sub(soldTokens);
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}



contract Token is Ownable, MintableToken {

    string public constant name = "BitCoin";
    string public constant symbol = "BTC";
    uint8 public constant decimals = 18;

    function Token() public {
    }

}

