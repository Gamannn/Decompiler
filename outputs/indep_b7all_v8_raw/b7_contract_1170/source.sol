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

contract owned {
    address public owner;
    address public proposedOwner;
    bool public finalized;
    bool public paused;
    uint256 public endTime;
    uint256 public pausedTime;
    uint256 public tokensPerKEther;
    uint256 public phase1AccountTokensMax;
    address public wallet;
    StandardToken public tokenContract;
    Trustee public trusteeContract;
    uint256 public totalTokensSold;
    uint256 public totalPresaleBonus;
    uint256 public totalPresaleBase;
    mapping (address => uint8) public whitelist;
    string public constant TOKEN_NAME = "Simple Token";
    string public constant TOKEN_SYMBOL = "ST";
    uint8 public constant TOKEN_DECIMALS = 18;
    uint256 public constant TOKENS_MAX = 1000000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_SALE = 800000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_ADVISORS = 10000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_FOUNDERS = 10000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_EARLY_BACKERS = 10000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_ACCELERATOR = 10000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant TOKENS_FUTURE = 10000000 * (10 ** uint256(TOKEN_DECIMALS));
    uint256 public constant CONTRIBUTION_MIN = 1 ether;
    uint256 public constant CONTRIBUTION_MAX = 100 ether;
    uint256 public constant TOKENS_PER_KETHER = 1000000;
    uint256 public constant PURCHASE_DIVIDER = 1000;
    uint256 public constant PHASE1_START_TIME = 1510732800;
    uint256 public constant PHASE2_START_TIME = 1511596800;
    uint256 public constant END_TIME = 1513324800;
    uint256 public constant DECIMALSFACTOR = 10 ** 18;
    uint256 public constant PHASE1_ACCOUNT_TOKENS_MAX = 100000000 * (10 ** uint256(TOKEN_DECIMALS));
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyProposedOwner() {
        require(msg.sender == proposedOwner);
        _;
    }
}

contract StandardToken {
    using SafeMath for uint256;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event IssueTokens(address indexed to, uint256 amount);
    event DestroyTokens(address indexed from, uint256 amount);
    event SetOpsAddress(address indexed newOpsAddress);

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        if (balances[msg.sender] >= _value && balances[_to].add(_value) > balances[_to]) {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            balances[_to] = balances[_to].add(_value);
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        if (balances[_from] >= _value && allowed[_from][msg.sender].add(_value) > allowed[_from][msg.sender] &&
            balances[_to].add(_value) > balances[_to]) {
            balances[_to] = balances[_to].add(_value);
            balances[_from] = balances[_from].sub(_value);
            allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function issueTokens(address _to, uint256 _amount) onlyOwner returns (bool success) {
        require((_to != 0x0) && (_amount > 0));
        balances[_to] = balances[_to].add(_amount);
        totalSupply = totalSupply.add(_amount);
        IssueTokens(_to, _amount);
        return true;
    }
    function destroyTokens(address _to, uint256 _amount) onlyOwner returns (bool success) {
        require((_to != 0x0) && (_amount > 0));
        balances[_to] = balances[_to].sub(_amount);
        totalSupply = totalSupply.sub(_amount);
        DestroyTokens(_to, _amount);
        return true;
    }
    function () payable {
        require(!paused);
        require((currentTime() < PHASE1_START_TIME) || ((currentTime() >= PHASE1_START_TIME) && (currentTime() < END_TIME)));
        buyTokens();
    }
    function setTokensPerKEther(uint256 _tokensPerKEther) onlyOwner returns (bool success) {
        require(!paused);
        require(currentTime() < PHASE1_START_TIME);
        require(_tokensPerKEther >= TOKENS_PER_KETHER);
        require(_tokensPerKEther > 0);
        tokensPerKEther = _tokensPerKEther;
        TokensPerKEtherUpdated(tokensPerKEther);
        return true;
    }
    function setAdminAddress(address _adminAddress) onlyOwner returns (bool success) {
        require(_adminAddress != owner);
        require(_adminAddress != address(this));
        require(!isContract(_adminAddress));

        adminAddress = _adminAddress;
        AdminAddressSet(_adminAddress);
        return true;
    }
    function isContract(address _addr) constant internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function unpause() external onlyProposedOwner {
        require(paused);
        uint256 elapsedTime = now.sub(endTime);
        if (elapsedTime > 17 days) {
            if (pausedTime < 17 days) {
                pausedTime = pausedTime.add(17 days.sub(elapsedTime));
            } else {
                pausedTime = pausedTime.add(elapsedTime);
            }
        } else {
            pausedTime = 0;
        }
        super.unpause();
    }
    function finalize() onlyProposedOwner returns (bool success) {
        return doFinalize();
    }
    function doFinalize() internal returns (bool success) {
        require(paused);
        finalized = true;
        Finalized();
        return true;
    }
    function updateWhitelist(address _beneficiary, uint8 _whitelistValue) onlyOwner returns (bool success) {
        require(_beneficiary != 0x0);
        require(_whitelistValue <= 2);
        require(!isSaleActive());
        whitelist[_beneficiary] = _whitelistValue;
        Whitelisted(_beneficiary, _whitelistValue);
        return true;
    }
    function isSaleActive() internal constant returns (bool saleIsOpen) {
        if ((totalTokensSold < TOKENS_SALE) && (!paused) && (currentTime() >= PHASE1_START_TIME) && (currentTime() < END_TIME)) {
            return true;
        }
        return false;
    }
    function setPhase1AccountTokensMax(uint256 _phase1AccountTokensMax) onlyOwner returns (bool success) {
        require(!paused);
        require(currentTime() < PHASE1_START_TIME);
        require(_phase1AccountTokensMax > 0);
        phase1AccountTokensMax = _phase1AccountTokensMax;
        Phase1AccountTokensMaxSet(phase1AccountTokensMax);
        return true;
    }
    function Phase1AccountTokensMaxSet(uint256 _phase1AccountTokensMax) external constant returns (uint256) {_phase1AccountTokensMax; throw;}
    function addPresale(address _presale, uint256 _base, uint256 _bonus) onlyOwner returns (bool success) {
        require(!paused);
        require(currentTime() < PHASE1_START_TIME);
        require(totalTokensSold <= PHASE1_ACCOUNT_TOKENS_MAX);
        require(_presale != 0x0);
        require(_base > 0);
        require(_bonus < _base);
        totalTokensSold = totalTokensSold.add(_base);
        require(totalTokensSold <= PHASE1_ACCOUNT_TOKENS_MAX);
        require(tokenContract.balanceOf(this) >= _base);
        totalPresaleBase = totalPresaleBase.add(_base);
        totalPresaleBonus = totalPresaleBonus.add(_bonus);
        require(tokenContract.transfer(_presale, _base));
        require(trusteeContract.createPresale(_presale, _base, _bonus, 0));
        PresaleAdded(_presale, _base, _bonus);
        return true;
    }
    function setOpsAddress(address _opsAddress) onlyOwner returns (bool success) {
        require(owner != _opsAddress);
        require(_opsAddress != address(this));
        require(!isContract(_opsAddress));

        opsAddress = _opsAddress;
        SetOpsAddress(_opsAddress);
        return true;
    }
    function reclaimTokens(uint256 _tokensAmount) external onlyFinalized returns (bool success) {
        require(verifyClaimer(msg.sender));
        var balance = tokenContract.balanceOf(this);
        require(balance >= _tokensAmount);
        var issuedTo = tokenContract.owner();
        require(issuedTo != 0x0);
        require(tokenContract.transfer(issuedTo, _tokensAmount));
        ReclaimTokens(_tokensAmount);
        return true;
    }
    function verifyClaimer(address _claimer) private constant returns (bool success) {
        return ((_claimer != 0x0) && (_claimer == owner));
    }
    function initialize() onlyOwner returns (bool success) {
        require(totalTokensSold == 0);
        require(totalPresaleBonus == 0);
        require(totalPresaleBase == 0);
        require(trusteeContract.balanceOf(this) == TOKENS_ADVISORS);
        require(tokenContract.balanceOf(this) < TOKENS_SALE);
        Initialize();
        return true;
    }
    function pause() external {
        require(pausedTime() == 0);
        require(!paused);
        require(!finalized());
        pausedTime = now;
        Paused();
    }
    function opsAddress() external constant returns (address) {
        return opsAddress;
    }
    function burnUnsoldTokens() external onlyFinalized returns (bool success) {
        require(isAuthorized(msg.sender));

        uint256 unsoldTokens = tokenContract.balanceOf(this);
        require(trusteeContract.destroyTokens(this, unsoldTokens));
        BurnUnsoldTokens(unsoldTokens);
        return true;
    }
    function changeWallet(address newWallet) onlyOwner returns (bool success) {
        require(newWallet != 0x0);
        require(newWallet != address(this));
        require(wallet != newWallet);
        require(trusteeContract != newWallet);
        wallet = newWallet;
        WalletChanged(newWallet);
        return true;
    }
    function whitelist(address _beneficiary) external constant returns (uint8) {
        return whitelist[_beneficiary];
    }
    function initiateOwnershipTransfer(address newOwner) onlyOwner returns (bool success) {
        proposedOwner = newOwner;
        OwnershipTransferred(owner, newOwner);
        return true;
    }
    function completeOwnershipTransfer() onlyProposedOwner returns (bool success) {
        owner = proposedOwner;
        delete proposedOwner;
        OwnershipTransferred(owner, proposedOwner);
        return true;
    }
    function adminAddress() constant external returns (address) {
        return adminAddress;
    }
}


// dropped 2 malformed fragment(s) from the model output
