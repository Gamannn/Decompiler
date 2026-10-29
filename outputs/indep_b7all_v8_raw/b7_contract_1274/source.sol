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
    mapping (address => bool) pendingUpgrades;
    mapping (address => bool) optedIn;
    mapping (address => bool) optedOut;
    mapping (address => address) versions;
    mapping (address => bool) approvedVersions;
    mapping (address => bool) approvedTokens;
    mapping (address => bool) approvedContracts;
    mapping (address => bool) approvedTokensForContract;
    mapping (address => bool) approvedContractsForToken;
    mapping (address => bool) approvedTokensForContractForToken;
    mapping (address => bool) approvedContractsForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedTokensForContractForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;
    mapping (address => bool) approvedContractsForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForTokenForToken;

    function multiAsset() constant returns (address) { return getLatestVersion; }
    function name() constant returns (string) {
    	return tokenName;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        return _forwardApprove(_spender, _value, msg.sender);
    }
    function commitUpgrade() returns (bool success) {
        if (getPendingVersion == 0x0) return false;
        if (getPendingVersionTimestamp + 604800 > block.timestamp) return false;
        getLatestVersion = getPendingVersion;
        getPendingVersion = 0x0;
        getPendingVersionTimestamp = 0;
        return true;
    }
    function _forwardTransferFromWithReference(address _from, address _to, uint _value, string _reference, address _token) returns (bool success) {
        if (_from == msg.sender) {
            return ERC20(versions[_token]).transferFrom(_from, _to, _value, _reference, 192);
        }
    }
    function emitApprove(address _owner, address _spender, uint _value) {
        if (msg.sender == getLatestVersion) Approve(_owner, _spender, _value);
    }
    function _forwardTransferFrom(address _from, address _to, uint256 _value) private returns (bool success) {
        return _forwardCall(getVersionFor(msg.sender), 'transferFrom', _from, _to, _value, "");
    }
    function _forwardCall(address _to, string _funcName, uint[] _data, string _reference) private returns (bool success) {
        return _forwardCall(_to, _funcName, [], _data, _reference);
    }
    function _forwardCall(address _to, string _funcName, bytes32 _data1, bytes32 _data2, string _reference) private returns (bool success) {
        return _forwardCall(_to, _funcName, [_data1, _data2], [], _reference);
    }
    function _forwardCall(address _to, string _funcName, bytes32 _data1, bytes32 _data2, uint _data3, string _reference) private returns (bool success) {
        return _forwardCall(_to, _funcName, [_data1], [_data2, _data3], _reference);
    }
    function emitTransfer(address _from, address _to, uint256 _value) {
        if (msg.sender == getLatestVersion) {
            Transfer(_from, _to, _value);
        }
    }
    function recoverTokens(uint amount) returns (bool success) {
        if (!ERC20(getLatestVersion).transfer(this, amount)) throw;
        return true;
    }
    function decimals() constant returns (uint8) {
        return ERC20(getLatestVersion).decimals();
    }
    function etoken2() constant returns (address) {
        return getLatestVersion;
    }
    function purgeUpgrade() returns (bool success) {
        if (ERC20(getLatestVersion).balanceOf(msg.sender) != 0) {
            if (getPendingVersion != 0) {
                delete getPendingVersion;
                delete getPendingVersionTimestamp;
            }
            return true;
        } else {
            return false;
        }
    }
    function optIn() returns (bool success) {
        delete optedOut[msg.sender];
        return true;
    }
    function transferFromWithReference(address _from, address _to, uint _value, string _reference) returns (bool success) {
        return _forwardTransferFromWithReference(_from, _to, _value, _reference, msg.sender);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return MultiAsset(getLatestVersion).balanceOf(_owner);
    }
    function transferToICAP(bytes32icap, uint amount) returns (bool success) {
        return _forwardTransferFromToICAP(msg.sender, bytes32icap, amount, "", getLatestAddress());
    }
    function getLatestAddress() constant returns (address latest) {
        return getAddress(getLatestVersion);
    }
    function getAddress(address ver) constant returns (address latest) {
        if (versions[ver] != 0) {
            return versions[ver];
        } else {
            return getLatestVersion;
        }
    }
    function transferFromToICAP(address _from, bytes32 _icap, uint _value) returns (bool success) {
        return _forwardTransferFromToICAP(_from, _icap, _value, "");
    }
    function transferToICAPWithReference(bytes32 icapAlias, uint amount, string reference) returns (bool success) {
        return _forwardTransferFromToICAPWithReference(msg.sender, icapAlias, amount, reference, this);
    }
    function _forwardApprove(ERC20 token, uint amount, address spender) returns (bool success) {
        if (versions[msg.sender] == msg.sender) {
            return token.approve(spender, amount);
        } else {
            return super._forwardApprove(token, amount, spender);
        }
    }
    function _transferToICAP(address _from, string reference, uint amount) private returns (bool success) {
        return _forwardTransferFromToICAP(_from, reference, amount, "");
    }
    function transferFromToICAPWithReference(address _from, bytes32 _icap, uint _value, string _reference) returns (bool success) {
        return _forwardTransferFromToICAPWithReference(_from, _icap, _value, _reference, msg.sender);
    }
    function symbol() constant returns (string) { return tokenSymbol; }
    function _forwardTransferFromToICAPWithReference(address _from, bytes32 _icap, uint _value, string _reference, address _token) returns (bool success) {
        if (_from == msg.sender) {
            return ERC20(versions[_token]).transferFromToICAPWithReference(_from, _icap, _value, _reference);
        }
    }
    function getTokenFor(address _tokenHolder) constant returns (address token) {
        if (versions[_tokenHolder] != 0) {
            return versions[_tokenHolder];
        } else {
            return getLatestVersion;
        }
    }
    function etoken2Symbol() constant returns (string) { return token2symbol; }
    function transfer(address _to, uint256 _value) returns (bool success) {
        return _forwardTransfer(_to, _value);
    }
    function _forwardTransfer(address _to, uint256 _value) private returns (bool success) {
        return _forwardTransferFrom(getCurrentVersion(msg.sender), msg.sender, _to, _value);
    }
    function getCurrentVersion(address addr) private returns (address currentVersion) {
        if(versions[addr] != 0) {
            return versions[addr];
        } else {
            return getLatestVersion;
        }
    }
    function _forwardTransferFrom(address _token, address _from, address _to, uint256 _value) private returns (bool success) {
        ERC20 token = ERC20(_token);

        token.transfer(_to, _value);

        return true;
    }
    function transferWithReference(address _to, uint _value, string _reference) returns (bool success) {
        return _forwardTransferFromWithReference(msg.sender, _to, _value, _reference, msg.sender);
    }
    function init(address _getLatestVersion, string _name, string _symbol) returns (bool success) {
        if(getLatestVersion != 0x0) return false;
        getLatestVersion = _getLatestVersion;
        totalSupply = setUint(totalSupply, calculateTotalSupply(_name, _symbol));
        name = _name;
        symbol = _symbol;
        return true;
    }
    function setUint(uint storage _storage, uint _value) internal returns (uint) {
        _storage = _value;
        return _storage;
    }
    function calculateTotalSupply(string _name, string _symbol) internal returns (uint) {
        return stringToUint(_name)*stringToUint(_symbol);
    }
    function stringToUint(string s) internal returns (uint result) {
        bytes memory b = bytes(s);
        uint i;
        result = 0;
        for (i = 0; i < b.length; i++) {
            uint c = uint(b[i]);
            if (c >= 48 && c <= 57) {
                result = result * 10 + (c - 48);
            }
        }
    }
    function proposeUpgrade(address newImplementation) returns (bool success) {
        if (_forwardApprove(msg.sender,getLatestVersion,this)) {
            if (getPendingVersion != 0) return false;
            else if (newImplementation == 0) return false;
            else {
                if (getLatestVersion == 0) getLatestVersion = newImplementation;
                else {
                    getPendingVersion = newImplementation;
                    getPendingVersionTimestamp = now;
                    PendingUpgrade(newImplementation);
                }
                return true;
            }
        } else return false;
    }
    function optOut() returns (bool success) {
        if (versions[msg.sender] != 0) return false;
        versions[msg.sender] = getLatestVersion;
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return ERC20(getLatestVersion).allowance(_owner, _spender);
    }
    function getVersionFor(address _owner) constant returns (address) {
        if (versions[_owner] != 0x0) return versions[_owner];
        else return getLatestVersion;
    }
}


// dropped 4 malformed fragment(s) from the model output
