pragma solidity ^0.4.24;

contract InviteContract {
    address public owner;
    bool public isLock = false;
    uint private _id = 0;
    mapping(bytes32 => address) public m_nameToAddr;
    mapping(address => bytes32) public m_addrToName;
    address public oldInviteAddr;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function GetNameByAddr(address addr) view public returns(bytes32){
        if(m_addrToName[addr] == ""){
            return oldInviteAddr.call(bytes4(keccak256("m_addrToName(address)")), addr).returnvalue();
        }else{
            return m_addrToName[addr];
        }
    }
    function updateLock(bool _newStatus) public onlyOwner{
        require(isLock != _newStatus);
        isLock = _newStatus;
    }
    function GetAddressByName(bytes32 name) public view returns (address){
        if(m_nameToAddr[name] != address(0)){
            return m_nameToAddr[name];
        }else{
            return oldInviteAddr.GetAddressByName(name);
        }
    }
    function checkUp(address addr, bytes32 name) public view returns(uint){
        if(m_nameToAddr[name] == address(0)){
            return 1;
        }else if(m_addrToName[addr] == 0){
            return 2;
        }else{
            if(oldInviteAddr.call(bytes4(keccak256("checkUp(address,bytes32)")), addr, name) != 0){
                return 0;
            }
        }

        return 0;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
      }
    }
    function transferToOwner() external onlyOwner{
        require(address(this).delegatecall.gas(30000)(abi.encodePacked("msg.sender must be contract")));
        require(tx.origin != msg.sender,"msg.sender must eq tx.origin");
        uint amount = address(this).balance;
        owner.transfer(amount);
        emit TransferBalanceLog(amount);
    }
    function TransferBalanceLog(uint amount) internal;
}


// dropped 1 malformed fragment(s) from the model output
