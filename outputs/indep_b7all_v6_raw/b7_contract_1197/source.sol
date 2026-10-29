pragma solidity ^0.4.11;

contract ERC20Token is AbstractToken {

    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function ERC20Token(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply) AbstractToken(_name, _symbol, _decimals) {
        require(_totalSupply > 0);
        totalSupply = _totalSupply;
        balances[msg.sender] = totalSupply;
        emitTransfer(0x0, msg.sender, totalSupply);
    }

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }

    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            emitTransfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            emitTransfer(_from, _to, _value);
            return true;
        } else { return false; }
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emitApproval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }

}

contract MultiAsset {
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success);
    function transferToICAP(address _to, bytes32 _icapAddress, uint256 _amount) returns (bool success);
}

contract UpgradeableToken {
    MultiAsset public multiAsset;
    ERC20Token public etoken2;
    string public etoken2Symbol;
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public constant MAX_UINT256 = 2**256 - 1;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => bool) private optedIn;
    mapping (address => address) private versions;
    mapping (address => bool) private pendingUpgrades;
    mapping (address => uint256) private pendingUpgradesTimestamps;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OptIn(address indexed user);
    event OptOut(address indexed user);
    event VersionProposed(address indexed user, address indexed newVersion);
    event VersionPurged(address indexed user);
    event VersionCommitted(address indexed user, address indexed newVersion);
    modifier onlyOptedInUsers {
        if (!optedIn[msg.sender]) throw;
        _;
    }
    modifier onlyOptedOutUsers {
        if (optedIn[msg.sender]) throw;
        _;
    }
    modifier onlyPendingUpgrades {
        if (!pendingUpgrades[msg.sender]) throw;
        _;
    }
    modifier onlyNonPendingUpgrades {
        if (pendingUpgrades[msg.sender]) throw;
        _;
    }
    modifier onlyOwners {
        if (msg.sender != etoken2.owner()) throw;
        _;
    }
    modifier onlyEtoken2 {
        if (msg.sender != address(etoken2)) throw;
        _;
    }
    modifier onlyMultiAsset {
        if (msg.sender != address(multiAsset)) throw;
        _;
    }
    modifier onlyValidAddresses(address _address) {
        if (_address == 0x0) throw;
        _;
    }
    modifier onlyExistingVersions(address _version) {
        if (versions[_version] == 0x0) throw;
        _;
    }
    modifier onlyNewerVersions(address _newVersion, address _oldVersion) {
        if (versions[_newVersion] <= versions[_oldVersion]) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwners {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner()) throw;
        _;
    }
    modifier onlyPendingUpgradesOrEtoken2 {
        if (!pendingUpgrades[msg.sender] && msg.sender != address(etoken2)) throw;
        _;
    }
    modifier onlyPendingUpgradesOrMultiAsset {
        if (!pendingUpgrades[msg.sender] && msg.sender != address(multiAsset)) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwnersOrEtoken2 {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner() && msg.sender != address(etoken2)) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwnersOrMultiAsset {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner() && msg.sender != address(multiAsset)) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwnersOrEtoken2OrMultiAsset {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner() && msg.sender != address(etoken2) && msg.sender != address(multiAsset)) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwnersOrEtoken2OrMultiAssetOrEtoken2Owner {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner() && msg.sender != address(etoken2) && msg.sender != address(multiAsset) && msg.sender != etoken2.owner()) throw;
        _;
    }
    modifier onlyPendingUpgradesOrOwnersOrEtoken2OrMultiAssetOrEtoken2OwnerOrMultiAsset {
        if (!pendingUpgrades[msg.sender] && msg.sender != etoken2.owner() && msg.sender != address(etoken2) && msg.sender != address(multiAsset) && msg.sender != etoken2.owner() && msg.sender != address(multiAsset)) throw;
        _;
    }

    function name() constant returns (string name) {
        return etoken2Symbol;
    }
    function approve(address _spender, uint256 _value) onlyOptedInUsers returns (bool success) {
        return super.approve(_spender, _value);
    }
    function commitUpgrade() returns (bool success) {
        if (address(etoken2) == 0x0) return false;
        if (pendingUpgradesTimestamps[msg.sender] + 1 weeks > block.timestamp) return false;

        etoken2 = ERC20Token(address(etoken2));
        delete versions[etoken2];

        etoken2 = ERC20Token(pendingUpgrades[msg.sender]);
        delete pendingUpgrades[msg.sender];
        delete pendingUpgradesTimestamps[msg.sender];
        return true;
    }
    function getLatestVersion() constant returns (address latestVersion) {
        return address(etoken2);
    }
    function _forwardTransferFromWithReference(address _from, address _to, uint256 _value, string _reference, address _assetHolder) onlyPendingUpgrades returns (bool success) {
        return forwardTransferFromWithReference(_from, _to, _value, _reference, _assetHolder);
    }
    function forwardTransferFromWithReference(address _from, address _to, uint256 _value, string _reference, address _assetHolder) private returns (bool success) {
        if (getVersionFor(_assetHolder) == _assetHolder) {
            return MultiAsset(_assetHolder).transferFrom(_from, _to, _value);
        } else {
            return ERC20Token(getVersionFor(_assetHolder)).transferFromWithReference(_from, _to, _value, _reference, _assetHolder);
        }
    }
    function emitApprove(address _owner, address _spender, uint256 _value) external onlyEtoken2 {
        Approval(_owner, _spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        return _forwardTransferFrom(_from, _to, _value);
    }
    function _forwardTransferFrom(address _from, address _to, uint256 _value) private returns (bool success) {
        return _forwardTransferFromToICAP(_from, _to, _value, "");
    }
    function _forwardTransferFromToICAP(address _from, address _to, uint256 _value, bytes32 _icapAddress) private returns (bool success) {
        return _forwardTransferFromToICAPWithReference(_from, _to, _value, "", _icapAddress);
    }
    function _forwardTransferFromToICAPWithReference(address _from, address _to, uint256 _value, string _reference, bytes32 _icapAddress) private returns (bool success) {
        return _forwardTransferFromWithReference(_from, _to, _value, _reference, _icapAddress);
    }
    function emitTransfer(address _from, address _to, uint256 _value) external {
        if (msg.sender == address(this)) {
            Transfer(_from, _to, _value);
        }
    }
    function recoverTokens(uint256 _amount) returns (bool success) {
        if (multiAsset.transferFrom(msg.sender, this, _amount)) {
            transferWithReference(msg.sender, _amount, "Tokens recovery");
            return true;
        } else {
            return false;
        }
    }
    function getPendingVersionTimestamp() constant returns (uint256 timestamp) {
        return pendingUpgradesTimestamps[msg.sender];
    }
    function purgeUpgrade() onlyPendingUpgrades returns (bool success) {
        if (address(etoken2) == 0x0) return false;
        delete etoken2;
        totalSupply = 0;
        return true;
    }
    function optIn() onlyOptedOutUsers returns (bool success) {
        delete optedIn[msg.sender];
        return true;
    }
    function transferFromWithReference(address _from, address _to, uint256 _value, string _reference) onlyOptedInUsers returns (bool success) {
        return _transferFromWithReference(_from, _to, _value, _reference);
    }
    function _transferFromWithReference(address _from, address _to, uint256 _value, string _reference) private returns (bool success) {
        var token = getToken();
        if (token.transferFrom(_from, _to, _value)) {
            emitTransferWithReference(token, _from, _to, _value, _reference);
            return true;
        } else { return false; }
    }
    function getToken() private returns (AbstractToken token) {
        return getTokenFor(msg.sender);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return multiAsset.balanceOf(_owner);
    }
    function transferToICAP(bytes32 _icapAddress, uint256 _amount) returns (bool success) {
        return _forwardTransferToICAP(_icapAddress, _amount);
    }
    function transferToICAPWithReference(bytes32 _icapAddress, uint256 _amount, string _reference) onlyOptedInUsers returns (bool success) {
        return _forwardTransferToICAPWithReference(this, _icapAddress, _amount, _reference, msg.sender);
    }
    function _forwardApprove(address _spender, uint256 _value, address _owner) external returns (bool success) {
        if (getVersionFor(_owner) == msg.sender) {
            success = etoken2.approve(_spender, _value);
        }
    }
    function symbol() constant returns (string _symbol) {
        return etoken2Symbol;
    }
    function forwardTransferFromToICAPWithReference(address _from, bytes32 _icapAddress, uint256 _amount, string _reference, address _recipient) private returns (bool success) {
        var token = getTokenContract(_from);
        return token.transferToICAPWithReference(_icapAddress, _amount, _reference);
    }
    function getTokenContract(address _owner) private returns (AbstractToken token) {
        if (versions[_owner] != 0x0) {
            return AbstractToken(versions[_owner]);
        } else {
            return etoken2;
        }
    }
    function transferFromToICAPWithReference(address _from, bytes32 _icapAddress, uint256 _amount, string _reference) onlyOptedInUsers returns (bool success) {
        return _forwardTransferFromToICAPWithReference(_from, _icapAddress, _amount, _reference, msg.sender);
    }
    function transferFromToICAP(address _from, bytes32 _icapAddress, uint256 _amount) returns (bool success) {
        return _forwardTransferFromToICAP(_from, _icapAddress, _amount, "");
    }
    function getPendingVersion() constant returns (address) {
        return address(pendingUpgrades[msg.sender]);
    }
    function transfer(address _to, uint256 _value) onlyOptedInUsers returns (bool success) {
        return super.transfer(_to, _value);
    }
    function transferWithReference(address _to, uint256 _value, string _reference) onlyOptedInUsers returns (bool success) {
        return _forwardTransferWithReference(msg.sender, _to, _value, _reference, msg.sender);
    }
    function init(MultiAsset _multiAsset, string _etoken2Symbol, string _name) onlyEtoken2 returns (bool success) {
        if (address(multiAsset) != 0x0) return false;
        multiAsset = _multiAsset;
        totalSupply = safeDiv(balanceOf(this), 10 ** (36 - decimals));
        etoken2Symbol = _etoken2Symbol;
        return AbstractToken.init(_name, _etoken2Symbol, decimals);
    }
    function safeDiv(uint256 a, uint256 b) internal returns (uint256) {
        uint256 c = a / b;
        return c;
    }
    function proposeUpgrade(address _newVersion) onlyPendingUpgradesOrOwners returns (bool success) {
        if (etoken2 != 0x0) return false;

        if (_newVersion == 0x0) return false;

        if (etoken2 == 0x0) {
            etoken2 = ERC20Token(_newVersion);
            return true;
        } else {
            versions[_newVersion] = versions[etoken2];
            pendingUpgrades[msg.sender] = true;
            pendingUpgradesTimestamps[msg.sender] = now;
            VersionProposed(msg.sender, _newVersion);
            return true;
        }
    }
    function optOut() onlyOptedInUsers returns (bool success) {
        versions[msg.sender] = address(etoken2);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return multiAsset.allowance(_owner, _spender);
    }
    function getVersionFor(address _user) constant returns (address version) {
        if (versions[_user] != 0x0) {
            return versions[_user];
        } else {
            return address(etoken2);
        }
    }
}

