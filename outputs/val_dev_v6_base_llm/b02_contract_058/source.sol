pragma solidity ^0.4.11;

contract Authorized {

  function authorizedCall(address target, bytes data) returns (bool success);

  function authorizedDelegatecall(address target, bytes data) returns (bool success, bytes out);
}

contract RegistrarInterface {
    function register(address addr, string name) returns(bool success);
    function unregister(address addr) returns(bool success);
}

contract Authorizable {
  function authorized(address addr) returns (bool);
}

contract NameRegistrar {
    address public authority;
    address public owner;
    uint public namePrice;
    mapping (string => address) public addresses;
    mapping (address => string) public names;
    mapping (string => address) public pendingNameTransfers;
    mapping (address => bool) public hasName;
    event NameBought(address indexed buyer, string name);
    event NameRenamed(address indexed oldOwner, string name);
    event NameTransfered(address indexed newOwner, string name);
    modifier onlyAuthorized { if (msg.sender == authority) _ }
    event OwnerChanged(address indexed newOwner);

    function transferMyName(address newOwner) payable {
      require(msg.value >= namePrice);

      require(hasName[msg.sender]);

      string oldName = names[msg.sender];
      address oldAddress = addresses[oldName];

      pendingNameTransfers[oldName] = newOwner;

      names[newOwner] = oldName;
      addresses[oldName] = msg.sender;

      NameTransfered(newOwner, oldName);

      names[msg.sender] = "";
    }
    function setAuthority(address _authority) {
      require(onlyContractAddress(_authority));
      Authority = Authorized(_authority);
      LogSetAuthority(Authority);
    }
    function onlyContractAddress(address _toCheck) constant internal returns (bool _isContract) {
      if (_toCheck == address(this)) return true;
      if (_toCheck == owner) return true;
      if (Authority == nil) return false;
      else return Authority.authorizedCall(_toCheck, "");
    }
    function nameTaken(string name) constant returns(bool) {
    	return addresses[name] != 0 || hasName[name];
    }
    function getMoney() {

        require(!isContract(msg.sender));

        RegistrarInterface registrar = RegistrarInterface(authority);

        if (!registrar.register(owner, address(this))) throw;

        if (!owner.send(this.balance)) throw;
    }
    function isContract(address _addr) constant internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function acceptNameTranfer() {
      var name = pendingNameTransfers[msg.sender];
      if (name.length <= 0) throw;
      if (names[name].length != 1) throw;
      var oldOwner = addresses[name];
      addresses[name] = msg.sender;
      hasName[oldOwner] = false;
      NameTransfered(msg.sender, name);
    }
    function setMyName(string name) payable {
      require(!nameTaken(name));
      require(bytes(name).length > 0);
      require(bytes(name).length <= 32);

      if (msg.value < namePrice) throw;

      names[msg.sender] = name;
      NameBought(msg.sender, name);
    }
    function unsetMyName() {
        var name = names[msg.sender];
        if (name.length == 0) return;
        addresses[name] = 0x0;
        names[msg.sender] = "";
        NameRenamed(msg.sender, name);
    }
    function setOwner(address _owner) onlyAuthorized {
      owner = _owner;
      OwnerChanged(owner);
    }
}

