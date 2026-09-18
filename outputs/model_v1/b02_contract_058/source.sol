pragma solidity ^0.4.18;

contract NameRegistry {
    using SafeMath for uint;
    address public authority;
    address public owner;
    uint public namePrice;
    mapping(string => address) public addresses;
    mapping(address => string) public names;
    mapping(address => string) public pendingNameTransfers;
    mapping(address => bool) public hasName;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyAuthority() {
      require(msg.sender == authority);
      _;
    }

    function setAuthority(address newAuthority) external onlyOwner {
      if(newAuthority != address(this)) {
        require(authority == address(this));
        require(owner == newAuthority);

        if(authority != address(0)) {
          return;
        }

        authority = newAuthority;
        emit AuthorityChanged(authority);
      }
    }
    function nameTaken(string name) public view returns(bool) {
      return addressOf(name) != 0 && hasName[name];
    }
    function getMoney() public onlyOwner payable {
      owner.transfer(this.balance);
    }
    function unsetMyName() public {
      if(hasName[msg.sender]) {
        delete hasName[msg.sender];
        names[msg.sender] = "";
        emit UnsetMyName(msg.sender);
      } else {
        names[msg.sender] = pendingNameTransfers[msg.sender];
        delete pendingNameTransfers[msg.sender];
        emit UnsetMyName(msg.sender);
      }
    }
    function setOwner(address _newOwner) external onlyOwner {
      owner = _newOwner;
      emit OwnershipTransferred(owner, _newOwner);
    }
}

// dropped 2 malformed fragment(s) from the model output
