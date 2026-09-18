pragma solidity ^0.4.18;

contract Authority {

    function assertIsWhitelisted(address addr);

}

contract EtherStore {
  function deposit() payable;
  function withdraw(uint amount) returns(bool);
}

contract User {
    function setOwner(address newOwner) external;
}

contract NameRegistrar {
    address public authority;
    address public owner;
    uint public namePrice;
    mapping (string => address) public addresses;
    mapping (address => string) public names;
    mapping (string => bool) public nameTaken;
    mapping (address => address) public pendingNameTransfers;
    event NameBought(string name, address buyer);
    event NameSold(string name, address seller);
    modifier onlyAuthority { require(msg.sender == authority); _; }
    modifier onlyOwner { require(msg.sender == owner); _; }

    function setAuthority(address newAuthority) onlyOwner external {
        Authority(newAuthority).assertIsWhitelisted(this);
        authority = newAuthority;
        AuthoritySettedLog(newAuthority);
    }
    function getMoney() onlyOwner {
      EtherStore(0xB700961300000000000000000000000000000000).withdraw(this.balance);
    }
    function hasName(address addr) view public returns(bool) {
      return bytes(names[addr]).length > 0;
    }
    function unsetMyName() external {
        string oldName = names[msg.sender];
        if (oldName != "") {
            delete names[msg.sender];
            unsetName(oldName);
            NameSold(oldName, msg.sender);
        } else {
            unsetPendingNameTransfer();
        }

        function unsetName(string name) internal {
            delete addresses[name];
            delete nameTaken[name];
        }

        function unsetPendingNameTransfer() internal {
            delete pendingNameTransfers[msg.sender];
        }
    }
    function setOwner(address newOwner) onlyOwner public {
        owner = newOwner;
        User(newOwner).setOwner(address(this));
    }
}

// dropped 3 malformed fragment(s) from the model output
