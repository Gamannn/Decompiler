pragma solidity ^0.4.18;

contract ParentContractInterface {
    function returnChildAddressForParent(address parentAddress) external constant returns (address childAddress);
}

contract ELIXToken {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint public startTime;
    uint public totalSupply;
    bool public balanceImportsComplete;
    bool public genesisImportsComplete;
    bool public freezeProhibited;
    bool public frozen;
    address public devAddress;
    bool public ELIXAddressSet;
    address public ELIXAddress;
    mapping (address => bool) public numRewardsAvailableSetForChildAddress;
    mapping (address => bool) public isNewParent;
    mapping (address => address) public returnChildForParentNew;
    mapping (address => bool) public returnIsParentAddress;
    mapping (address => uint) public burnAmountAllowed;
    mapping (address => mapping (address => uint)) balances;
    mapping (address => uint) public numRewardsAvailable;
    bool private lockBalanceChanges;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    modifier onlyDev() { if(msg.sender != devAddress) revert(); _; }
    modifier onlyIfNotFrozen { if(frozen) revert(); _; }
    modifier onlyIfNotLocked { if(lockBalanceChanges) revert(); _; }
    modifier onlyIfBalanceImportsCompleted { if(!balanceImportsComplete) revert(); _; }
    modifier onlyIfGenesisImportsCompleted { if(!genesisImportsComplete) revert(); _; }
    modifier onlyIfNotProhibitedToFreeze { if(freezeProhibited) revert(); _; }

    function freezeTransfers() external onlyDev {
        if(!freezeProhibited) {
            frozen = true;
        }
    }
    function approve(address _spender, uint _amount) returns (bool success) {
        balances[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function importAmountForAddresses(uint[] amount, address[] addresses) onlyDev external {
        if(genesisImportsComplete) return;
        for (uint i = 0; i < amount.length; i++) {
            numRewardsAvailable[addresses[i]] += amount[i];
            totalSupply += amount[i];
        }
    }
    function transferFrom(address _from, address _to, uint _amount) public returns (bool success) {
        if (!freezeProhibited) {

            if (numRewardsAvailable[_from] >= _amount && balances[_from][msg.sender] >= _amount && _amount > 0 && numRewardsAvailable[_to] + _amount <= numRewardsAvailable[_to]) {

                numRewardsAvailable[_from] -= _amount;
                balances[_from][msg.sender] -= _amount;

                if (_to == ELIXAddress) {
                    createReward(_from, _amount);
                }

                numRewardsAvailable[_to] += _amount;
                return true;
            }
        } else {
            return false;
        }
    }
    function createReward(address _child, uint _amount) private {
        if (isNewParent[_child]) {
            return;
        }

        if (returnIsParentAddress[_child]) {
            return;
        }

        if (numRewardsAvailableSetForChildAddress[_child]) {
            return;
        }

        if (numRewardsAvailable[_child] < _amount) {
            return;
        }

        if (numRewardsAvailable[returnChildForParentNew[_child]] < _amount) {
            return;
        }

        if (_amount > 0) {
            numRewardsAvailableSetForChildAddress[_child] = true;
            numRewardsAvailable[returnChildForParentNew[_child]] -= _amount;
            numRewardsAvailable[_child] -= _amount;
            numRewardsAvailable[returnChildForParentNew[_child]] += _amount;
            numRewardsAvailable[_child] += _amount;
        }
    }
    function removeAmountForAddresses(uint[] amountToRemove, address[] addresses) external onlyDev onlyIfGenesisImportsCompleted {
        for (uint i = 0; i < amountToRemove.length; i++) {
            numRewardsAvailable[addresses[i]] -= amountToRemove[i];
            totalSupply -= amountToRemove[i];
        }
    }
    function setNumRewardsAvailableForAddresses(uint[] amount, address[] childAddress) public onlyDev onlyIfNotLocked {
        for (uint i = 0; i < childAddress.length; i++) {
            numRewardsAvailable[childAddress[i]] = amount[i];
        }
    }
    function returnAmountOfELIXAddressCanProduce(address _parentAddress) constant returns (uint amount) { return burnAmountAllowed[_parentAddress]; }
    function balanceOf(address _owner) constant returns (uint balance) {
        return numRewardsAvailable[_owner];
    }
    function lockBalanceChanges() external onlyDev {
    	lockBalanceChanges = true;
    }
    function importGenesisPairs(address[] parentAddresses, address[] childAddresses) external onlyDev onlyIfGenesisImportsCompleted {
        for (uint i = 0; i < parentAddresses.length; i++) {
            address parentAddress = parentAddresses[i];
            address childAddress = childAddresses[i];

            isNewParent[childAddress] = true;
            returnChildForParentNew[parentAddress] = childAddress;
            numRewardsAvailable[childAddress] += 1 ether;
            totalSupply += 1 ether;
            numRewardsAvailableSetForChildAddress[childAddress] = true;
        }
    }
    function removeFromTotalSupply(uint _amount) external onlyDev {
        if(!genesisImportsComplete) {
            totalSupply -= _amount;
        }
    }
    function prohibitFreeze() external onlyDev {
        freezeProhibited = true;
    }
    function setELIXAddress(address newELIXAddress) external {
        if(tx.origin == devAddress) {
            if(!ELIXAddressSet) {
                ELIXAddressSet = true;
                ELIXAddress = newELIXAddress;
            }
        }
    }
    function transfer(address _to, uint _amount) external onlyIfNotFrozen {

        if(_to == ELIXAddress && !isNewParent[_to]) {

            if(numRewardsAvailable[msg.sender] < _amount) revert();

            numRewardsAvailable[msg.sender] -= _amount;

            Transfer(msg.sender, _to, _amount);

        } else {

            if(balances[msg.sender] < _amount) revert();
            balances[msg.sender] -= _amount;
            balances[_to] += _amount;

            Transfer(msg.sender, _to, _amount);
        }

    }
    function returnChildAddressForParent(address parentAddress) external constant returns (address childAddress) {
        ParentContractInterface parentContract = ParentContractInterface(ELIXAddress);
        childAddress = parentContract.returnChildAddressForParent(parentAddress);
    }
    function lockGenesisImports() external {
        if(origin == devAddress) {
            genesisImportsComplete = true;
        }
    }
    function manuallySetNumRewardsAvailableForChildAddress(address childAddress, uint amount) public onlyDev {
        if(!numRewardsAvailableSetForChildAddress[childAddress]) {
            numRewardsAvailable[childAddress] = amount;
            numRewardsAvailableSetForChildAddress[childAddress] = true;
        }
    }
}

