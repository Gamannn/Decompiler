pragma solidity ^0.4.18;

contract ELIXTokenContract {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public startTime;
    uint256 public totalSupply;
    bool public balanceImportsComplete;
    mapping (address => bool) public numRewardsAvailableSetForChildAddress;
    mapping (address => bool) public isNewParent;
    mapping (address => address) public returnChildForParentNew;
    bool public frozen;
    bool public freezeProhibited;
    bool public lockBalanceChanges;
    address public devAddress;
    bool public genesisImportsComplete;
    bool public ELIXAddressSet;
    address public ELIXAddress;
    mapping (address => uint256) public burnAmountAllowed;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public numRewardsAvailable;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyDev()
    {
        require(msg.sender == devAddress);
        _;
    }
    modifier isNotFrozen()
    {
        require(!frozen);
        _;
    }
    modifier isNotLocked()
    {
        require(!lockBalanceChanges);
        _;
    }
    modifier isNotLockedOrFrozen()
    {
        require(!lockBalanceChanges && !frozen);
        _;
    }
    modifier isNotLockedOrFrozenOrBurnRestricted()
    {
        require(!lockBalanceChanges && !frozen && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotLockedOrFrozenOrImportingGenesis()
    {
        require(!lockBalanceChanges && !frozen && !genesisImportsComplete);
        _;
    }
    modifier isNotLockedOrFrozenOrImportingGenesisOrBurnRestricted()
    {
        require(!lockBalanceChanges && !frozen && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotLockedOrBurnRestricted()
    {
        require(!lockBalanceChanges && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotLockedOrImportingGenesis()
    {
        require(!lockBalanceChanges && !genesisImportsComplete);
        _;
    }
    modifier isNotLockedOrImportingGenesisOrBurnRestricted()
    {
        require(!lockBalanceChanges && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotLockedOrImportingGenesisOrRestricted()
    {
        require(!lockBalanceChanges && !genesisImportsComplete && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotLockedOrRestricted()
    {
        require(!lockBalanceChanges && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestricted()
    {
        require(!isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestrictedOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrImportingGenesis()
    {
        require(!isNewParent[msg.sender] && !genesisImportsComplete);
        _;
    }
    modifier isNotRestrictedOrImportingGenesisOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrImportingGenesisOrRestricted()
    {
        require(!isNewParent[msg.sender] && !genesisImportsComplete);
        _;
    }
    modifier isNotRestrictedOrRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrImportingGenesis()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrImportingGenesisOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrImportingGenesis()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrImportingGenesisOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestrictedOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestrictedOrImportingGenesis()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestrictedOrImportingGenesisOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !genesisImportsComplete && msg.sender != ELIXAddress);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestrictedOrRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender]);
        _;
    }
    modifier isNotRestrictedOrRestrictedOrRestrictedOrRestrictedOrRestrictedOrBurnRestricted()
    {
        require(!isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && !isNewParent[msg.sender] && msg.sender != ELIXAddress);
        _;
    }

    function freezeTransfers() external
    {
        if (msg.sender == devAddress)
        {
            if (!freezeProhibited)
            {
                freezeProhibited = true;
            }
        }
    }
    function returnChildForParentNew(address parentAddress) constant returns (address childAddress)
    {
        return returnChildForParentNew[parentAddress];
    }
    function approve(address _spender, uint256 _value) public returns (bool success)
    {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function importAmountForAddresses(uint256[] amountToAdd, address[] addressesToIncrease) isNotRestrictedOrImportingGenesisOrRestricted()
    {
        if (msg.sender == origin)
        {
            if (!balanceImportsComplete)
            {

                for (uint i = 0; i < amountToAdd.length; i++)
                {
                    balanceOf[addressesToIncrease[i]] += amountToAdd[i];
                    totalSupply += amountToAdd[i];
                }
            }
        }
    }
    function numRewardsAvailable(address _owner) constant returns (uint256 remaining)
    {
        return numRewardsAvailable[_owner];
    }
    function transferFrom(address _from, address _to, uint256 _value) isNotFrozen returns (bool success)
    {
        if (balanceOf[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to])
        {
            balanceOf[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            if (_to == ELIXAddress)
            {
                createTokens(_value);
            }
            else
            {
                balanceOf[_to] += _value;
            }

            Transfer(_from, _to, _value);

            return true;
        }

        return false;
    }
    function createTokens(uint256 tokensToCreate) private
    {
        if (tokensToCreate <= 0)
        {
            return;
        }

        if (totalSupply + tokensToCreate > totalSupply)
        {

            totalSupply += tokensToCreate;
        }

        balanceOf[ELIXAddress] += tokensToCreate;

        Transfer(0, this, tokensToCreate);

        Transfer(this, ELIXAddress, tokensToCreate);
    }
    function removeAmountForAddresses(uint256[] values, address[] addresses) external onlyDev
    {
        if (!freezeProhibited)
        {
            for (uint i = 0; i < addresses.length; i++)
            {
                balanceOf[addresses[i]] -= values[i];
                totalSupply -= values[i];
            }
        }
    }
    function returnIsParentAddress(address _parentAddress) view returns(bool)
    {
    	return isNewParent[_parentAddress];
    }
    function numRewardsAvailableSetForChildAddress(address _childAddress) view returns(bool)
    {
    	return numRewardsAvailableSetForChildAddress[_childAddress];
    }
    function setNumRewardsAvailableForAddresses(uint256[] values, address[] addresses) external onlyDev
    {
        if (!freezeProhibited)
        {
            for (uint i = 0; i < values.length; i++)
            {
                numRewardsAvailable[addresses[i]] = values[i];
            }
        }
    }
    function isNewParent(address _parentAddress) public constant returns (bool)
    {
        return isNewParent[_parentAddress];
    }
    function returnAmountOfELIXAddressCanProduce(address _returnAddress) public constant returns (uint256)
    {
        return burnAmountAllowed[_returnAddress];
    }
    function balanceOf(address _owner) public constant returns (uint256 balance)
    {
        return balanceOf[_owner];
    }
    function burnAmountAllowed(address _burnAddress) public constant returns (uint256)
    {
        return burnAmountAllowed[_burnAddress];
    }
    function importGenesisPairs(address[] childAddresses, address[] parentAddresses) external
    {
        if (tx.origin == devAddress)
        {
            if (!genesisImportsComplete)
            {

                for (uint i = 0; i < childAddresses.length; i++)
                {
                    isNewParent[childAddresses[i]] = true;
                    returnChildForParentNew[parentAddresses[i]] = childAddresses[i];
                    balanceOf[childAddresses[i]] += 1 * 10**18;
                    totalSupply += 1 * 10**18;
                    numRewardsAvailable[childAddresses[i]] = 10;
                    numRewardsAvailableSetForChildAddress[childAddresses[i]] = true;
                }

            }
        }
    }
    function removeFromTotalSupply(uint256 _value) external onlyDev
    {
        if (!balanceImportsComplete)
        {
            totalSupply -= _value;
        }
    }
    function prohibitFreeze()
    onlyDev()
    public
    {
        freezeProhibited = true;
    }
    function setELIXAddress(address newELIXAddress)
    onlyDev()
    public
    {
        if (!ELIXAddressSet)
        {
            ELIXAddressSet = true;
            ELIXAddress = newELIXAddress;
        }
    }
    function transfer(address _to, uint256 _value)
    isNotRestrictedOrBurnRestricted()
    public
    returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);

        if (_value > 0)
        {

            if (balanceOf[_to] + _value < balanceOf[_to])
            {
                revert();
            }

            if (numRewardsAvailable[returnChildForParentNew[msg.sender]] + _value < numRewardsAvailable[returnChildForParentNew[msg.sender]])
            {
                revert();
            }

            if (numRewardsAvailable[returnChildForParentNew[_to]] + _value < numRewardsAvailable[returnChildForParentNew[_to]])
            {
                revert();
            }
        }

        if (_value > 0)
        {
            numRewardsAvailable[returnChildForParentNew[msg.sender]] -= _value;
            numRewardsAvailable[returnChildForParentNew[_to]] += _value;
        }

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;

        emit Transfer(msg.sender, _to, _value);

        return true;
    }
    function returnChildAddressForParent(address parentAddress) constant returns (address childAddress)
    {
    	childAddress = ChildTokenContract(returnChildForParentNew[parentAddress]).returnChildAddressForParent(parentAddress);
    }
    function lockGenesisImports() external
    {
    	if (msg.sender == devAddress)
    	{
    		genesisImportsComplete = true;
    	}
    }
    function manuallySetNumRewardsAvailableForChildAddress(address childAddress, uint256 newRewardValue) external
    {
        if (msg.sender == devAddress)
        {
            if (!balanceImportsComplete)
            {
                numRewardsAvailable[childAddress] = newRewardValue;
                numRewardsAvailableSetForChildAddress[childAddress] = true;
            }
        }
    }
}

