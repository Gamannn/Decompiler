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

contract ERC20 is Ownable {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    function balanceOf(address _owner) public view returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public view returns (uint256 remaining);
}

contract PreIco {
    using SafeMath for uint256;
    address public owner;
    State public state = State.PREICO;
    bool public pausePreSale = false;
    bool public pauseSale = false;
    mapping(address => uint256) balances;
    mapping(address => uint256) soldTokens;
    ERC20 public token;
    uint256 public startIco;
    uint256 public startPreICO;
    uint256 public period;
    uint256 public collectedCent;
    uint256 public soldTokens;
    uint256 public rateCent = 1000000000000000000;
    uint256 public ICOTokenHardCap = 1000000000000000000000000000;
    uint256 public preICOTokenHardCap = 250000000000000000000000000;
    OracleInterface public oracle;
    address companyAddress;
    enum State { PREICO, ICO, FINISHICO, FINISHPREICO, PAUSEPREICO, PAUSETOKENS, PAUSESALE, FINISHSALE }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier atState(State _state) {
        require(state == _state);
        _;
    }
    modifier atLeastState(State _state) {
        require(state >= _state);
        _;
    }
    modifier whenNotPaused() {
      require(!pausePreSale && !pauseSale);
      _;
    }
    modifier whenPaused() {
      require(pausePreSale || pauseSale);
      _;
    }

    function () external payable {
        buyTokens();
    }
    function setPriceUSD(uint256 _priceUSD) external {
        require((msg.sender == oracle) || (msg.sender == owner));
        rateCent = _priceUSD;
    }
    function finishPreIco() external onlyOwner atState(State.PREICO) {
        companyAddress.transfer(this.balance);
    }
    function changeOracle(OracleInterface _oracle) external onlyOwner {
        require(_oracle != address(0));
        oracle = _oracle;
    }
    function startCompanySell() external onlyOwner atState(State.FINISHPREICO) {
        setState(State.PAUSETOKENS);
    }
    function setState(State _state) internal {
        require(_state > State.FINISHPREICO);
        state = _state;
        emit StateChanged(state, _state);
    }
    function finishMinting() external onlyOwner {
        token.finishMinting();
    }
    function startICO() public atState(State.PREICO) returns (uint256) {
        startIco = now;
    }
    function priceUSD() public view returns (uint256) {
        return oracle.price();
    }
    function getDouble() external atState(State.FINISHPREICO) {
        require(state == State.FINISHPREICO);

        if(state == State.FINISHPREICO){
            uint256 tokens = soldTokens[msg.sender];
            soldTokens[msg.sender] = 0;
            token.transfer(msg.sender, tokens);
            balances[msg.sender] += tokens;
            state = State.PAUSEPREICO;
        }
    }
    function usdSale(address _investor, uint256 _amount) external onlyOwner {
        uint256 tokens = _amount.mul(100);

        collectedCent += tokens;

        token.transfer(_investor, tokens);
    }
    function finishICO() external onlyOwner atState(State.FINISHICO) {
        finish();
        companyAddress.transfer(this.balance);
    }
    function finish() internal {
        state = State.FINISHICO;
        emit OwnershipTransferred(owner, address(0));
    }
    function startPreIco(uint256 _startPreICO, uint256 _period) external onlyOwner {
        require(_startPreICO > 0);
        require(state == State.PREICO || state == State.FINISHPREICO);
        startPreICO = _startPreICO;
        startIco = startPreICO;
        period = _period;
        soldTokens = preICOTokenHardCap.mul(rateCent);
        setState(State.PREICO);
    }
    function mintTokens() external payable {
        require((state == State.PREICO || state == State.ICO));
        require(now < startIco.add(period).add(1 days) || now < startPreICO.add(period).add(1 days));

        uint256 tokens = getDouble();
        require(tokens >= 1);

        uint256 weiAmount = msg.value;
        uint256 bonus = tokens.mul(weiAmount).div(1 ether);
        uint256 finalTokens = tokens.sub(bonus);

        require(finalTokens.add(collectedCent) <= ICOTokenHardCap);

        require(bonus.add(finalTokens) <= tokens);

        msg.sender.transfer(weiAmount.sub(bonus));

        token.transfer(msg.sender, finalTokens);

        collectedCent += finalTokens;
        soldTokens += finalTokens;

        soldTokens[msg.sender] += finalTokens;

        state = State.FINISHPREICO;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      owner = newOwner;
    }
}

