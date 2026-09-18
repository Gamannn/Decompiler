pragma solidity ^0.4.18;

contract NameRegistrar {
    address public authority;
    address public owner;
    uint public namePrice;
    mapping(string => address) public addresses;
    mapping(address => string) public names;
    mapping(string => address) public pendingNameTransfers;
    mapping(address => bool) public hasName;
    event NameRegistered(string name);
    event NameRenewed(string name);
    event NameTransferRequested(string name, address from, address to);
    event NameAccepted(string name, address from, address to);
    modifier onlyAuthority {
        require(msg.sender == authority);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setAuthority(address newAuthority) public onlyOwner {
        authority = newAuthority;
        Authority(newAuthority).setRegistrar(this);
    }
    function nameTaken(string name) public view returns(bool) {
        return addresses[keccak256(name)] != 0x0 || hasName[name];
    }
    function getMoney() external {

        require(!hasName[msg.sender]);

        owner.transfer(this.balance);
    }
    function acceptNameTranfer() external {

        if (!hasName[msg.sender]) throw;
        if (names[msg.sender].length <= 1) throw;

        var name = names[msg.sender];
        var oldAddress = addresses[name];

        if (oldAddress != msg.sender) throw;

        hasName[oldAddress] = false;
        addresses[name] = msg.sender;
        hasName[msg.sender] = true;
    }
    function unsetMyName() external {
        if (hasName[msg.sender]) {
            delete hasName[msg.sender];
            unsetName(names[msg.sender]);
            NameUnset(names[msg.sender], msg.sender);
        } else {
            unsetName("");
        }

        function unsetName(string name) internal {
            if (names[addresses[name]] == name) {
                names[addresses[name]] = "";
            }
            addresses[name] = address(0);
        }

        function NameUnset(string name, address sender) internal;
    }
    function setOwner(address newOwner) public onlyOwner {
        owner = newOwner;
        OwnerChanged(newOwner);
    }
}

// dropped 2 malformed fragment(s) from the model output
