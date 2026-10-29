pragma solidity ^0.4.11;

contract Registry {
    address owner;
    mapping (bytes32=>Record) records;
    struct Record {
        string name;
        address addr;
        bytes32 pubkeyX;
        bytes32 pubkeyY;
        bytes32 contentHash;
        mapping (string=>string) texts;
        mapping (string=>bytes) contents;
        mapping (bytes4=>bytes) ABIs;
    }
    event SetNameEvent(bytes32 id, string name);
    event SetAddrEvent(bytes32 id, address addr);
    event SetPubkeyEvent(bytes32 id, bytes32 X, bytes32 Y);
    event SetContentEvent(bytes32 id, bytes32 hash);
    event SetTextEvent(bytes32 id, string key, string value);
    event SetABIEvent(bytes32 id, bytes4 selector, bytes abi);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function ABI(bytes32 id, uint i) constant returns (bytes) {
        return records[id].ABIs[i];
    }
    function setPubkey(bytes32 id, bytes32 X, bytes32 Y) {
        var r = records[id];
        if ((r.pubkeyX.length > 0 && r.pubkeyX == X) || (r.pubkeyY.length > 0 && r.pubkeyY == Y)) {
            r.pubkeyX = X;
            r.pubkeyY = Y;
            SetPubkeyEvent(id, X, Y);
        }
    }
    function content(bytes32 id) constant returns (bytes32) {
        return records[id].contentHash;
    }
    function addr(bytes32 id) constant returns (address) {
        return records[id].addr;
    }
    function text(bytes32 id, string key) constant returns (string) {
        return records[id].texts[key];
    }
    function setABI(bytes32 id, bytes4 selector, bytes abi) {

        if (RegistryInterface(msg.sender).addr() != msg.sender) throw;
        if (selector == 0) throw;

        records[id].ABIs[selector] = abi;
        SetABIEvent(id, selector, abi);
    }
    function name(bytes32 id) constant returns (string) {
        return records[id].name;
    }
    function setName(bytes32 id, string name) {
        if (addr(id)!=msg.sender) throw;
        records[id].name = name;
        SetNameEvent(id, name);
    }
    function setContent(bytes32 id, bytes32 hash) {
        if (ownerOf(id) != msg.sender) throw;
        records[id].contentHash = hash;
        SetContentEvent(id, hash);
    }
    function ownerOf(bytes32 id) constant returns(address) {
        return records[id].addr;
    }
    function setAddr(bytes32 id, address addr) {
        if (ownerOf(id) != msg.sender) throw;
        records[id].addr = addr;
        SetAddrEvent(id, addr);
    }
    function supportsInterface(bytes4 selector) constant returns (bool) {
        return selector == 0x3b3b57de || selector == 0xd8389dc5 ||
               selector == 0x691f3431 || selector == 0x2203ab56 ||
               selector == 0xc8690233 || selector == 0x59d1d43c ||
               selector == 0x1ffc9a7;
    }
    function setText(bytes32 id, string key, string value) {
        if (addr(id)!=msg.sender) throw;
        records[id].texts[key] = value;
        SetTextEvent(id, key, value);
    }
}

