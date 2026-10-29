pragma solidity ^0.4.11;

contract ERC20Token is AbstractToken {

    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function ERC20Token(address _multiAsset, string _name, string _symbol) AbstractToken(_multiAsset, _name, _symbol) {}

    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        var _allowance = allowed[_from][msg.sender];

        if (balances[_from] >= _value && _allowance >= _value && _value > 0) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }

    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }

}

contract MultiAsset {
    mapping (bytes32 => address) assetAddress;
    mapping (address => bytes32) assetId;
    mapping (address => bool) approvedAssets;
    mapping (address => bool) approvedContracts;
    mapping (address => bool) approvedOwners;
    mapping (address => bool) approvedSenders;
    mapping (address => bool) approvedReceivers;
    mapping (address => bool) approvedTransfers;
    mapping (address => bool) approvedReferences;
    mapping (address => bool) approvedICAPs;
    mapping (address => bool) approvedICAPReferences;
    mapping (address => bool) approvedICAPSenders;
    mapping (address => bool) approvedICAPReceivers;
    mapping (address => bool) approvedICAPTransfers;
    mapping (address => bool) approvedICAPReferencesSenders;
    mapping (address => bool) approvedICAPReferencesReceivers;
    mapping (address => bool) approvedICAPReferencesTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSenders;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSenders;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSenders;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSenders;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSenders;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceivers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfers;
    mapping (address => bool) approvedICAPReferencesSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSendersReceiversTransfersSenders;

    function multiAsset() constant returns (MultiAsset) {
        return MultiAsset(multiAssetContract);
    }
    function name() constant returns (string) {
        return tokenName;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        return ERC20Token(getContract()).approve(_spender, _value);
    }
    function commitUpgrade() returns (bool success) {
        if (pendingVersion == 0) { return false; }
        if ((getPendingVersionTimestamp() + 1 days) > now) { return false; }

        version = pendingVersion;
        pendingVersion = 0;
        pendingVersionTimestamp = 0;
        return true;
    }
    function getLatestVersion() constant returns (address latestVersion) {
        return pendingVersion;
    }
    function _forwardTransferFromWithReference(address _asset, address _from, address _to, uint256 _amount, string _reference, address _icap) external returns (bool success) {
        if (_asset == msg.sender) {
            return ERC20Token(multiAsset).transferFromWithReference(_from, _to, _amount, _reference, _icap);
        } else { return false; }
    }
    function emitApprove(address _owner, address _spender, uint256 _value) external {
        if (msg.sender == address(this)) {
            Approval(_owner, _spender, _value);
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        return forwardTransferFrom(_from, _to, _value);
    }
    function forwardTransferFrom(address _from, address _to, uint256 _value) private returns (bool success) {
        return AbstractToken(assetFor(msg.sender)).transferFrom(_from, _to, _value);
    }
    function assetFor(address _owner) private returns (address asset) {
        if (assetId[_owner] != 0) {
            return assetId[_owner];
        } else {
            return multiAsset();
        }
    }
    function emitTransfer(address _from, address _to, uint256 _value) external {
        if (msg.sender == address(this)) {
            Transfer(_from, _to, _value);
        }
    }
    function recoverTokens(uint256 _amount) returns (bool success) {
        if (!ERC20Token(multiAsset).transfer(this, _amount)) throw;
        return true;
    }
    function decimals() constant returns (uint8 decimalPlaces) {
        return ERC20Token(multiAsset).decimals();
    }
    function etoken2() constant returns (ERC20Token) {
        return new ERC20Token(multiAsset, "EToken2", "ETK2");
    }
    function getPendingVersionTimestamp() constant returns (uint timestamp) {
        return pendingVersionTimestamp;
    }
    function purgeUpgrade() returns (bool success) {
        if (!AbstractToken(multiAsset).purgePendingVersion()) { return false; }
        pendingVersion = 0;
        pendingVersionTimestamp = 0;
        return true;
    }
    function optIn() returns (bool success) {
        approvedOwners[msg.sender] = false;
        return true;
    }
    function transferFromWithReference(address _from, address _to, uint256 _value, string _reference) returns (bool success) {
        return _forwardTransferFromWithReference(_from, _to, _value, _reference, msg.sender);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return MultiAsset(multiAsset).balanceOf(_owner);
    }
    function transferToICAP(bytes32 _icap, uint256 _amount) returns (bool success) {
        return _transferToICAP(getOwner(), _icap, _amount);
    }
    function _transferToICAP(address _from, bytes32 _icap, uint256 _amount) private returns (bool success) {
        return ERC20Token(multiAsset).emitTransfer(_from, _icap, _amount);
    }
    function transferFromToICAP(address _asset, string _icap, uint256 _amount) returns (bool success) {
        return transferFromToICAPWithReference(_asset, _icap, _amount, "", msg.sender);
    }
    function transferToICAPWithReference(bytes32 _icap, uint256 _amount, string _reference) returns (bool success) {
        return _forwardTransferToICAPWithReference(getOwner(), _icap, _amount, _reference, msg.sender);
    }
    function _forwardApprove(address _asset, uint256 _amount, address _spender) external returns (bool success) {
        address assetContract = getAssetContract(_asset);
        if (assetContract == msg.sender) {
            return ERC20Token(assetContract).approve(_spender, _amount);
        } else {
            return false;
        }
    }
    function change(string _key, string _value) returns (bool success) {
        if (!AbstractToken(multiAsset).change(_key, _value)) return false;
        else return true;
    }
    function transferFromToICAPWithReference(address _asset, string _icap, uint256 _amount, string _reference) returns (bool success) {
        return transferFromToICAPWithReference(_asset, _icap, _amount, _reference, msg.sender);
    }
    function symbol() constant returns (string _symbol) {
        return token.symbol();
    }
    function transferToICAPWithReferenceInternal(string _icap, uint256 _amount, string _reference) private returns (bool success) {
        return transferToICAPWithReferenceInternal(getAssetAddress(_icap), _amount, _reference);
    }
    function getAssetAddress(string _icap) private returns (address assetAddress) {
        return assetAddress(assetId[sha3(_icap)]);
    }
    function _forwardTransferFromToICAPWithReference(address _asset, bytes32 _icap, uint256 _amount, string _reference, address _sender) returns (bool success) {
        if (_asset == msg.sender) {
            return ERC20Token(assetAddress[_asset]).transferToICAPWithReference(_icap, _amount, _reference);
        } else { return false; }
    }
    function etoken2Symbol() constant returns (string) {
        return symbol;
    }
    function getPendingVersion() constant returns (address pendingVersion) {
        return pendingVersion_;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return _forwardTransferFrom(msg.sender, _to, _value);
    }
    function _forwardTransferFrom(address _from, address _to, uint256 _value) private returns (bool success) {
        return MultiAsset(multiAsset).transferFrom(getAssetId(_from), getAssetId(_to), _value);
    }
    function getAssetId(address _asset) private returns (bytes32 assetId) {
        return AbstractToken(_asset).getAssetId();
    }
    function transferWithReference(address _to, uint256 _value, string _reference) returns (bool success) {
        return _forwardTransferWithReference(_to, _value, _reference);
    }
    function init(address _multiAsset, string _name, string _symbol) returns (bool success) {
        if (multiAsset != 0) return false;
        multiAsset = _multiAsset;
        totalSupply = safe64(0);
        name = _name;
        symbol = _symbol;
        return true;
    }
    function safe64(uint256 x) internal pure returns (uint64 y) {
        assert(x <= 2**64 - 1);
        return uint64(x);
    }
    function proposeUpgrade(address _newContract) returns (bool success) {
        if (AbstractToken(multiAsset).getVersionFor(msg.sender) != "") return false;
        if (_newContract == 0) return false;
        if (pendingVersion != 0) return false;

        pendingVersion = _newContract;
        pendingVersionTimestamp = now;
        PendingUpgrade(pendingVersion);
        return true;
    }
    function optOut() returns (bool success) {
        if (approvedOwners[msg.sender]) return false;
        approvedOwners[msg.sender] = true;
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return ERC20Token(multiAsset).allowance(_owner, _spender);
    }
    function getVersionFor(address _owner) constant returns (string version) {
        if (approvedOwners[_owner]) {
            return super.getVersionFor(_owner);
        } else {
            return "v1";
        }
    }
}

