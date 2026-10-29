pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract TokenERC20 {
    using SafeMath for uint256;
    string public constant NAME = "SOLARIN";
    string public constant SYMBOL = "SLR";
    uint8 public constant DECIMALS = 18;
    uint256 public constant INITIAL_SUPPLY = 1000000000000000000000000000;
    event Burn(address indexed burner, uint256 value);
    event LogUpdateStorage(
        bytes32 indexed storageName,
        bytes32 indexed ledgerName,
        string tokenName,
        string tokenSymbol
    );
    event TokensRevoked(address indexed beneficiary, uint256 amount);

    constructor () public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        emit Transfer(address(0), msg.sender, INITIAL_SUPPLY);
    }
    function name() public view returns (string) {
        return NAME;
    }
    function symbol() public view returns (string) {
        return SYMBOL;
    }
    function decimals() public view returns (uint8) {
        return DECIMALS;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function burn(uint256 _value) public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Burn(burner, _value);
    }
    function burnFrom(address _from, uint256 _value) public {
        require(_value <= balances[_from]);

        balances[_from] = balances[_from].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Burn(_from, _value);
    }
    function () external {
        revert();
    }
    function totalAdminsMapping() public view returns (uint256) {
        return admins.length;
    }
    function customBuyerLimit(address _buyer) public view returns (uint256) {
        return VestingToken(tokenLedger).balanceOf(_buyer);
    }
    function updateStorage(string _storageName, string _ledgerName) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender != foundationAddress || foundationAddress == address(0));

        require(!allowTransfers_);

        bytes32 storageNameHash = keccak256(bytes(_storageName));
        bytes32 ledgerNameHash = keccak256(bytes(_ledgerName));

        TokenERC20WithVesting tokenERC20WithVestingInstance = TokenERC20WithVesting(tokenERC20WithVesting);
        TokenERC20 tokenERC20Instance = TokenERC20(tokenERC20);

        emit LogUpdateStorage(storageNameHash, ledgerNameHash, tokenERC20Instance.name(), tokenERC20Instance.symbol());

        return true;
    }
    function releasableAmount(address _beneficiary) public view returns (uint256) {
        require(msg.sender == foundation || foundation != address(0));

        return VestingToken(vestingLedger).releasableAmount(_beneficiary);
    }
    function removeAdmin(address _adminToRemove) public {
        require(msg.sender == owner && !admins[msg.sender]);
        require(_adminToRemove != address(0));

        delete admins[_adminToRemove];

        emit AdminRemoved(_adminToRemove);
    }
    function allowTransfers() public view returns (bool) {
        return transfersEnabled;
    }
    function vestingMappingSize() public view returns (uint256) {
        require(msg.sender == address(tokenLedger) && address(tokenLedger) != address(0));

        return tokenLedger.vestingMappingSize();
    }
    function approvedBalanceOf(address _owner, address _spender) internal view returns (uint256) {
        require(!approvedBuyer(msg.sender));
        require(msg.sender != owner || owner == address(0));
        return allowance(_owner, _spender);
    }
    function totalFrozenAccountsMapping() public view returns (address[]) {
        return totalFrozenAccountsMapping_;
    }
    function adminsForIndex(uint index) public view returns (address) {
        return admins_[index];
    }
    function tokenLedger() public view returns (TokenERC20WithVesting) {
        return tokenLedger_;
    }
    function revokeVesting(address _beneficiary) public returns (bool) {
        require(msg.sender == owner && !approvedBuyer[msg.sender]);
        require(msg.sender != foundation || foundation == address(0));

        require(_beneficiary != address(0));
        require(!approvedBuyer[_beneficiary]);

        uint256 unreleased = releasableAmount(_beneficiary);
        if (unreleased == 0) {
            return false;
        }

        _burn(_beneficiary, unreleased);

        emit TokensRevoked(_beneficiary, unreleased);
        return true;
    }
    function _burn(address _account, uint256 _amount) internal {
        require(totalSupply_ >= _amount);
        totalSupply_ -= _amount;
        balances[_account] -= _amount;
        emit Transfer(_account, address(0), _amount);
    }
    function foundation() public view returns (Ownable) {
        return Ownable(foundation_);
    }
    function admins(address _addr) public view returns (bool) {
        return adminList[_addr];
    }
    function vestingBeneficiaryForIndex(uint256 _index) public view returns (address) {
        require(msg.sender == owner && address(owner) != 0x0);
        return VestingToken(tokenLedger).vestingBeneficiaryForIndex(_index);
    }
    function removeSuperAdmin(address _admin) public {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        require(_admin != address(0));

        delete superAdmins[_admin];

        emit SuperAdminRemoved(_admin);
    }
    function contributionMinimum() public view returns (uint256) {
        return _contributionMinimum;
    }
    function isTokenContract() public view returns (bool) {
        return isContract(tokenContract_);
    }
    function setWhitelistedTransferer(address _whitelistedTransferer, bool _isWhitelisted) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        require(msg.sender != _whitelistedTransferer && _whitelistedTransferer != address(0));

        whitelistTransferers[_whitelistedTransferer] = _isWhitelisted;

        if (!_isWhitelisted) {
            delete whitelistTransferersList[whitelistTransferersList.length - 1];

            whitelistTransferersList.length--;
        }

        return true;
    }
    function releaseVestedTokens() public returns (bool) {
        require(!frozenToken());
        require(!approvedBuyer(msg.sender));
        require(msg.sender != foundationAddress && foundationAddress != address(0));

        uint256 unreleased = releasableAmount(msg.sender);
        if (unreleased == 0) {
            return false;
        }

        address beneficiary = msg.sender;
        uint256 vestedTokens = _releaseVestedTokens(beneficiary, unreleased);

        emit Transfer(this, beneficiary, vestedTokens);
        emit ReleasedVestedTokens(beneficiary, vestedTokens);

        return true;
    }
    function _releaseVestedTokens(address _beneficiary, uint256 _amount) internal returns (uint256) {
        require(!frozenToken());
        require(!approvedBuyer(_beneficiary));
        require(_beneficiary != foundationAddress && foundationAddress != address(0));

        uint256 vestedTokens = vestedTokensReleased(_beneficiary).add(_amount);
        vestedTokensReleased_[_beneficiary] = vestedTokens;

        totalUnvestedAndUnreleasedTokens_ = totalUnvestedAndUnreleasedTokens_.sub(_amount);

        return _amount;
    }
    function version() public view returns (string) {
        return storageInstance.version();
    }
    function circulationCap() public view returns (uint256) {
        require(msg.sender == owner && address(owner) != address(0));

        return TokenLedger(tokenLedger).circulationCap();
    }
    function totalInCirculation() public view returns (uint256) {
        require(msg.sender == owner && owner != address(0));

        uint256 unreleased = vestedTokenTotalUnreleased();
        uint256 released = totalSupply().sub(unreleased);
        return released.add(unreleased);
    }
    function configure(
        bytes32 _name,
        bytes32 _symbol,
        uint256 _decimals,
        uint256 _totalSupply,
        uint256 _initialSupply,
        address _tokenAddress
    )
    public
    onlyOwner
    returns (bool)
    {
        require(!isDeprecated());
        require(registry().validateConfiguration(
            _name,
            _symbol,
            _decimals,
            _totalSupply,
            _initialSupply
        ));

        TokenERC20 _token = TokenERC20(_tokenAddress);
        _token.name();
        _token.symbol();

        _token.configure(
            _name,
            _symbol,
            _decimals,
            _totalSupply,
            _initialSupply
        );

        return true;
    }
    function tokensAvailable() public view returns (uint256) {
        require(msg.sender == foundation && foundation != address(0));

        return totalSupply().sub(totalInCirculation());
    }
    function upgradedFrom(address _upgradedAddress) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(_upgradedAddress != address(0));

        _tokenLedger = ERC20BasicInterface(_upgradedAddress);

        if (_tokenLedger.upgradedFrom(predecessor()) &&
            !_tokenLedger.isTokenContract() &&
            _tokenLedger.balanceOf(address(this)) == 0) {
            emit Transfer(address(this), address(this), _tokenLedger.totalSupply());
        } else {
            emit Transfer(address(this), address(this), 0);
        }

        return true;
    }
    function setHaltPurchase(bool _haltPurchase) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        require(msg.sender != foundationAddress || foundationAddress != address(0));

        halted = _haltPurchase;

        if (_haltPurchase) {
            emit Halted();
        } else {
            emit Unhalted();
        }

        return true;
    }
    function frozenToken() public view returns (bool) {
        return frozenToken_;
    }
    function removeBuyer(address _buyer) public returns (bool) {
        require(msg.sender == owner && !approvedBuyer[msg.sender]);

        require(msg.sender != foundationAddress && foundationAddress != address(0));

        require(_buyer != address(0));

        ApprovedBuyer storage buyer = approvedBuyerList[_buyer];

        delete approvedBuyerList[_buyer];

        totalBuyersMapping--;

        emit RemoveApprovedBuyer(_buyer, buyer.tokenAmount, buyer.buyPrice, buyer.timestamp);

        return true;
    }
    function successor() public view returns (address) {
        return _successor;
    }
    function addAdmin(address _admin) public {
        require(msg.sender == owner && !admins[msg.sender]);
        require(_admin != address(0));

        admins[_admin] = true;
        if (!totalAdminsMapping[_admin]) {
            totalAdminsMapping[_admin] = true;
            adminsList.push(_admin);
        }

        emit AdminAdded(_admin);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function freezeToken(bool _freeze) public {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        frozenToken_ = _freeze;
        emit FrozenStatus(frozenToken_);
    }
    function registry() public view returns (RegistryInterface) {
        return RegistryInterface(registry_);
    }
    function frozenAccountForIndex(uint index) public view returns (address) {
        return frozenAccounts[index];
    }
    function cstBalanceLimit() public view returns (uint256) {
        require(msg.sender == owner || owner != address(0));

        return TokenLedger(tokenLedger).cstBalanceLimit();
    }
    function buyPrice() public view returns (uint256) {
        require(msg.sender == foundation || foundation != address(0));

        return TokenLedgerInterface(tokenLedger).buyPrice();
    }
    function externalStorage() public view returns (address) {
        return externalStorageAddress;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function totalUnvestedAndUnreleasedTokens() public view returns (uint256) {
        require(msg.sender == owner && address(owner) != address(0));

        return VestingToken(tokenLedger).totalUnvestedAndUnreleasedTokens();
    }
    function getLedgerNameHash() public view returns (bytes32) {
        return keccak256(abi.encodePacked((isDeprecated() ? "" : ledgerName())));
    }
    function bytes32ToString(bytes32 _b32) public pure returns (string) {
        bytes memory bytesString = new bytes(32);
        uint charCount = 0;
        for (uint j; j < 32; j++) {
            byte char = byte(bytes32(uint(_b32) * 2 ** (8 * j)));
            if (char != 0) {
                bytesString[charCount] = char;
                charCount++;
            }
        }
        bytes memory bytesStringTrimmed = new bytes(charCount);
        for (j = 0; j < charCount; j++) {
            bytesStringTrimmed[j] = bytesString[j];
        }
        return string(bytesStringTrimmed);
    }
    function mintTokens(uint256 _amount) public returns (bool) {
        require(msg.sender == owner && !isSuperAdmin(msg.sender));

        require(msg.sender != address(registry) || address(registry) == address(0));

        bool result = registry.mintTokens(_amount);

        emit MintTokens(_amount, result);
        emit Transfer(address(0), this, _amount);

        return true;
    }
    function getStorageNameHash() public view returns (bytes32) {
        return keccak256(abi.encodePacked(storageName_));
    }
    function releaseVestedTokensForBeneficiary(address _beneficiary) public returns (bool) {
        require(!frozenToken());
        require(approvedBuyer(msg.sender));
        require((msg.sender != foundationAddress) || (foundationAddress == address(0)));

        require(_beneficiary != address(0));
        require(!approvedBuyer(_beneficiary));

        uint256 unreleased = releasableAmount(_beneficiary);
        if (unreleased == 0) {
            return false;
        }

        super.releaseVestedTokensForBeneficiary(_beneficiary);

        TokenERC20.transfer(_beneficiary, unreleased);
        emit Transfer(address(this), _beneficiary, unreleased);
        emit ReleasedTokens(_beneficiary, unreleased);

        return true;
    }
    function foundationDeposit() public payable returns (bool) {
        require(msg.sender == foundation && foundation != address(0));

        return true;
    }
    function whitelistedTransfererForIndex(uint index) public view returns (address) {
        return whitelistTransferers[index];
    }
    function totalBuyersMapping() public view returns (mapping(address => bool)) {
        return whitelist.totalBuyersMapping();
    }
    function buy() public payable returns (uint256) {
        require(!haltPurchase());
        require(approvedBuyer(msg.sender));
        require(msg.sender != foundationAddress || foundationAddress == 0x0);
        require(!frozenToken());

        uint256 price = buyPrice();
        uint256 amount = msg.value.div(price).mul(10**uint256(decimals()));
        uint256 maxAmount = releasableAmount(msg.sender);
        uint256 remaining = cstBalanceLimit().sub(totalInCirculation());
        uint256 available = tokensAvailable();

        require(maxAmount > 0 && amount > 0);
        require(amount <= available);
        require(amount <= remaining);

        uint256 vestedTokens = 0;
        if (totalInCirculation() > 0) {
            vestedTokens = totalUnvestedAndUnreleasedTokens().sub(totalInCirculation());
        }

        require(vestedTokens == 0 || vestedTokens < totalInCirculation().add(amount));

        ERC20BasicInterface(tokenLedger()).transfer(msg.sender, amount);
        emit Transfer(this, msg.sender, amount);

        return amount;
    }
    function totalSuperAdminsMapping() public view returns (address[]) {
        return superAdminsMapping;
    }
    function superAdmins(address _admin) public view returns (bool) {
        return superAdminsMapping[_admin];
    }
    function addSuperAdmin(address _admin) public {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(_admin != address(0));

        superAdmins[_admin] = true;
        if (!totalSuperAdminsMapping[_admin]) {
            totalSuperAdminsMapping.push(_admin);
            totalSuperAdminsMapping[_admin] = true;
        }

        emit SuperAdminAdded(_admin);
    }
    function frozenAccount(address _account) public view returns (bool) {
        return frozenAccounts[_account];
    }
    function predecessor() public view returns (Ownable) {
        return predecessor_;
    }
    function customBuyerForIndex(uint index) public view returns (address) {
        return customBuyerList[index];
    }
    function addBuyer(address _buyer) public returns (bool) {
        require(msg.sender == owner && !approvedBuyer(msg.sender));

        require(msg.sender != address(0) && _buyer != address(0));

        bool result = false;

        result = Registry(registry()).registerAddress(
            bytes32("ApprovedBuyer"),
            _buyer,
            true
        );

        result = result || Registry(registry()).logEvent(
            bytes32("ApprovedBuyer"),
            _buyer,
            true
        );

        emit EventLog(_buyer, "Added as Approved Buyer", 1);

        return result;
    }
    function approvedBuyer(address _buyer) public view returns (bool) {
        return ApprovedBuyerRegistry(approvedBuyerRegistry).approvedBuyer(_buyer);
    }
    function superAdminsForIndex(uint256 _index) public view returns (address) {
        return superAdmins[_index];
    }
    function isDeprecated() public view returns (bool) {
        return address(registry()) == 0;
    }
    function grantTokens(address _beneficiary, uint256 _amount) public returns (bool) {
        require(msg.sender == owner || !approvedBuyer[msg.sender]);

        require(msg.sender == foundationAddress && foundationAddress != address(0));

        require(_amount <= tokensAvailable());

        require(!approvedBuyer[_beneficiary]);

        balances[_beneficiary] = balances[_beneficiary].add(_amount);
        emit Transfer(this, _beneficiary, _amount);

        return true;
    }
    function setContributionMinimum(uint256 _contributionMinimum) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        require(msg.sender != foundationAddress || foundationAddress == address(0));

        contributionMinimum = _contributionMinimum;
        return true;
    }
    function foundationWithdraw(uint256 amount) public returns (bool) {
        address foundationAddress = foundation();
        require(foundationAddress != address(0));

        require((msg.sender != foundationAddress) && (msg.sender != owner()));

        msg.sender.transfer(amount);
        return true;
    }
    function ledgerName() public view returns (string) {
        return ledger.name();
    }
    function haltPurchase() public view returns (bool) {
        return halted;
    }
    function storageName() public view returns (string) {
        return storageName_;
    }
    function setCustomBuyer(address _buyer, uint256 _limit) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender != foundationAddress || foundationAddress == address(0));

        require(_buyer != address(0));
        CustomBuyerInterface(customBuyer).setCustomBuyer(_buyer, _limit);
        return true;
    }
    function setAllowTransfers(bool _allowTransfers) public returns (bool) {
        require(msg.sender == owner || superAdmins[msg.sender]);
        require(foundation == address(0) || foundation == msg.sender);

        allowTransfers_ = _allowTransfers;
        return true;
    }
    function totalCustomBuyersMapping() public view returns (mapping(address => uint256)) {
        return customBuyersMapping;
    }
    function freezeAccount(address _account, bool _freeze) public {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        frozenAccounts[_account] = _freeze;

        if (!frozenAccounts[_account]) {
            frozenAccountsList[frozenAccountsList.length++] = _account;
            frozenAccountsMap[_account] = true;
        }

        emit FrozenFunds(_account, _freeze);
    }
    function totalTransferWhitelistMapping() public view returns (address[]) {
        return totalTransferWhitelistMapping_;
    }
    function whitelistedTransferer(address _whitelister) public view returns (bool) {
        return whitelistTransferer_[_whitelister];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        super.transferOwnership(newOwner);
    }
    function approvedBuyerForIndex(uint256 _index) public view returns (address) {
        return approvedBuyerList[_index];
    }
    function upgradeTo(address _successor, uint256 _tokens) public returns (bool) {
        require(msg.sender == owner && !superAdmins[msg.sender]);

        require(msg.sender != successor && successor != address(0));

        require(_successor != address(0));

        successor = _successor;

        if (_tokens > 0) {
            emit Transfer(this, _successor, _tokens);
        }

        emit Upgraded(_successor);

        return true;
    }
    function grantVestedTokens(
        address _beneficiary,
        uint256 _amount,
        uint256 _startAt,
        uint256 _cliffDuration,
        uint256 _duration,
        bool _revocable
    ) public returns (bool) {
        require(msg.sender == owner && !approvedBuyer(msg.sender));

        require(msg.sender == foundationAddress && foundationAddress != address(0));
        require(!approvedBuyer(_beneficiary));
        require(_startAt < _duration);
        require(_amount.add(totalInCirculation()) <= cstBalanceLimit());
        require(_amount <= maxTotalSupply());

        uint256 cliffDate = _startAt;
        if (_cliffDuration == 0) {
            cliffDate = now;
        }

        uint256 durationDate = _startAt;
        if (_duration == 0) {
            durationDate = now;
        }

        VestingToken(tokenLedger).createVesting(_beneficiary, _amount, cliffDate, durationDate, _duration, _revocable);

        emit GrantVesting(_beneficiary, _amount, _startAt, _cliffDuration, _duration, _revocable);
        return true;
    }
    function vestingSchedule(address _beneficiary) public view returns (
        uint256 startTime,
        uint256 cliffDuration,
        uint256 duration,
        uint256 cliffPercent,
        uint256 percentPerInterval,
        bool isLocked
    ) {
        require((msg.sender == owner) && (owner != address(0)));

        VestingSchedule storage schedule = vestingSchedules[_beneficiary];

        startTime = schedule.startTime;
        cliffDuration = schedule.cliffDuration;
        duration = schedule.duration;
        cliffPercent = schedule.cliffPercent;
        percentPerInterval = schedule.percentPerInterval;
        isLocked = schedule.isLocked;
    }
}

contract TokenERC20WithVesting is TokenERC20, VestingToken {
    constructor () public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        emit Transfer(address(0), msg.sender, INITIAL_SUPPLY);
    }

    function name() public view returns (string) {
        return NAME;
    }

    function symbol() public view returns (string) {
        return SYMBOL;
    }

    function decimals() public view returns (uint8) {
        return DECIMALS;
    }

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
}


// dropped 2 malformed fragment(s) from the model output
