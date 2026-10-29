pragma solidity ^0.4.11;

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) constant returns (uint256);
    function transfer(address to, uint256 value) returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) constant returns (uint256);
    function transferFrom(address from, address to, uint256 value) returns (bool);
    function approve(address spender, uint256 value) returns (bool);
}

contract ET2Token is ERC20 {
    address public getLatestVersion;
    address public getPendingVersion;
    uint public getPendingVersionTimestamp;
    mapping (address => bool) versionWhitelist;
    mapping (address => address) versionMap;
    modifier onlyWhitelistedVersions { if (!versionWhitelist[msg.sender]) throw; _ }
    modifier onlyOwner { if (msg.sender != getLatestVersion) throw; _ }

    function setGetLatestVersion(address newAddress) onlyOwner external {
        getLatestVersion = newAddress;
    }
    function setGetPendingVersion(address newAddress) onlyOwner external {
        getPendingVersion = newAddress;
    }
    function setPendingVersionTimestamp(uint timestamp) onlyOwner external {
        getPendingVersionTimestamp = timestamp;
    }
    function whitelistVersion(address versionContract) onlyOwner external {
        versionWhitelist[versionContract] = true;
    }
    function mapVersion(address user, address versionContract) onlyWhitelistedVersions external {
        versionMap[user] = versionContract;
    }
    function getVersionFor(address user) constant returns (address) {
        return versionMap[user];
    }
    function proposeUpgrade(address newImplementation) onlyOwner external {
        getPendingVersion = newImplementation;
    }
    function commitUpgrade() onlyOwner external {
        getLatestVersion = getPendingVersion;
        delete getPendingVersion;
    }
    function purgeUpgrade() onlyOwner external {
        delete getPendingVersion;
    }
    function init(address _et2, string _name, string _symbol) onlyOwner external {
        if (_et2 != 0 && this.balance > 0) throw;
        et2 = ERC20(_et2);

        name = _name;
        symbol = _symbol;
        totalSupply = 0;
        decimals = 18;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return getLatestVersion().balanceOf(_owner);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return getLatestVersion().transfer(_to, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        return getLatestVersion().transferFrom(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        return getLatestVersion().approve(_spender, _value);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return getLatestVersion().allowance(_owner, _spender);
    }
    function transferWithReference(address _to, uint256 _value, string _reference) returns (bool success) {
        return getLatestVersion().transferWithReference(_to, _value, _reference);
    }
    function transferFromWithReference(address _from, address _to, uint256 _value, string _reference) returns (bool success) {
        return getLatestVersion().transferFromWithReference(_from, _to, _value, _reference);
    }
    function transferToICAP(bytes32 _icap, uint256 _value) returns (bool success) {
        return getLatestVersion().transferToICAP(_icap, _value);
    }
    function transferToICAPWithReference(bytes32 _icap, uint256 _value, string _reference) returns (bool success) {
        return getLatestVersion().transferToICAPWithReference(_icap, _value, _reference);
    }
    function transferFromToICAP(address _from, bytes32 _icap, uint256 _value) returns (bool success) {
        return getLatestVersion().transferFromToICAP(_from, _icap, _value);
    }
    function transferFromToICAPWithReference(address _from, bytes32 _icap, uint256 _value, string _reference) returns (bool success) {
        return getLatestVersion().transferFromToICAPWithReference(_from, _icap, _value, _reference);
    }
    function _forwardTransferFromWithReference(address _from, address _to, uint256 _value, string _reference, address _icapPrefix) private returns (bool success) {
        return getLatestVersion().transferFromWithReference(_from, _to, _value, _reference);
    }
    function _forwardTransferFromToICAPWithReference(address _from, bytes32 _icap, uint256 _value, string _reference, address _icapPrefix) private returns (bool success) {
        return getLatestVersion().transferFromToICAPWithReference(_from, _icap, _value, _reference);
    }
    function _forwardApprove(address _spender, uint256 _value, address _tokenHolder) private returns (bool success) {
        return getLatestVersion().approve(_spender, _value);
    }
    function recoverTokens(ERC20 token, uint amount) onlyOwner external {
        token.transfer(msg.sender, amount);
    }
    function multiAsset() constant returns (ERC20) {
        return et2;
    }
    function name() constant returns (string) {
        return name;
    }
    function emitApprove(address _owner, address _spender, uint256 _amount) onlyOwner external {
        Approval(_owner, _spender, _amount);
    }
    function _forwardTransferFrom(address _from, address _to, uint256 _value) private returns (bool success) {
        return getLatestVersion().transferFrom(_from, _to, _value);
    }
    function emitTransfer(address _from, address _to, uint256 _amount) onlyOwner external {
        Transfer(_from, _to, _amount);
    }
    function recoverTokens(uint amount) onlyOwner returns (bool success) {
        return et2.transfer(msg.sender, amount);
    }
    function decimals() constant returns (uint8) {
        return getLatestVersion().decimals();
    }
    function etoken2() constant returns (address) {
        return et2;
    }
    function optIn() returns (bool) {
        versionMap[msg.sender] = 0;
        return true;
    }
    function getICAPPrefix() constant returns (address) {
        return getLatestVersion();
    }
    function symbol() constant returns (string) {
        return symbol;
    }
    function etoken2Symbol() constant returns (string) {
        return symbol;
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function optOut() returns (bool success) {
        if (versionMap[msg.sender] != 0) return false;
        versionMap[msg.sender] = getLatestVersion();
        return true;
    }
}

