pragma solidity ^0.4.11;

contract Token {

    uint256 public totalSupply;

    function balanceOf(address _owner) constant returns (uint256 balance) { _owner; balance; }

    function transfer(address _to, uint256 _value) returns (bool success) { _to; _value; success; }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) { _from; _to; _value; success; }

    function approve(address _spender, uint256 _value) returns (bool success) { _spender; _value; success; }

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) { _owner; _spender; remaining; }

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

}

contract StandardToken is Token {

    function transfer(address _to, uint256 _value) returns (bool success) {

        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {

            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {

            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }

    function balanceOf(address _owner) constant returns (uint256 balance) { _owner; balance; }

    function approve(address _spender, uint256 _value) returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) { _owner; _spender; remaining; }

    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public totalSupply;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

}

contract ShpToken is StandardToken {

    string public constant name = "Shape";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 10**26;

    address public minter;

    modifier onlyMinter { if (msg.sender != minter) throw; _ }

    constructor() {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        minter = msg.sender;
    }

    function setMinter(address _minter) onlyMinter {
        minter = _minter;
    }
}

contract ShapePreSale {
    address public owner;
    address public newOwner;
    ShpToken public shp;
    address public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    address public etherReserveAddress;
    uint256 public founderTokenCount;
    uint256 public reserveTokenCount;
    uint256 public shpExchangeRate;
    bool public closed;
    bool public paused;
    bool public allowTransfer;
    mapping (address => bool) public approvedAddresses;
    uint256 public etherPaid;
    uint256 public totalContributions;
    uint256 public minPresaleContributionEther;
    uint256 public maxPresaleContributionEther;
    uint256 public minDiscountEther;
    uint256 public firstTierDiscountUpperLimitEther;
    uint256 public secondTierDiscountUpperLimitEther;
    uint256 public thirdTierDiscountUpperLimitEther;
    uint256 public fourthTierDiscountUpperLimitEther;
    uint256 public constant MAX_GAS_PRICE = 100 * 1 finney;
    uint256 public constant BOUNTY_EXCHANGE_SHARE = 10;
    uint256 public constant FOUNDER_EXCHANGE_SHARE = 20;
    uint256 public constant RESERVE_EXCHANGE_SHARE = 30;
    uint256 public constant CALLER_EXCHANGE_SHARE = 40;
    uint256 public constant FIRST_TIER_DISCOUNT = 5;
    uint256 public constant SECOND_TIER_DISCOUNT = 10;
    uint256 public constant THIRD_TIER_DISCOUNT = 20;
    uint256 public constant FOURTH_TIER_DISCOUNT = 30;
    event OwnerUpdate(address _prevOwner, address _newOwner);
    event LogPurchase(address indexed holder, uint256 value, uint256 weiAmount);
    event LogDestroy(address indexed holder, uint256 value);
    event LogApprove(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner { if (msg.sender != owner) throw; _ }
    modifier onlyNewOwner { if (msg.sender != newOwner) throw; _ }
    modifier whenNotClosed { if (closed) throw; _ }
    modifier whenPaused { if (!paused) throw; _ }
    modifier whenNotPaused { if (paused) throw; _ }
    modifier whenTransferAllowed { if (!allowTransfer) throw; _ }

    function setAllowTransfer(bool _allowTransfer) onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 _tokenCount, address _holder) onlyOwner {
        shp.mint(_holder, _tokenCount);
        LogPurchase(_holder, _tokenCount, 0);
    }
    function trusteeAddress() constant returns (address) {
        return trustee;
    }
    function pauseContribution() onlyOwner {
        paused = true;
    }
    function onTransfer(address _from, address _to, uint256 _amount) constant returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address _newOwner, address _trustee) onlyOwner whenClosed {
        if (_newOwner == 0x0 || _trustee == 0x0) throw;
        super.transferOwnership(_newOwner);
        ShapePreSale(newOwner).transferOwnership(owner, _trustee);
    }
    function pegEtherValues(
        uint256 _minPresaleContribution,
        uint256 _maxPresaleContribution,
        uint256 _minDiscount,
        uint256 _firstTierDiscountUpperLimit,
        uint256 _secondTierDiscountUpperLimit,
        uint256 _thirdTierDiscountUpperLimit) onlyOwner {

        minPresaleContributionEther = _minPresaleContribution;
        maxPresaleContributionEther = _maxPresaleContribution;
        minDiscountEther = _minDiscount;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimit;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimit;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimit;
    }
    function onApprove(address _owner, address _spender, uint256 _amount) constant returns (bool success) {
        _owner; _spender; _amount;
        success;
    }
    function changeOwner(address _newOwner) onlyOwner {
        if (msg.sender == owner) {
            owner = _newOwner;
        }
    }
    function resumeContribution() onlyOwner {
        paused = false;
    }
    function destroyTokens(uint256 _value, address _holder) onlyOwner {
        shp.destroy(_value, _holder);
    }
    function closeSale() onlyOwner {
        closed = true;
        ClosedAt(now);
    }
    function ClosedAt(uint timestamp) constant external returns (uint) { timestamp; }
    function proxyPayment(address _owner) payable whenNotClosed returns (bool success) {
        return true;
    }
    function setShp(address _shp) onlyOwner {
        shp = ShpToken(_shp);
    }
}

