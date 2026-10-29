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
    mapping (string => address) public addresses;
    mapping (address => string) public pendingNameTransfers;
    mapping (string => bool) public nameTaken;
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
        require(!hasName[msg.sender], "You already have a nickname.");
        require(nameTaken[name] == false, "Nickname is taken.");
        _;
    }
    modifier onlyPaid() {
        require(msg.value >= namePrice, "Not enough value sent.");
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
        require(hasName[msg.sender], "You don't have a name to transfer!");
        pendingNameTransfers[newOwner] = names[msg.sender];
        emit NameTransferRequested(msg.sender, newOwner, names[msg.sender]);
        names[msg.sender] = "";
    }
    function setAuthority(DSAuthority authority_)
        public
        auth
    {
        authority = authority_;
        emit LogSetAuthority(authority);
    }
    function getMoney() public auth {
        owner.transfer(address(this).balance);
    }
    function acceptNameTranfer() public {
        string memory name = pendingNameTransfers[msg.sender];
        require(bytes(name).length > 0, "Name too long!");
        require(bytes(name).length <= 31, "Name too short!");

        address oldAddress = addresses[name];

        store(names[msg.sender], addresses[msg.sender]);
        store(names[msg.sender], oldAddress);

        emit NameTransferAccepted(msg.sender, name);

        unstore(pendingNameTransfers[msg.sender]);

        if (oldAddress != address(0)) {
            emit NameUnset(oldAddress);
        }

        if (names[msg.sender] != "") {
            emit NameSet(addresses[names[msg.sender]], names[msg.sender]);
        }
    }
    function store(string storage ref, address val) internal {
        names[ref] = val;
        addresses[val] = ref;
    }
    function unstore(string storage ref) internal {
        names[ref] = "";
        delete addresses[addresses[ref]];
    }
    function hasName(address addr) public view returns(bool) {
        return bytes(names[addr]).length > 0;
    }
    function setMyName(string name) public payable uniqueName onlyPaid {
        addresses[names[msg.sender]] = address(0);

        names[msg.sender] = name;
        addresses[name] = msg.sender;

        emit NameSet(msg.sender, name);
    }
    function uniqueName(string name) public view returns(bool) {
        return !hasName[msg.sender] && !nameTaken[name];
    }
    function unsetMyName() public {
        string memory name = names[msg.sender];
        if(bytes(name).length != 0) {
            nameTaken[name] = false;
        }

        super.unsetMyName();
    }
    function setOwner(address owner_)
        public
        auth
    {
        owner = owner_;
        emit LogSetOwner(owner);
    }
}
