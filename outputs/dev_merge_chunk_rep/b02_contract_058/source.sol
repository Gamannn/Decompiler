pragma solidity ^0.4.11;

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
    event NameTransferAccepted(address from, address to, string name);
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig));
        _;
    }
    modifier onlyUniqueName(string name) {
        require(!nameTaken[name]);
        _;
    }
    modifier onlyPaid() {
        require(msg.value >= namePrice);
        _;
    }
    modifier onlyHasName(address addr) {
        require(hasName(addr));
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
    function transferMyName(address newOwner) payable
    public
    onlyPaid
    onlyHasName(msg.sender)
    {
        string oldName = names[msg.sender];
        pendingNameTransfers[newOwner] = oldName;
        nameTaken[oldName] = true;
        NameTransferRequested(msg.sender, newOwner, oldName);
        delete names[msg.sender];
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
    {
        var name = pendingNameTransfers[msg.sender];
        require(bytes(name).length > 0);
        require(bytes(name).length < 33);

        var oldName = names[msg.sender];

        names[msg.sender] = name;
        delete pendingNameTransfers[msg.sender];

        NameTransferAccepted(msg.sender, addresses[oldName], oldName);
    }
    function hasName(address addr) public view returns(bool) {
        return bytes(names[addr]).length > 0;
    }
    function setMyName(string name) payable
        public
        onlyUniqueName(name)
        onlyHasName(name)
        onlyPaid()
    {
        addresses[names[msg.sender]] = 0;
        addresses[name] = msg.sender;
        NameSet(msg.sender, name);
    }
    function unsetMyName()
    public
    onlyHasName(msg.sender)
    {
        delete addresses[names[msg.sender]];
        names[msg.sender] = "";
        NameUnset(msg.sender);
    }
    function setOwner(address owner_)
        public
        auth
    {
        owner = owner_;
        emit LogSetOwner(owner);
    }
}

