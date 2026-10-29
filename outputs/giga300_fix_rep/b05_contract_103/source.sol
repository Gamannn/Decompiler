pragma solidity ^0.4.18;

contract Exchange {
    uint256 public priceInWei;
    address public creator;
    Token token;
    ExchangeState public exchangeState;
    uint256 public multiplier;
    bool public drainEther;
    bool public drainTokens;
    event LogExchangeStarted();
    event LogExchangeStopped();
    event LogTokenExchanged(address indexed _buyer, uint256 _amount);
    modifier onlyCreator {
        require(msg.sender == creator);
        _;
    }
    modifier whenExchangeActive {
        require(exchangeState == ExchangeState.ACTIVE);
        _;
    }
    modifier whenExchangeInactive {
        require(exchangeState == ExchangeState.INACTIVE);
        _;
    }
    modifier whenDrainEther {
        require(drainEther);
        _;
    }
    modifier whenDrainTokens {
        require(drainTokens);
        _;
    }
}

contract Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(_value <= balances[msg.sender]);
        balances[msg.sender] = sub(balances[msg.sender], _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        var allowance = allowed[_from][msg.sender];
        require(_value <= balances[_from]);
        require(_value <= allowance);
        balances[_from] = sub(balances[_from], _value);
        balances[_to] = add(balances[_to], _value);
        allowed[_from][msg.sender] = sub(allowance, _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function startExchange() external onlyCreator returns (bool success) {
        exchangeState = ExchangeState.ACTIVE;
        return true;
    }
    function tokenExchanged() constant returns (address buyer) {
        return msg.sender;
    }
    function safeDiv(uint256 a, uint256 b) pure returns (uint256 c) {
        require(a > 0);
        c = b / a;
        assert(a * c == b);
    }
    function setTokenPriceInWei(uint256 _tokenPriceInWei) external onlyCreator whenExchangeInactive returns (bool success) {
        priceInWei = _tokenPriceInWei;
        return true;
    }
    function safeMul(uint256 a, uint256 b) returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
    }
    function stopExchange() external onlyCreator returns (bool success) {
        exchangeState = ExchangeState.INACTIVE;
        return true;
    }
    function removeContract() external onlyCreator whenExchangeInactive {
        selfdestruct(msg.sender);
    }
    function () payable external whenExchangeActive {
        uint256 tokensBought = safeMul(msg.value, priceInWei);
        tokensBought = safeDiv(tokensBought, multiplier);
        if (tokensBought > token.balanceOf(this)) {
            revert();
        } else {
            token.transfer(msg.sender, tokensBought);
            LogTokenExchanged(msg.sender, tokensBought);
        }
    }
}

