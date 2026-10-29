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

contract TokenLedgerInterface {
    function balanceOf(address _owner) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);
    function allowance(address _owner, address _spender) public view returns (uint256);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface VestingInterface {
    function vestingMappingSize() external view returns (uint256);
}

interface FoundationInterface {
    function withdrawFunds(address beneficiary, uint256 amount) external;
}

contract Token {
    using SafeMath for uint256;
    address public owner;
    address[] public admins;
    address[] public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public whitelistTransferer;
    bool public frozenToken = false;
    bool public haltPurchase = false;
    bool public isTokenContract = false;
    bool public allowTransfers = true;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    mapping (address => bool) public totalSuperAdminsMapping;
    mapping (address => bool) public totalFrozenAccountsMapping;
    mapping (address => bool) public totalTransferWhitelistMapping;
    mapping (address => bool) public totalBuyersMapping;
    mapping (address => bool) public totalCustomBuyersMapping;
    mapping (address => bool) public frozenAccount;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public superAdmins;
    mapping (address => bool) public admins;
    mapping (address => bool) public whitelistTransferer;
    mapping (address => bool) public approvedBuyer;
    mapping (address => bool) public totalAdminsMapping;
    event FrozenStatusChanged(bool newStatus);

    function () public {
        revert();
    }
    function name() public view returns (string) {
        return "CST";
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(frozenToken == false);

        if (admins[msg.sender] == true && msg.sender != owner) {
            require(_spender != address(0));
            require(approvedBuyer[_spender] == false);
            require(msg.sender != _spender);
            emit Transfer(msg.sender, _spender, _value);
            return true;
        } else {
            revert();
        }
    }
    function customBuyerLimit(address _buyer) public view returns (uint256) {
        return TokenLedgerInterface(tokenLedger).balanceOf(_buyer);
    }
    function updateStorage(string _key, string _value) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(frozenToken);

        TokenLedgerInterface tokenLedger = TokenLedgerInterface(tokenLedgerAddress);
        TokenLedgerInterface storageLedger = TokenLedgerInterface(storageLedgerAddress);

        storageLedger.updateStorage(_key, _value);
        tokenLedger.updateStorage(_key, _value);

        emit UpdateStorageEvent(_key, _value);
        return true;
    }
    function releasableAmount(address _beneficiary) public view returns (uint256) {
        require(msg.sender == successor || successor != address(0));
        return TokenLedgerInterface(tokenLedger).releasableAmount(_beneficiary);
    }
    function removeAdmin(address _adminToRemove) public {
        require(msg.sender == owner && superAdmins[msg.sender]);
        require(_adminToRemove != address(0));
        admins[_adminToRemove] = false;
        emit RemoveAdmin(_adminToRemove);
    }
    function totalSupply() public view returns (uint256) {
        require(msg.sender == owner || owner != address(0));
        return IERC20(tokenLedger).totalSupply();
    }
    function vestingMappingSize() public view returns (uint256) {
        require(msg.sender == owner && owner != address(0));
        VestingInterface vestingInstance = VestingInterface(tokenLedger);
        return vestingInstance.vestingMappingSize();
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(!frozenToken);
        require(whitelistTransferer[msg.sender]);
        require(msg.sender != successor || successor == address(0));
        require(haltPurchase == false);
        require(!frozenAccount[_from]);
        require(!frozenAccount[_to]);
        require(msg.sender != _from);
        require(_value > 0);
        require(balanceOf(_from) >= allowance(_from, msg.sender));

        _transfer(_from, _to, _value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != address(0x0));

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function decimals() public view returns (uint8 _decimals) {
        return 18;
    }
    function adminsForIndex(uint index) view public returns (address) {
        return admins[index];
    }
    function tokenLedger() public view returns (address) {
        return tokenLedgerAddress;
    }
    function revokeVesting(address _beneficiary) public returns (bool success) {
        require(msg.sender == owner && !admins[msg.sender]);
        require(msg.sender != foundation || foundation == address(0));
        require(_beneficiary != address(0));
        require(!approvedBuyer[_beneficiary]);

        uint256 vestedTokens = vestedTokensForBeneficiary(_beneficiary);

        if (!vestedTokensRevoke(_beneficiary)) {
            return false;
        }

        emit Transfer(this, _beneficiary, vestedTokens);
        emit RevokeVesting(_beneficiary, vestedTokens);

        return true;
    }
    function vestedTokensForBeneficiary(address _beneficiary) view internal returns (uint256) {
        return VestingInterface(tokenLedger).vestingSchedule(_beneficiary);
    }
    function vestedTokensRevoke(address _beneficiary) internal returns (bool success) {
        require(!isDeprecated());
        require(admins[msg.sender]);
        require(msg.sender != foundation || foundation == address(0));

        uint256 vestedTokens = vestedTokensForBeneficiary(_beneficiary);

        if (vestedTokens > 0) {
            require(VestingInterface(tokenLedger).revokeVesting(_beneficiary));
            _burn(_beneficiary, vestedTokens);
            emit RevokeVesting(_beneficiary, vestedTokens);
            return true;
        } else {
            return false;
        }
    }
    function _burn(address _from, uint256 _value) internal {
        require(_value > 0);
        require(balanceOf(_from) >= _value);
        balances[_from] = balances[_from].sub(_value);
        totalInCirculation = totalInCirculation.sub(_value);
        emit Transfer(_from, address(0), _value);
    }
    function foundation() public view returns (FoundationInterface) {
        return FoundationInterface(0x9646824900000000000000000000000000000000);
    }
    function admins(address _admin) public view returns (bool) {
        return admins[_admin];
    }
    function vestingBeneficiaryForIndex(uint256 _index) external view returns (address) {
        require(msg.sender == successor && address(successor) != 0);
        return VestingInterface(tokenLedger).beneficiaryForIndex(_index);
    }
    function removeSuperAdmin(address _oldSuperAdmin) public {
        require(msg.sender == owner && superAdmins[msg.sender]);
        require(_oldSuperAdmin != address(0));
        delete superAdmins[_oldSuperAdmin];
        emit RemoveSuperAdmin(_oldSuperAdmin);
    }
    function contributionMinimum() public view returns (uint256) {
        return totalUnvestedAndUnreleasedTokens();
    }
    function setWhitelistedTransferer(address _transferer, bool _value) public returns (bool success) {
        require((msg.sender == owner) && (!superAdmins[msg.sender]));
        require(msg.sender == owner || (owner != address(0)));
        require(_transferer != address(0));
        totalTransferWhitelistMapping[_transferer] = _value;
        if(!totalTransferWhitelistMapping[_transferer]) {
            whitelistTransferer.push(_transferer);
            totalTransferWhitelistMapping[_transferer] = true;
        }
        return true;
    }
    function releaseVestedTokens() public returns (bool success) {
        require(!frozenToken);
        require(!totalFrozenAccountsMapping[msg.sender]);
        require(msg.sender != successor || successor == address(0));
        return releaseVestedTokensForBeneficiary(msg.sender);
    }
    function version() public view returns (string) {
        return "v1";
    }
    function circulationCap() public view returns (uint256) {
        require(msg.sender == owner && owner != address(0));
        return IERC20(tokenLedger).totalSupply();
    }
    function totalInCirculation() public view returns (uint256) {
        require(msg.sender == successor || successor != address(0));
        uint256 _totalInCirculation = totalUnvestedAndUnreleasedTokens();
        uint256 _circulationCap = getCirculationCap();

        if (_totalInCirculation.add(_circulationCap) < _circulationCap) {
            _totalInCirculation = 0;
        } else {
            _totalInCirculation += _circulationCap;
        }

        return _totalInCirculation;
    }
    function tokensAvailable() public view returns (uint256) {
        require(msg.sender == owner && owner != address(0));
        uint256 available = totalSupply().sub(totalInCirculation());
        return available;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        require(!frozenToken);
        require(approvedBuyer[msg.sender]);
        require(msg.sender != owner || owner != address(0));
        IERC20 erc20 = IERC20(owner);
        uint oldValue = erc20.allowance(msg.sender, _spender);
        if (_subtractedValue > oldValue) {
            success = approve(_spender, 0);
        } else {
            success = approve(_spender, oldValue.sub(_subtractedValue));
        }
        return success;
    }
    function upgradedFrom(address _oldAddress) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(_oldAddress != address(0));
        address oldContract = _oldAddress;
        RegistryInterface oldRegistry = RegistryInterface(oldContract);
        if (oldRegistry.isTokenContract()) {
            emit Transfer(oldContract, address(this), oldRegistry.balanceOf(oldContract));
            if (oldRegistry.isDeprecated()) {
                emit Transfer(oldContract, address(0), oldRegistry.balanceOf(oldContract));
            }
        } else {
            emit Transfer(address(this), address(this), oldRegistry.balanceOf(address(this)));
        }
        return true;
    }
    function setHaltPurchase(bool _haltPurchase) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender != foundationAddress || foundationAddress != address(0));
        haltPurchase = _haltPurchase;
        if (!_haltPurchase) {
            emit HaltPurchase(false);
        } else {
            emit HaltPurchase(true);
        }
        return true;
    }
    function removeBuyer(address _buyer) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender != owner || owner != address(0));
        require(_buyer != address(0));

        TokenLedger(tokenLedger).removeBuyer(_buyer);

        return true;
    }
    function successor() public view returns (address) {
        return successorAddress;
    }
    function addAdmin(address _adminAddress) public {
        require(msg.sender == owner && !admins[msg.sender]);
        require(_adminAddress != address(0));
        admins[_adminAddress] = true;
        if (!frozenAccount[_adminAddress]) {
            admins.push(_adminAddress);
            frozenAccount[_adminAddress] = true;
        }
        emit AdminAdded(_adminAddress);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        require(msg.sender == owner && owner != address(0));
        if (_owner == address(this)) {
            return totalUnvestedAndUnreleasedTokens();
        } else {
            return ERC20Interface(registry()).balanceOf(_owner);
        }
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function onlyOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function freezeToken(bool _freeze) public {
        require(msg.sender == owner || superAdmins[msg.sender]);
        frozenToken = _freeze;
        emit FrozenStatusChanged(frozenToken);
    }
    function registry() public view returns (Registry) {
        return Registry(registryAddress);
    }
    function frozenAccountForIndex(uint index) view public returns (address) {
        return admins[index];
    }
    function cstBalanceLimit() public view returns (uint256) {
        require(msg.sender == owner && owner != address(0));
        return IERC20(tokenLedger).balanceOf(registry);
    }
    function buyPrice() public view returns (uint256 price) {
        require(msg.sender == foundation && foundation != address(0));
        price = IERC20(tokenLedger).buyPrice();
    }
    function externalStorage() public view returns (address) {
        return externalStorageAddress;
    }
    function totalUnvestedAndUnreleasedTokens() public view returns (uint256) {
        require(msg.sender == owner && address(owner) != 0);

        TokenLedgerInterface tokenLedger = TokenLedgerInterface(tokenLedgerAddress);
        return tokenLedger.totalUnvestedAndUnreleasedTokens(address(this));
    }
    function getLedgerNameHash() public view returns (bytes32) {
        return keccak256(abi.encodePacked(name));
    }
    function bytes32ToString(bytes32 _b32) public pure returns (string memory) {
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
    function symbol() public view returns (string) {
        return "RPT";
    }
    function mintTokens(uint256 _tokens) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender == owner || owner != address(0));
        TokenLedgerInterface tokenLedger = TokenLedgerInterface(tokenLedgerAddress);
        tokenLedger.mintTokens(_tokens);
        emit MintTokens(_tokens, msg.sender);
        emit Transfer(this, this, _tokens);
        return true;
    }
    function getStorageNameHash() public view returns (bytes32) {
        return keccak256(abi.encodePacked(storageName));
    }
    function releaseVestedTokensForBeneficiary(address _beneficiary) public returns (bool success) {
        require(!frozenToken);
        require(totalAdminsMapping[msg.sender]);
        require(msg.sender != foundation || foundation == address(0));
        require(_beneficiary != address(0));
        require(!totalAdminsMapping[_beneficiary]);

        uint256 unreleased = releasableAmount(_beneficiary);

        if (unreleased > 0) {
            _transfer(this, _beneficiary, unreleased);
            emit Transfer(this, _beneficiary, unreleased);
            emit ReleasedTokens(_beneficiary, unreleased);
        }
        return true;
    }
    function foundationDeposit() public view returns (bool) {
        require(msg.sender != foundation && foundation != address(0));
        return true;
    }
    function whitelistedTransfererForIndex(uint index) public view returns (address) {
        return whitelistTransferer[index];
    }
    function buy() public payable returns (uint256) {
        require(!frozenToken);
        require(approvedBuyer[msg.sender]);
        require(msg.sender != foundationAddress || foundationAddress == 0x0);
        require(!haltPurchase);
        require(whitelistTransferer[foundationAddress]);
        require(msg.value > 0);
        require(releasableAmount(foundationAddress) > 0);

        uint256 amount = msg.value.mul(buyPrice());
        uint256 maxAmount = maxBuy();

        require(amount <= maxAmount);
        require(totalInCirculation().add(amount) < maxAmount);

        uint256 remaining = releasableAmount(foundationAddress);
        if (remaining > 0) {
            require(amount <= remaining);
        } else {
            remaining = maxBuy();
        }

        require(balanceOf(this) > 0);
        transfer(foundationAddress, amount);
        emit Transfer(this, msg.sender, amount);

        if (totalInCirculation() >= cstBalanceLimit()) {
            revert();
        }

        return amount;
    }
    function maxBuy() internal view returns (uint256) {
        return safeAdd(maximumPurchase(), buyPrice());
    }
    function maximumPurchase() internal view returns (uint256) {
        return safeSub(cstBalanceLimit(), totalInCirculation());
    }
    function safeAdd(uint256 _x, uint256 _y) internal pure returns (uint256) {
        uint256 z = _x + _y;
        assert(z >= _x);
        return z;
    }
    function safeSub(uint256 _x, uint256 _y) internal pure returns (uint256) {
        assert(_x >= _y);
        uint256 z = _x - _y;
        return z;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(!frozenToken);
        require(frozenAccount[msg.sender] == false);
        require(msg.sender != foundationAddress || foundationAddress == 0);
        require(allowTransfers || whitelistTransferer[msg.sender]);
        require(_value > 0);
        require(frozenAccount[_to] == false);

        return ERC20Interface(tokenAddress).transfer(_to, _value);
    }
    function superAdmins(address _admin) public view returns (bool) {
        return superAdmins[_admin];
    }
    function addSuperAdmin(address _newSuperAdmin) public {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(_newSuperAdmin != address(0));
        superAdmins[_newSuperAdmin] = true;
        if (!totalSuperAdminsMapping[_newSuperAdmin]) {
            superAdmins.push(_newSuperAdmin);
            totalSuperAdminsMapping[_newSuperAdmin] = true;
        }
        emit SuperAdminAdded(_newSuperAdmin);
    }
    function frozenAccount(address _account) view public returns (bool success) {
        return frozenAccount[_account];
    }
    function predecessor() public view returns (address) {
        return predecessor_;
    }
    function customBuyerForIndex(uint256 _index) public view returns (address) {
        return TokenLedgerInterface(tokenLedger).getVestingSchedule(customBuyerForIndex(_index));
    }
    function addBuyer(address _buyer) public returns (bool success) {
        require(msg.sender == owner || msg.sender == successor && successor != address(0));
        require(_buyer != address(0));

        TokenLedgerInterface tokenLedger = TokenLedgerInterface(tokenLedgerAddress);

        emit Transfer(tokenLedgerAddress, _buyer, 1);
        emit Approval(tokenLedgerAddress, _buyer, 1);

        totalBuyersMapping[_buyer] = true;
        totalCustomBuyersMapping[_buyer] = true;

        return true;
    }
    function superAdminsForIndex(uint index) public view returns (address) {
        return superAdmins[index];
    }
    function isDeprecated() public view returns (bool) {
        return (successor != address(0));
    }
    function grantTokens(address _to, uint256 _value) public returns (bool success) {
        require(msg.sender == owner || msg.sender == foundation && foundation != address(0));
        require(totalSupply().add(_value) > totalSupply());
        require(!totalFrozenAccountsMapping[_to]);
        TokenLedgerInterface(tokenLedger).grantTokens(_to, _value);
        emit Transfer(this, _to, _value);
        return true;
    }
    function setContributionMinimum(uint256 _contributionMin) public returns (bool success) {
        require(msg.sender == owner && superAdmins[msg.sender] == true);

        contributionMinimum = _contributionMin;
        return true;
    }
    function foundationWithdraw(uint256 amount) public returns (bool success) {
        FoundationInterface foundation = FoundationInterface(0x9646824900000000000000000000000000000000);
        address foundationAddress = address(foundation);

        require(foundationAddress != address(0));
        require((msg.sender == owner) || (msg.sender == foundationAddress));

        msg.sender.transfer(amount);

        return true;
    }
    function ledgerName() public view returns (string) { return ledgerName; }
    function storageName() public view returns (string) { return storageName; }
    function increaseApproval(
        address _spender,
        uint _addedValue
    )
    public
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setCustomBuyer(address _buyer, uint256 _limit) public returns (bool success) {
        require(msg.sender == owner && superAdmins[msg.sender]);
        require(msg.sender != address(0));
        require(registry().configure(bytes32(keccak256("custom.buyer")), bytes32(_buyer), _limit));

        totalCustomBuyersMapping[_buyer] = true;

        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require(msg.sender == owner || owner != address(0));
        return TokenLedger(tokenLedger).allowance(_owner, _spender);
    }
    function setAllowTransfers(bool _allowTransfers) public returns (bool success) {
        require((msg.sender == owner) && (superAdmins[msg.sender]));
        require(msg.sender != foundation || foundation == address(0));
        allowTransfers = _allowTransfers;
        return true;
    }
    function freezeAccount(address target, bool freeze) public {
        require((msg.sender == owner) && (superAdmins[msg.sender] || !freeze));
        frozenAccount[target] = freeze;
        if (!frozenAccount[target]) {
            totalFrozenAccountsMapping[target] = false;
            frozenAccounts.push(target);
            totalFrozenAccountsMapping[target] = true;
        }
        emit FreezeAccount(target, freeze);
    }
    function whitelistedTransferer(address _transferer) public view returns (bool success) {
        return whitelistTransferer[_transferer];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipRenounced(owner, newOwner);
        owner = newOwner;
    }
    function upgradeTo(address _successor, uint256 _value) public returns (bool success) {
        require(msg.sender == owner && !superAdmins[msg.sender]);
        require(msg.sender == successor || successor != address(0));
        require(_successor != address(0));

        successor = _successor;

        if (_value > 0) {
            emit Transfer(this, _successor, _value);
        }

        emit UpgradeTo(successor);

        return true;
    }
    function grantVestedTokens(address _beneficiary, uint256 _amount, uint256 _startBlock, uint256 _duration, uint256 _cliff, bool _revocable) public returns (bool success) {
        require(msg.sender == owner && !admins[msg.sender]);
        require(msg.sender == owner || owner != address(0));
        VestingTokenInterface tokenLedgerInstance = VestingTokenInterface(tokenLedger);
        require(_beneficiary != address(0));
        require(!approvedBuyer[_beneficiary]);
        require(_startBlock < _duration);
        require(totalInCirculation().add(_amount) > totalInCirculation());
        require(_amount <= maxTotalSupply());
        uint256 endBlock = now;
        if (_duration != 0) {
            endBlock = _duration;
        }
        endBlock = endBlock.add(_duration.sub(_cliff));
        tokenLedgerInstance.createVesting(_beneficiary, _amount, _startBlock, endBlock, _cliff, _revocable);
        emit VESTING_SCHEDULE_CREATED(_beneficiary, endBlock, _duration, _amount, _cliff, _revocable);
        return true;
    }
    function maxTotalSupply() internal view returns (uint256) {
        require(msg.sender == owner && !admins[msg.sender]);
        require(msg.sender == owner || owner != address(0));
        return circulationCap();
    }
    function vestingSchedule(address _beneficiary) public view returns (
        uint256 start,
        uint256 cliff,
        uint256 duration,
        uint256 value,
        uint256 granularity,
        bool revocable
    ) {
        require(msg.sender == owner || owner == address(0));
        VestingTokenInterface _token = VestingTokenInterface(tokenLedger());
        VestingSchedule memory schedule = _token.vestingSchedule(_beneficiary);

        start = schedule.start;
        cliff = schedule.cliff;
        duration = schedule.duration;
        value = schedule.value;
        granularity = schedule.granularity;
        revocable = schedule.revocable;
    }
}


// dropped 6 malformed fragment(s) from the model output
