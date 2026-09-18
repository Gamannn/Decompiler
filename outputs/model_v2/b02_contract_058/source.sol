pragma solidity ^0.4.18;

contract NameRegistry {
    address public authority;
    address public owner;
    uint public namePrice;
    mapping (string => address) public names;
    mapping (address => string) public addresses;
    mapping (string => address) public pendingNameTransfers;
    mapping (address => bool) public hasName;
    event SetName(address indexed _owner, string _name);
    event UnsetName(address indexed _owner, string _name);
    modifier onlyAuthority {
        require(msg.sender == authority);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setAuthority(address _authority) external onlyOwner {
        authority = _authority;
        Authority(authority).setOwner(owner);
    }
    function nameTaken(string _name) constant returns(bool) {
        return names[_name] != 0x0 && hasName[addresses[_name]];
    }
    function getMoney() external {
        require(hasName[msg.sender]);
        owner.transfer(this.balance);
    }
    function unsetMyName() external {
        if (!hasName[msg.sender]) return;
        delete hasName[msg.sender];
        UnsetName(msg.sender, addresses[msg.sender]);
    }
    function setOwner(address _newOwner) external onlyOwner {
        owner = _newOwner;
        SetName(_newOwner, "");
    }
}

// dropped 2 malformed fragment(s) from the model output
