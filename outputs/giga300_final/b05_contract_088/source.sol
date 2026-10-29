pragma solidity ^0.4.24;

contract InviteRegistry {
    bytes32 public standard;
    bytes32 public name;
    bytes32 public symbol;
    uint256 public totalSupply;
    uint8 public decimals;
    bool public allowTransactions;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    function transfer(address _to, uint256 _value)public returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

interface IInvite {
  function createInviteName(bytes32 name) external payable returns(uint256 inviteId);
}

contract InviteContract {
    address public owner;
    bool public isLock;
    uint256 private _inviteId;
    mapping(bytes32 => address) public m_nameToAddr;
    mapping(address => uint256) public m_addrToName;
    address public oldInviteAddr;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event TransferBalance(uint256 amount);

    function GetNameByAddr(address addr) public view returns (bytes32){
      if(m_addrToName[addr] != 0){
        return m_addrToName[addr];
      }else{
        return m_nameToAddr[addr];
      }
    }
    function createInviteName(bytes32 name) external payable {

        require(isLock == false, "contract currtent is lock status");
        require(msg.sender != address(0x0), "addr must is not contract");

        require(tx.origin == msg.sender, "msg.sender must equal tx.origin");

        require(msg.value == _inviteId);

        require(checkUp(msg.sender, name) == 0, "current name has been used on name");

        m_nameToAddr[name] = msg.sender;
        m_addrToName[msg.sender] = _inviteId;

        emit OwnershipTransferred(address(0), msg.sender);
    }
    function updateLock(bool _newStatus) external onlyOwner {
      require(isLock != _newStatus, " updateLock new status == old status");
      isLock = _newStatus;
    }
    function GetAddressByName(bytes32 _name) public view returns (address){
        if(m_nameToAddr[_name] != address(0)){
            return m_nameToAddr[_name];
        }else{
            return InviteRegistry(oldInviteAddr).GetAddressByName(_name);
        }
    }
    function checkUp(address addr, bytes32 name) public view returns(uint256){
      if(m_nameToAddr[name] == address(0)){
        return 1;
      }else if(m_addrToName[addr] == 0){
        return 2;
      }else{
        uint256 ret = IInvite(oldInviteAddr).checkUp.value(0)(name, addr);
        if(ret != 0){
          return ret;
        }
      }
      return 0;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
    function transferToOwner() external onlyOwner {
        require(msg.sender.code.length == 0, "addr must is not contract");
        require(tx.origin == msg.sender, "msg.sender must eq tx.origin");

        uint256 balance = this.balance;
        owner.transfer(balance);

        emit TransferBalance(balance);
    }
}

