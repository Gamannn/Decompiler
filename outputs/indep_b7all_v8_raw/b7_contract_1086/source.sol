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

contract AxiesContract {
    mapping(bytes4 => bool) public supportsInterface;
    address public whitelistSetterAddress;
    address public ceoAddress;
    address public cfoAddress;
    address public cooAddress;
    address public spawningManager;
    address public marketplaceManager;
    address public retirementManager;
    address public geneManager;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedByeSayer;
    mapping(address => bool) public whitelistedMarketplace;
    mapping(address => bool) public whitelistedGeneScientist;
    mapping(address => bool) public whitelistedGeneScientist;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    mapping(address => bool) public whitelistedSpawner;
    event Spawn(address indexed owner, uint indexed axieId);

    function supportsInterface(bytes4 _interfaceID) external view returns (bool);
    function name() public pure returns (string _name) {
        return "Axie";
    }
    function getApproved(uint _tokenId) public view returns (address) {
        require(_exists(_tokenId));
        return approved[_tokenId];
    }
    function _exists(uint _tokenId) internal view returns (bool _exists) {
        address owner = ownerOf[_tokenId];
        _exists = owner != address(0);
    }
    function approve(address _to, uint256 _tokenId) external {

        address owner = ownerOf(_tokenId);
        require(owner != address(0));
        require(msg.sender == owner || isApprovedForAll(owner, msg.sender));

        require(!paused());

        address currentApprover = getApproved(_tokenId);
        require(currentApprover != _to);

        if (_to != address(0)) {
            require(_to != owner);
        }

        approved[_tokenId] = _to;
        Approval(owner, _to, _tokenId);
    }
    function rebirthAxie(uint _axieId, uint _newGen) public {
      require(whitelistedSpawner[msg.sender]);
      require(axies[_axieId].owner != address(0));
      if (cfoAddress != address(0)) {
        RetirementManager retirementManagerInst = RetirementManager(retirementManager);
        require(retirementManagerInst.isAxieRetired(_axieId));
      } else {
        require(false);
      }
      require(_axieId < axies.length);

      axies[_axieId].gen = _newGen;
      axies[_axieId].lastRebirthTime = now;

      emit Birth(_axieId, _newGen);
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function setRetirementManager(address _newRetirementManager) external payable {
        require(msg.sender == whitelistSetterAddress);
        retirementManager = _newRetirementManager;
    }
    function setGeneScientist(address _newGeneScientist, bool _isWhitelisted) public {
        require(msg.sender == whitelistSetterAddress);

        require(whitelistedGeneScientist[_newGeneScientist] != _isWhitelisted);
        whitelistedGeneScientist[_newGeneScientist] = _isWhitelisted;
    }
    function transferFrom(address _from, address _to, uint256 _tokenId) public {
        transferFrom(_from, _to, _tokenId, "");
    }
    function setCEO(address _newCEO) external {
        require(msg.sender == ceoAddress);
        require(_newCEO != address(0));

        ceoAddress = _newCEO;
    }
    function setCOO(address _newCOO) external {
        require(msg.sender == ceoAddress);
        cooAddress = _newCOO;
    }
    function tokenOfOwnerByIndex(address _owner, uint256 _index) public view returns (uint256) {
        require(_owner != address(0));
        uint256 count = balanceOf(_owner);
        require(_index < count);
        return _ownedTokens[_owner][_index];
    }
    function setMarketplaceManager(address _marketplaceManager) public {
        require(msg.sender == whitelistSetterAddress);
        marketplaceManager = _marketplaceManager;
    }
    function unpause() external {
      require(msg.sender == ceoAddress);
      require(paused);
      paused = false;
    }
    function safeTransferFrom(address _from, address _to, uint256 _tokenId) public {
      transferFrom(_from, _to, _tokenId);
    }
    function setCFO(address _newCFO) external {
      require(msg.sender == ceoAddress);
      cfoAddress = _newCFO;
    }
    function tokenByIndex(uint256 _index) public view returns (uint256) {
      require(_index < totalSupply());
      return tokenIds[_index];
    }
    function setWhitelistSetter(address _whitelistSetterAddress) external {
        require(whitelistSetterAddress == msg.sender);
        whitelistSetterAddress = _whitelistSetterAddress;
    }
    function paused() public view returns (bool currentlyPaused) {
        return pausedState;
    }
    function spawnAxie(uint _axieId, address _owner) external returns (uint) {
        require(whitelistedSpawner[msg.sender]);
        require(spawningManager != address(0));
        uint newAxieId = 0;
        if (!spawningManager.call(
            abi.encodeWithSignature("spawnAxie(uint256,address)", _axieId, _owner))) {
            revert();
        } else {
            newAxieId = createNewAxie(_owner);
        }
        return newAxieId;
    }
    function createNewAxie(address _owner) private returns (uint) {
        uint newAxieId = _generateAxieId();

        _mint(newAxieId, _owner);

        axieIdToIndex[newAxieId] = totalSupply;
        indexToAxieId[totalSupply] = newAxieId;
        totalSupply = SafeMath.add(totalSupply, 1);

        Transfer(0, _owner, newAxieId);
        Spawn(_owner, newAxieId);

        return newAxieId;
    }
    function _generateAxieId() internal view returns (uint) {
        return uint(blockhash(block.number - 1)) % MAX_AXIES_SUPPLY;
    }
    function _mint(uint _axieId, address _owner) private {
        require(axieIdToOwner[_axieId] == address(0));

        axieIdToOwner[_axieId] = _owner;
        ownerAxieCount[_owner]++;
    }
    function _addTokenTo(address _to, uint _tokenId) internal {
        require(_to != address(0));
        ownerAxieCount[_to]++;
        axieIdToOwner[_tokenId] = _to;
    }
    function _removeTokenFrom(address _from, uint _tokenId) internal {
        require(ownerOf(_tokenId) != address(0));
        ownerAxieCount[_from]--;
        delete axieIdToOwner[_tokenId];
    }
    function _transfer(address _from, address _to, uint _tokenId) internal {
        clearApprovalAndTransfer(_from, _to, _tokenId);
    }
    function clearApprovalAndTransfer(address _from, address _to, uint _tokenId) private {
        require(_to != address(0));
        require(ownerOf(_tokenId) == _from);
        clearApproval(_tokenId);
        removeToken(_from, _tokenId);
        addToken(_to, _tokenId);
        Transfer(_from, _to, _tokenId);
    }
    function clearApproval(uint _tokenId) private {
        require(ownerOf(_tokenId) == msg.sender);
        delete axieIdToApproved[_tokenId];
    }
    function removeToken(address _from, uint _tokenId) private {
        _removeTokenFrom(_from, _tokenId);
        emit Transfer(_from, address(0), _tokenId);
    }
    function addToken(address _to, uint _tokenId) private {
        _addTokenTo(_to, _tokenId);
        emit Transfer(address(0), _to, _tokenId);
    }
    function withdrawBalance() external {
        require(msg.sender == cfoAddress);

        cfoAddress.transfer(this.balance);
    }
    function ownerOf(uint256 _tokenId) public view returns (address owner) {
        owner = tokenOwner[_tokenId];
        require(owner != address(0));
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        require(_owner != address(0));
        balance = ownedTokensCount[_owner];
    }
    function setMarketplace(address _marketplaceAddress, bool _isWhitelisted) public {
        require(msg.sender == whitelistSetterAddress);
        require(whitelistedMarketplace[_marketplaceAddress] != _isWhitelisted);

        whitelistedMarketplace[_marketplaceAddress] = _isWhitelisted;
    }
    function setByeSayer(address _newByeSayer, bool _isWhitelisted) public {
        require(msg.sender == whitelistSetterAddress);
        require(whitelistedByeSayer[_newByeSayer] != _isWhitelisted);

        whitelistedByeSayer[_newByeSayer] = _isWhitelisted;
    }
    function pause() external {
        require(
            msg.sender == ceoAddress ||
            msg.sender == cfoAddress ||
            msg.sender == cooAddress
        );
        require(!paused);
        paused = true;
    }
    function setSpawningManager(address _spawningManager) external {
        require(msg.sender == whitelistSetterAddress);
        spawningManager = _spawningManager;
    }
    function setGeneManager(address _geneManager) external {
        require(msg.sender == whitelistSetterAddress);
        geneManager = _geneManager;
    }
    function symbol() external view returns (string) {
        return "AXIE";
    }
    function whitelistedByeSayer(address _axieAddress) public view returns (bool) {
        return whitelistedByeSayer[_axieAddress];
    }
    function whitelistedGeneScientist(address _axieAddress) public view returns (bool) {
        return whitelistedGeneScientist[_axieAddress];
    }
    function setSpawner(address _newSpawner, bool _whitelisted) public {
        require(msg.sender == whitelistSetterAddress);
        require(whitelistedSpawner[_newSpawner] != _whitelisted);

        whitelistedSpawner[_newSpawner] = _whitelisted;
    }
    function setApprovalForAll(address _to, bool _approved) public whenNotPaused {
        require(_approved != isApprovedForAll(msg.sender, _to));
        approvedForAll[msg.sender][_to] = _approved;
        ApprovalForAll(msg.sender, _to, _approved);
    }
    function isApprovedForAll(address _owner, address _operator) public view returns (bool) {
        return approvedForAll[_owner][_operator];
    }
    function whitelistedMarketplace(address _marketplace) public view returns (bool) {
        return whitelistedMarketplace[_marketplace];
    }
    function getAxie(uint _axieId) public view returns (
        uint genes,
        uint cooldownEndTime
    ) {
        require(axieToOwner[_axieId] != address(0));

        genes = axies[_axieId].genes;
        cooldownEndTime = axies[_axieId].cooldownEndTime;
    }
    function evolveAxie(uint _axieId, uint _newGen) external {
        require(whitelistedGeneScientist[msg.sender]);
        require(axieToOwner[_axieId] != address(0));
        require(marketplaceManager != address(0));

        bool success = false;
        if (marketplaceManager != address(0)) {
            success = Marketplace(marketplaceManager).evolveAxie(_axieId, _newGen);
        }
        require(success);

        Axie memory axie = allAxiest[_axieId];
        allAxiest[_axieId].gen = _newGen;
        emit Evolved(_axieId, axie.gen);
    }
    function safeTransferFrom(address _from, address _to, uint256 _tokenId, bytes _data) public {
        require(_isApprovedOrOwner(msg.sender, _tokenId));
        clearApprovalAndTransfer(_from, _to, _tokenId, _data);
    }
    function _isApprovedOrOwner(address _spender, uint256 _tokenId) internal view returns (bool) {
        address owner = ownerOf(_tokenId);

        return (
            _spender == owner ||
            getApproved(_tokenId) == _spender ||
            isApprovedForAll(owner, _spender)
        );
    }
    function clearApprovalAndTransfer(address _from, address _to, uint256 _tokenId, bytes _data) private {
        require(_to != address(0));
        require(_to != ownerOf(_tokenId));
        require(ownerOf(_tokenId) == _from);

        clearApproval(_from, _tokenId);
        removeToken(_from, _tokenId);
        addToken(_to, _tokenId);
        Transfer(_from, _to, _tokenId);

        if(_to.isContract()) {
            require(contractFallback(_to, _from, _tokenId, _data));
        }
    }
    function clearApproval(address _owner, uint256 _tokenId) private {
        require(ownerOf(_tokenId) == _owner);
        super.clearApproval(_owner, _tokenId);
    }
    function contractFallback(address _to, address _from, uint256 _tokenId, bytes _data) internal returns (bool success) {
        bytes4 retval = ERC721Receiver(_to).onERC721Received(
            msg.sender, _from, _tokenId, _data);
        return (retval == ERC721_RECEIVED);
    }
    function tokenURIPrefix() public view returns (string) {
        return tokenURIPrefix_;
    }
    function whitelistedSpawner(address _axieAddress) public view returns (bool) {
        return whitelistedSpawner[_axieAddress];
    }
    function tokenURI(uint256 _tokenId) external view returns (string) {
        require(_exists(_tokenId));
        return buildString(tokenURIPrefix(), _toString(_tokenId), tokenURISuffix());
    }
    function buildString(string _prefix, string _middle, string _suffix) internal pure returns (string) {
        return concat(_prefix, _middle, _suffix);
    }
    function concat(string _a, string _b, string _c) internal pure returns (string) {
        return _a.length > 0 && _b.length > 0 ? string(abi.encodePacked(_a, _b, _c)) : (_a.length > 0 ? _a : _b);
    }
    function _toString(uint256 _value) internal pure returns (string) {
        if (_value == 0) {
            return "0";
        }
        uint256 temp = _value;
        uint256 digits;
        while (temp != 0) {
            temp /= 10;
            digits++;
        }
        bytes memory buffer = new bytes(digits);
        for (uint256 i = 0; i < digits; i++) {
            buffer[digits - 1 - i] = byte(48 + _value % 10);
            _value /= 10;
        }
        return string(buffer);
    }
    function retireAxie(uint _axieId, bool _isMale) external {
        require(whitelistedByeSayer[msg.sender]);
        require(retirementManager != address(0));
        bool success = RetirementManager(retirementManager).retireAxie(_axieId, _isMale);
        require(success);

        address oldOwner = ownerOf(_axieId);
        _clearOwnership(_axieId);
        _updateTokenCount(oldOwner, -1);
        _updateTokenCount(this, 1);

        if (_isMale) {
            delete maleAxies[_axieId];
        } else {
            delete femaleAxies[_axieId];
        }

        emit Transfer(oldOwner, address(0), _axieId);
        if (_axieId < axieIds.length) {
            axieIds[_axieId] = 0;
        }
        emit Retired(_axieId);
    }
    function _clearOwnership(uint _axieId) internal {
        require(ownerOf(_axieId) != address(0));

        addressesToAxieIds[ownerOf(_axieId)].remove(_axieId);
        axieIds[axieIdToIndex[_axieId]] = axieIds[axieIds.length - 1];
        axieIdToIndex[axieIds[axieIds.length - 1]] = axieIdToIndex[_axieId];

        delete addressesToAxieIds[ownerOf(_axieId)][axieIdToIndex[_axieId]];
        delete axieIdToIndex[_axieId];
        delete axieIds[axieIds.length - 1];
        axieIds.length--;
    }
    function _updateTokenCount(address _addr, int _increment) internal {
        balances[_addr] = SafeMath.add(balances[_addr], _increment);
    }
    function remove(uint[] storage arr, uint index) internal {
        assembly {
            let size := mload(arr)

            switch lt(index, size)

            case 1 {
                let key := add(arr, 0x20)

                let val := add(key, mul(index, 0x20))

                switch not(eq(val, size))

                case 1 {
                    let data := add(mload(val), 0x20)
                    let dest := sub(add(key, mul(size, 0x20)), 0x20)
                    mstore(dest, data)

                    mstore(arr, sub(size, 1))
                }
                case 0 {
                    mstore(arr, sub(size, 1))
                }
            }
        }
    }
    function emit Retired(uint _axieId);
    function tokenURISuffix() public view returns (string) {
        return tokenURISuffix_;
    }
    function setTokenURIAffixes(string _prefix, string _suffix) external {
        require(msg.sender == whitelistSetterAddress);
        tokenURIPrefix = _prefix;
        tokenURISuffix = _suffix;
    }
}

