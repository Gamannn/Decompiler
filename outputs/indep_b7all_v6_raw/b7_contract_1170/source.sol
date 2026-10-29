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

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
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
        totalSupply = totalSupply.add(_amount);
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

contract Token {
    string public constant name = "Simple Token";
    string public constant symbol = "ST";
    uint8 public constant decimals = 18;
    uint256 public constant TOKENS_SALE = 100000000000000000000000000;
    uint256 public constant TOKENS_ADVISORS = 100000000000000000000000000;
    uint256 public constant TOKENS_FOUNDERS = 100000000000000000000000000;
    uint256 public constant TOKENS_EARLY_BACKERS = 100000000000000000000000000;
    uint256 public constant TOKENS_FUTURE = 1000000000000000000000000000;
    uint256 public constant TOKENS_ACCELERATOR = 10000000000000000000000000000;
    uint256 public constant TOKENS_MAX = 10000000000000000000000000000;
    uint256 public constant TOKENS_PER_KETHER = 1000000000000000000;
    uint256 public constant CONTRIBUTION_MIN = 1 ether / 100;
    uint256 public constant CONTRIBUTION_MAX = 100 ether;
    uint256 public constant PURCHASE_DIVIDER = 1000;
    uint256 public constant PHASE1_START_TIME = 1513030400;
    uint256 public constant PHASE2_START_TIME = 1513116800;
    uint256 public constant END_TIME = 1515708799;
    uint256 public constant DECIMALSFACTOR = 10 ** uint256(decimals);
    address public multisig = 0x0;
    bool public finalized = false;
    event Finalized();
    modifier canMint() {
        require(!finalized);
        _;
    }
    event OpsAddressUpdated(address newOpsAddress);

    function Token() public {
        mint(msg.sender, TOKENS_SALE);
        mint(multisig, TOKENS_ADVISORS);
        mint(multisig, TOKENS_FOUNDERS);
        mint(multisig, TOKENS_EARLY_BACKERS);
        mint(multisig, TOKENS_FUTURE);
        mint(multisig, TOKENS_ACCELERATOR);
        totalSupply = totalSupply.add(TOKENS_MAX);
        transferOwnership(0x0);
    }
    function finalize() onlyOwner public {
        require(totalSupply == TOKENS_MAX);
        super.finalize();
    }
    function () external payable {
        require(!paused);
        require(presaleActive());
        buyTokens();
    }
    function presaleActive() internal view returns (bool) {
        return now >= PHASE1_START_TIME && now < PHASE2_START_TIME || now >= PHASE2_START_TIME && now < endTime();
    }
    function setTokensPerKEther(uint256 _tokensPerKEther) external onlyOwner whenNotPaused returns (bool success) {
        require(currentTime() < PHASE1_START_TIME);
        require(_tokensPerKEther > 0);
        tokensPerKEther = _tokensPerKEther;
        TokensPerKetherUpdated(tokensPerKEther);
        return true;
    }
    function TOKEN_NAME() public pure returns (string) { return "Simple Token"; }
    function totalPresaleBonus() public view returns (uint256) {
        return presaleBonus;
    }
    function TOKEN_SYMBOL() public pure returns (string) { return "ST"; }
    function setAdminAddress(address _adminAddress) external returns (bool) {
        require((isOwner() || isAdmin()) && _adminAddress != adminAddress && _adminAddress != address(this) && !isContract(_adminAddress));
        adminAddress = _adminAddress;
        AdminAddressUpdated(adminAddress);
        return true;
    }
    function isOwner() internal view returns (bool) {
        return msg.sender == owner;
    }
    function isAdmin() internal view returns (bool) {
        return msg.sender == adminAddress;
    }
    function isContract(address _addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(_addr) }
        return size > 0;
    }
    function endTime() public view returns (uint256) {
        return END_TIME;
    }
    function unpause() onlyOwner whenPaused public {
        uint256 presaleBase = totalPresaleBase();
        uint256 presaleBonus = totalPresaleBonus();

        if (presaleBase > 100000000000000000000000000) {
            presaleBase = 100000000000000000000000000;
        }

        uint256 presaleTotal = presaleBase.add(presaleBonus);

        if (presaleTotal < 100000000000000000000000000) {
            presaleTotal = presaleTotal.add(100000000000000000000000000.sub(presaleTotal));
        }

        totalPresaleBase() = presaleTotal;
        totalPresaleBonus() = 0;

        super.unpause();
    }
    function updateWhitelist(address _account, uint8 _whitelist) public returns (bool) {
        require(isOwner());
        require(_account != address(0));
        require(_whitelist <= 2);
        require(!presaleFinalized());

        whitelist[_account] = _whitelist;
        Whitelisted(_account, _whitelist);
        return true;
    }
    function presaleFinalized() internal view returns (bool) {
        return now < PHASE1_START_TIME || (now >= PHASE1_START_TIME && now < PHASE2_START_TIME && currentPresaleBase() >= TOKENS_SALE);
    }
    function wallet() public view returns (address) {
        return wallet_;
    }
    function tokenContract() public view returns (Token) {
        return token;
    }
    function TOKEN_DECIMALS() public pure returns (uint8) {
        return Token.decimals;
    }
    function paused() public view returns (bool) {
        return paused;
    }
    function totalTokensSold() public view returns (uint256) {
        return tokenContract.totalSupply();
    }
    function setPhase1AccountTokensMax(uint256 _phase1AccountTokensMax) external onlyOwner whenNotPaused returns (bool success) {
        require(phase1AccountTokensMax() < 100000000000000000000000000);
        require(_phase1AccountTokensMax > 0);
        phase1AccountTokensMax = _phase1AccountTokensMax;
        Phase1AccountTokensMaxSet(_phase1AccountTokensMax);
        return true;
    }
    function addPresale(address _presale, uint256 _tokens, uint256 _bonus) external onlyOwner whenNotPaused returns (bool) {
        require(currentTime() < PHASE1_START_TIME);
        require(_tokens > 0);
        require(_bonus < _tokens);

        presaleTotalTokens = presaleTotalTokens.add(_tokens);
        require(presaleTotalTokens <= TOKENS_SALE);

        require(_presale != address(0));

        Presale p = Presale(_presale);
        require(p.totalContributed() <= _tokens);

        presaleTotalBonus = presaleTotalBonus.add(_bonus);
        presaleTotalTokensSpent = presaleTotalTokensSpent.add(_tokens);

        p.mint(this, _tokens);
        p.setBonus(_tokens, _bonus);

        emit AddPresale(_presale, _tokens, _bonus);
        return true;
    }
    function setOpsAddress(address _opsAddress) public returns (bool) {
        require(ownerIsSender() || senderIsOps());
        require(_opsAddress != address(this));
        require(isNotContract(_opsAddress));

        opsAddress = _opsAddress;
        OpsAddressUpdated(_opsAddress);
        return true;
    }
    function ownerIsSender() internal view returns (bool) {
        return msg.sender == owner;
    }
    function senderIsOps() internal view returns (bool) {
        return msg.sender == opsAddress;
    }
    function isNotContract(address _addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(_addr) }
        return size == 0;
    }
    function reclaimTokens(uint256 _tokensAmount) onlyOwner canMint public returns (bool) {
        require(_tokensAmount <= Token(tokenContract).balanceOf(this));
        address tokenContractAddress = tokenContract;
        require(Token(tokenContractAddress).transfer(owner, _tokensAmount));
        ReclaimTokens(_tokensAmount);
        return true;
    }
    function initialize() onlyOwner public returns (bool) {
        require(phase1StartTime == 0);
        require(phase2StartTime == 0);
        require(tokenContract().totalSupply() == Token.TOKENS_SALE);
        require(tokenContract().balanceOf(wallet()) >= Token.TOKENS_ADVISORS);
        emit Initialized();
        return true;
    }
    function pause() onlyOwner whenNotPaused public {
        require(paused());
        _pause();
    }
    function _pause() internal {
        require(!paused());
        paused = true;
        Pause();
    }
    function owner() public view returns (address) {
        return super.owner();
    }
    function opsAddress() public view returns (address) {
        return ops;
    }
    function burnUnsoldTokens() onlyOwner canMint public returns (bool) {
        require(trusteeContract.burnUnsoldTokens());
        emit BurnedTokens(tokenContract.balanceOf(this));
        return true;
    }
    function changeWallet(address _wallet) public onlyOwner returns (bool) {
        require(_wallet != address(0));
        require(_wallet != address(this));
        require(_wallet != multisig);
        require(_wallet != wallet);
        multisig = _wallet;
        WalletChanged(multisig);
        return true;
    }
    function whitelist(address _account) public view returns (uint8) {
        return whitelistData[_account];
    }
    function totalPresaleBase() public view returns (uint256) {
        return presaleBase;
    }
    function tokensPerKEther() public view returns (uint256) {
        return tokensPerKEther_;
    }
    function PHASE1_ACCOUNT_TOKENS_MAX() public pure returns (uint256) {
        return 100000000000000000000000000;
    }
    function pausedTime() public view returns (uint256) {
        return pausedAt;
    }
    function trusteeContract() public view returns (address) {
        return multisig;
    }
    function initiateOwnershipTransfer(address newOwner) onlyOwner public returns (bool) {
        owner = newOwner;
        OwnershipTransferred(owner, newOwner);
        return true;
    }
    function buyTokens() payable public returns (bool) {
        require(msg.value >= CONTRIBUTION_MIN && msg.value <= CONTRIBUTION_MAX);
        require(now >= PHASE1_START_TIME && now < END_TIME);
        require(tokenSaleActive());

        uint256 bonus = 0;
        if (now >= PHASE2_START_TIME) {
            bonus = 10;
        }

        uint256 weiAmount = msg.value;
        uint256 tokens = getTokenAmount(weiAmount).mul(PURCHASE_DIVIDER).div(100 + bonus);

        require(tokens <= getAvailableTokens());
        createTokens(msg.sender, tokens);
        forwardFunds(weiAmount);

        return true;
    }
    function tokenSaleActive() internal view returns (bool) {
        return (totalTokensSold() < Token.TOKENS_SALE);
    }
    function getTokenAmount(uint256 weiAmount) internal view returns (uint256) {
        return weiAmount.mul(Token.TOKENS_PER_KETHER);
    }
    function getAvailableTokens() internal view returns (uint256) {
        return Token.TOKENS_SALE.sub(totalTokensSold());
    }
    function createTokens(address beneficiary, uint256 tokenAmount) internal {
        require(tokenAmount > 0);
        token.mint(beneficiary, tokenAmount);
    }
    function forwardFunds(uint256 weiAmount) internal {
        wallet.transfer(weiAmount);
    }
    function proposedOwner() public view returns (address) {
        return newOwner;
    }
    function currentTime() public view returns (uint256) {
        return block.timestamp;
    }
    function completeOwnershipTransfer() public returns (bool) {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
        OwnershipTransferred(owner, newOwner);
        return true;
    }
    function phase1AccountTokensMax() public view returns (uint256) {
        return PHASE1_ACCOUNT_TOKENS_MAX;
    }
    function adminAddress() public view returns (address) {
        return admin;
    }
}

