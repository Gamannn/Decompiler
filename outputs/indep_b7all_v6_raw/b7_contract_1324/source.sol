pragma solidity ^0.4.11;

contract Registry {
    address owner;
    mapping(bytes32=>Record) records;
    struct Record {
        string name;
        address addr;
        bytes32 content;
        bytes32 pubkeyX;
        bytes32 pubkeyY;
        bytes abi;
        mapping(string=>string) texts;
    }
    event SetNameEvent(bytes32 key, string name);
    event SetAddrEvent(bytes32 key, address addr);
    event SetContentEvent(bytes32 key, bytes32 content);
    event SetTextEvent(bytes32 key, string lang, string text);
    event SetPubkeyEvent(bytes32 key, bytes32 x, bytes32 y);
    event SetABIEvent(bytes32 key, uint256 offset, bytes data);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function ABI(bytes32 key, uint256 offset) constant returns (bytes ret, uint len) {
        return ABIInternal(key, offset);
    }
    function ABIInternal(bytes32 key, uint offset) constant internal returns (bytes ret, uint len) {
        Record storage r = records[key];
        if (offset == 0 && r.abi.length > 0) {
            ret = r.abi;
            len = r.abi.length;
        } else {
            ret = new bytes(0);
            len = 0;
        }
    }
    function setPubkey(bytes32 key, bytes32 x, bytes32 y) {
        if (records[key].addr != msg.sender) throw;
        records[key].pubkeyX = x;
        records[key].pubkeyY = y;
        SetPubkeyEvent(key, x, y);
    }
    function content(bytes32 key) constant returns (bytes32) {
        return records[key].content;
    }
    function addr(bytes32 key) constant returns(address) {
        return records[key].addr;
    }
    function text(bytes32 key, string lang) constant returns (string) {
        return records[key].texts[lang];
    }
    function setABI(bytes32 key, uint256 offset, bytes data) {
        if (msg.sender != records[key].addr) throw;
        if (offset == 0) throw;
        records[key].abi[offset] = data[0];
        for (uint i=1; i<data.length; i++) records[key].abi[offset+i] = data[i];
        SetABIEvent(key, offset, data);
    }
    function name(bytes32 key) constant returns (string) {
        return records[key].name;
    }
    function setName(bytes32 key, string name) {
        if (Registry(owner).addr(key) != msg.sender) throw;
        records[key].name = name;
        SetNameEvent(key, name);
    }
    function setContent(bytes32 key, bytes32 content) {
        if (records[key].addr != msg.sender) throw;
        records[key].content = content;
        SetContentEvent(key, content);
    }
    function pubkey(bytes32 key) constant returns (bytes32 x, bytes32 y) {
        return (records[key].pubkeyX, records[key].pubkeyY);
    }
    function setAddr(bytes32 key, address addr) {
        if (records[key].addr != msg.sender) throw;
        records[key].addr = addr;
        SetAddrEvent(key, addr);
    }
    function supportsInterface(bytes4 iface) constant returns(bool ok) {
        return iface == 0x3b3b57de || iface == 0xd8389dc5 ||
               iface == 0x691f3431 || iface == 0x2203ab56 ||
               iface == 0xc8690233 || iface == 0x59d1d43c ||
               iface == 0x1ffc9a7;
    }
    function setText(bytes32 key, string lang, string text) onlyOwner {
        records[key].texts[lang] = text;
        SetTextEvent(key, lang, text);
    }
}

