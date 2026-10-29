pragma solidity ^0.4.11;

contract Authorized {

  function authorized(address addr) returns (bool);

}

contract NameRegistry {
    address public authority;
    address public owner;
    uint public namePrice;
    mapping (string => address) public addresses;
    mapping (address => string) public names;
    mapping (string => address) public pendingNameTransfers;
    mapping (address => bool) public hasName;
    event NameBought(string name);
    event NameSold(string name, address indexed oldOwner, address indexed newOwner);
    modifier onlyAuthorized { if (msg.sender == authority) _; }
    modifier onlyOwner { if (msg.sender == owner) _; }
    event OwnerChanged(address indexed oldOwner);

    function transferMyName(address newOwner) payable {
      require(msg.value >= namePrice, "Not enough value sent!");
      require(hasName[msg.sender], "You don't have a name to transfer!");

      pendingNameTransfers[newOwner] = msg.sender;
      NameSold(names[msg.sender], msg.sender, newOwner);

      delete names[msg.sender];
    }
    function setAuthority(address _authority) onlyAuthorized {
      authority = _authority;
      Authority(authority).setAuthorized(msg.sender, true);
    }
    function nameTaken(string name) constant returns(bool) {
      return addresses[name] != 0x0 || hasName[keccak256(name)];
    }
    function getMoney() onlyOwner external {
      owner.transfer(this.balance);
    }
    function acceptNameTranfer() {

      require(pendingNameTransfers[msg.sender] != 0x0);

      require(bytes(names[msg.sender]).length <= 20);

      string newName = names[msg.sender];
      address oldOwner = pendingNameTransfers[msg.sender];

      delete pendingNameTransfers[msg.sender];

      addresses[newName] = msg.sender;
      hasName[msg.sender] = true;

      NameSold(newName, oldOwner, msg.sender);
    }
    function setMyName(string newName) payable {

      if (nameTaken(newName)) throw;
      if (strlen(newName) > 32) throw;
      if (strlen(newName) < 1) throw;

      if (msg.value < namePrice) throw;

      addresses[newName] = msg.sender;
      NameBought(newName);

    }
    function strlen(string s) constant returns (uint) {
      return bytes(s).length;
    }
    function unsetMyName() {
      string myName = names[msg.sender];
      if (myName == "") return;
      delete pendingNameTransfers[myName];
      NameSold(myName, msg.sender, address(0));
    }
    function setOwner(address _owner) onlyAuthorized {
      owner = _owner;
      OwnerChanged(owner);
    }
}

