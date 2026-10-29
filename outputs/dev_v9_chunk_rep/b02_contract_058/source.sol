pragma solidity ^0.4.24;

contract DSAuthority {
    function canCall(
        address src, address dst, bytes4 sig
    ) public view returns (bool);
}

contract NicknameRegistrar {
    DSAuthority  public  authority;
    address      public  owner;
    uint public namePrice = 1 finney;
    mapping (address => string) public names;
    mapping (bytes32 => address) internal _addresses;
    mapping (address => string) public addresses;
    mapping (address => address) public pendingNameTransfers;
    event LogSetAuthority (address indexed authority);
    event LogSetOwner     (address indexed owner);
    event NameSet(address addr, string name);
    event NameUnset(address addr);
    event NameTransferRequested(address from, address to, string name);
    event NameTransferAccepted(address by, string name);
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig));
        _;
    }
    modifier onlyUniqueName(string name) {
        require(!nameTaken(name), "Name taken!");
        _;
    }
    modifier onlyPaid() {
        require(msg.value >= namePrice, "Not enough value sent!");
        _;
    }
    modifier limitedLength(string s) {
        require(bytes(s).length <= 32, "Name too long!");
        _;
    }

    function isAuthorized(address src, bytes4 sig) internal view returns (bool) {
        if (src == address(this)) {
            return true;
        } else if (src == owner) {
            return true;
        } else if (authority == DSAuthority(0)) {
            return false;
        } else {
            return authority.canCall(src, this, sig);
        }
    }
    function transferMyName(address newOwner) public payable onlyPaid {
        require(hasName(msg.sender), "You don't have a name to transfer!");

        pendingNameTransfers[newOwner] = msg.sender;
        emit NameTransferRequested(msg.sender, newOwner, names[msg.sender]);
        delete names[msg.sender];
    }
    function setAuthority(DSAuthority authority_)
        public
        auth
    {
        authority = authority_;
        emit LogSetAuthority(authority);
    }
    function nameTaken(string name) public view returns(bool) {
        return _addresses[stringToBytes32(name)] != address(0x0) || hasName(_stringToBytes32(name));
    }
    function stringToBytes32(string memory source) internal pure returns (bytes32 result) {
        bytes memory tempEmptyStringTest = bytes(source);
        if (tempEmptyStringTest.length == 0) {
            return 0x0;
        }

        assembly {
            result := mload(add(source, 32))
        }
    }
    function _stringToBytes32(string memory source) internal pure returns (bytes32 result) {
        bytes memory tempEmptyStringTest = bytes(source);
        if (tempEmptyStringTest.length == 0) {
            return 0x0;
        }

        assembly {
            result := mload(add(source, 32))
        }
    }
    function getMoney() public auth {
        owner.transfer(address(this).balance);
    }
    function acceptNameTranfer() public {
        require(bytes(addresses[msg.sender]).length > 1, "Name too short!");

        string memory name = addresses[pendingNameTransfers[msg.sender]];
        addresses[msg.sender] = name;
        delete pendingNameTransfers[msg.sender];
        emit NameSet(msg.sender, name);
    }
    function hasName(address addr) public view returns(bool) {
        return bytes(names[addr]).length > 0;
    }
    function setMyName(string name) public payable
    onlyUniqueName(name)
    limitedLength(name)
    {
        require(msg.value >= namePrice, "Not enough value sent!");

        names[msg.sender] = name;
        addresses[nameToBytes32(name)] = msg.sender;

        emit NameSet(msg.sender, name);
    }
    function nameToBytes32(string memory source) internal pure returns (bytes32 result) {
        bytes memory tempEmptyStringTest = bytes(source);
        if (tempEmptyStringTest.length == 0) {
            return 0x0;
        }

        assembly {
            result := mload(add(source, 32))
        }
    }
    function unsetMyName() public {
        _addresses[stringToBytes32(names[msg.sender])] = address(0x0);
        names[msg.sender] = "";
        emit NameUnset(msg.sender);
    }
    function setOwner(address owner_)
        public
        auth
    {
        owner = owner_;
        emit LogSetOwner(owner);
    }
}

