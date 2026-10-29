pragma solidity ^0.4.24;

contract DSAuthority {
    function canCall(
        address src, address dst, bytes4 sig
    ) public view returns (bool);
}

contract NicknameRegistrar {
    DSAuthority  public  authority;
    address      public  owner;
    uint public namePrice = 1 ether / 10;
    mapping (address => string) public names;
    mapping (address => address) public addresses;
    mapping (string => bool) public nameTaken;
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
        require(!nameTaken[name], "Name taken");
        _;
    }
    modifier limitedLength(string s) {
        require(bytes(s).length <= 32, "Name too long");
        _;
    }
    modifier ownedName(address addr) {
        require(hasName(addr), "No name set for this address");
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
    function transferMyName(address newAddress) public payable limitedLength(names[msg.sender]) {
        require(msg.value >= namePrice, "Not enough value sent!");
        require(hasName(msg.sender), "You don't have a name to transfer!");

        names[newAddress] = names[msg.sender];
        delete names[msg.sender];

        emit NameTransferRequested(msg.sender, newAddress, names[newAddress]);
        names[msg.sender] = "";
    }
    function setAuthority(DSAuthority authority_)
        public
        auth
    {
        authority = authority_;
        emit LogSetAuthority(authority);
    }
    function getMoney()
        public
        auth
    {

        owner.transfer(address(this).balance);
    }
    function acceptNameTranfer()
        public
        limitedLength(pendingNameTransfers[msg.sender])
        ownedName(pendingNameTransfers[msg.sender])
    {
        string memory name = pendingNameTransfers[msg.sender];
        delete pendingNameTransfers[msg.sender];

        names[msg.sender] = names[pendingNameTransfers[msg.sender]];
        delete names[pendingNameTransfers[msg.sender]];

        emit NameTransferAccepted(msg.sender, name);
    }
    function hasName(address addr) public view returns(bool) {
        return bytes(names[addr]).length > 0;
    }
    function setMyName(string name) public payable limitedLength(name) onlyUniqueName(name) {
        require(msg.value >= namePrice, "Not enough value sent!");
        addresses[msg.sender] = msg.sender;
        emit NameSet(msg.sender, name);
    }
    function unsetMyName() public ownedName(msg.sender) {
        delete addresses[addresses[msg.sender]];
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

