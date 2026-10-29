pragma solidity ^0.4.18;

contract ERC20Basic { }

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

contract BasicToken is ERC20Basic {
    event Transfer(address, address, uint256);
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

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
}

contract BurnableToken is BasicToken {

    event Burn(address indexed burner, uint256 value);

    function burn(uint256 _value) public {
        _burn(msg.sender, _value);
    }

    function _burn(address _who, uint256 _value) internal {
        require(_value <= balances[_who]);

        balances[_who] = balances[_who].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        Burn(_who, _value);
        Transfer(_who, address(0), _value);
    }
}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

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
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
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
    function rateCent() public view returns (uint256) {
        return 10**18;
    }
    function setPriceUSD(uint256 newPrice) external {
        require((msg.sender == oracle) || (msg.sender == owner));

        priceUSD = newPrice;
    }
    function ICOTokenHardCap() public view returns (uint256) {
        return 1000000000*rateCent();
    }
    function finishPreIco() external {
        require(msg.sender == owner);
        require(state != State.PreICO);
        setState(State.Pause);
        token.transfer(owner, this.balance);
    }
    function setState(state newState) internal {
        State oldState = state;
        state = newState;
        StateChanged(oldState, newState);
    }
    function pausePreSale() external onlyOwner {
        require(state == State.PreICO);
        _pause(State.PausePreSale);
    }
    function _pause(State _state) internal {
        State oldState = state;
        state = _state;
        Pause(oldState, _state);
    }
    function changeOracle(address newOracle) external onlyOwner {
        require(newOracle != address(0));
        oracle = newOracle;
    }
    function pauseSale() external onlyOwner {
        require(state == State.ICO);
        _pause(State.PauseSale);
    }
    function soldTokens() public view returns (uint256) {
        return soldTokens_;
    }
    function startCompanySell() external {
        require(msg.sender == owner);
        require(state == State.PreICO);
        setState(State.Sell);
    }
    function finishMinting() onlyOwner public returns (bool) {
        return token.finishMinting();
    }
    function oracle() public view returns (address) {
        return oracleAddress;
    }
    function startICO() public view returns (uint256) {
        return startICOTime;
    }
    function owner() public view returns (address) {
        return ownership.owner;
    }
    function preICOTokenHardCap() public pure returns (uint256) {
        return 100000000000000000000000000;
    }
    function priceUSD() public view returns (uint256) {
        return currentPriceUSD;
    }
    function startIco(uint256 _period, uint256 _rate) external onlyOwner {
        require(_rate > 0);
        require(state() == State.PREICO || state() == State.SALE || state() == State.COMPANY_SELL);
        period = _period;
        startDate = now;
        tokensPerEth = _rate * rateCent();
        setState(State.SALE);
    }
    function getDouble() external {
        require(state != State.Paused);
        state = State.Paused;
        require(state == State.Paused || state == State.SaleEnded);
        if(state == State.Paused){
            uint256 tokens = balances[msg.sender];
            balances[msg.sender] = 0;
            token.mint(msg.sender, tokens);
            balances[msg.sender] += tokens;
        }else{
            uint256 bonus = balances[msg.sender];
            balances[msg.sender] = 0;
            balances[msg.sender] = 0;
            token.mint(msg.sender, tokens+bonus);
        }
        state = State.None;
    }
    function collectedCent() public view returns (uint256) {
        return collectedCent_;
    }
    function usdSale(address _investor, uint256 _usdAmount) external onlyOwner {
        uint256 tokens = _usdAmount.mul(100);
        tokens = SafeMath.div(tokens, priceUSD());
        soldTokens += tokens;
        token.mint(_investor, tokens);
        if(state == State.PausePreSale || state == State.PauseSale){
            balances[_investor] += tokens;
        }else{
            balances[oracle] += tokens;
        }
    }
    function startPreICO() public view returns (uint256) {
        return preICOStartBlock;
    }
    function state() public view returns (State) {
        return State(currentState);
    }
    function finishICO() external {
        require(msg.sender == owner);
        require(currentState == State.FINISH_PREICO);
        setState(State.COMPANY_SALE);
        companyWallet.transfer(this.balance);
    }
    function startPreIco(uint256 _startDate, uint256 _durationDays) external onlyOwner {
        require(_durationDays > 0);
        require(state == State.None || state == State.PreIco);
        startDate = _startDate;
        startTime = now;
        endTime = startTime.add(_durationDays.mul(1 days));
        setState(State.PreIco);
    }
    function mintTokens() payable public {
        require((state == State.PreICO && now < startTimePreICO + durationPreICO) || (state == State.ICO && now < startTimeICO + durationICO));

        require(collectedCent() >= hardCap());

        require(mintingFinished == false);

        mintingFinished = true;

        uint256 centAmount = msg.value;
        uint256 tokens = centAmount.mul(rateCent());
        uint256 bonusTokens = tokens.mul(getDouble()).div(10**18);
        uint256 maxBonusTokens = hardCap().mul(10).div(100);
        if (soldTokens() + tokens + bonusTokens > hardCap()) {
            bonusTokens = maxBonusTokens.sub(soldTokens());
            tokens = (maxBonusTokens.sub(bonusTokens)).sub(soldTokens());
        }

        uint256 refund = centAmount - tokens.sub(bonusTokens);

        msg.sender.transfer(refund);

        token.mint(msg.sender, tokens);
        token.mint(msg.sender, bonusTokens);

        soldTokens_ += tokens + bonusTokens;
        collectedCent_ += tokens;

        if(state == State.PreICO){
            balances_[msg.sender] += tokens + bonusTokens;
        }else{
            balances_[msg.sender] += tokens + bonusTokens;
        }

        mintingFinished = false;
    }
    function period() public view returns (uint256) {
        return endICO - now;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        owner = newOwner;
    }
    function token() public view returns (Token) {
        return tokenContract;
    }
}

contract MintableToken is StandardToken, Ownable {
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

contract PausableToken is StandardToken, Pausable {

    function transfer(address _to, uint256 _value) public whenNotPaused returns (bool) {
        return super.transfer(_to, _value);
    }

    function transferFrom(address _from, address _to, uint256 _value) public whenNotPaused returns (bool) {
        return super.transferFrom(_from, _to, _value);
    }

    function approve(address _spender, uint256 _value) public whenNotPaused returns (bool) {
        return super.approve(_spender, _value);
    }

    function increaseApproval(address _spender, uint _addedValue) public whenNotPaused returns (bool success) {
        return super.increaseApproval(_spender, _addedValue);
    }

    function decreaseApproval(address _spender, uint _subtractedValue) public whenNotPaused returns (bool success) {
        return super.decreaseApproval(_spender, _subtractedValue);
    }
}

contract Token is MintableToken, BurnableToken, PausableToken, Ownable {

    string public constant name = "BitPayCoin";
    string public constant symbol = "BPC";
    uint8 public constant decimals = 18;

    event IssuanceFinished();

    bool public issuanceFinished = false;

    modifier canIssue() {
        require(!issuanceFinished);
        _;
    }

    function issue(uint256 _amount) onlyOwner canIssue public {
        totalSupply_ = totalSupply_.add(_amount);
        balances[msg.sender] = balances[msg.sender].add(_amount);
        Transfer(0x0, msg.sender, _amount);
    }

    function finishIssuance() onlyOwner public {
        issuanceFinished = true;
        IssuanceFinished();
    }

}

