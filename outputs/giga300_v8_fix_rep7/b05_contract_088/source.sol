pragma solidity ^0.4.24;

contract current is lock status");
    require(msg.sender.code.length > 0, "address must is contract");
    require(tx.origin != msg.sender, "msg.sender must equal tx.origin");

    require(msg.value == _count);

    if(checkUp(msg.sender, name) != 0){
        revert("current name has been used or current name none");
    }

contract InviteContract {
    address public owner;
    bool public isLock = false;
    uint256 private _count = 0;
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

    function GetNameByAddr(address addr) view returns(bytes32){
        if(m_addrToName[addr] == ""){
            return oldInviteAddr.call(bytes4(keccak256("m_addrToName(address)")), addr).bytes32At(0);
        }else{
            return m_addrToName[addr];
        }
    }
    function updateLock(bool bNewState) external onlyOwner{
        require(isLock != bNewState,"updateLock new status == old status");
        isLock = bNewState;
    }
    function GetAddressByName(bytes32 name) view returns (address){
        if(m_nameToAddr[name] == address(0)){
            return GetAddressByNameFromOld(name);
        }else{
            return m_nameToAddr[name];
        }
    }
    function GetAddressByNameFromOld(bytes32 name) view internal returns (address){
        return InviteContract(oldInviteAddr).GetAddressByName(name);
    }
    function checkUp(address addr, bytes32 name) public view returns(uint8){
        if(m_nameToAddr[name] == address(0)){
            return 1;
        }else if(m_addrToName[addr] == 0){
            return 2;
        }

        InviteContract ic = InviteContract(oldInviteAddr);

        if(ic.checkUp(addr, name) != 0){
            return 0;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner == address(0)) {
        revert();
      }
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function transferToOwner() external onlyOwner{
        uint size = extcodesize(msg.sender);
        require(size <= 0,"address must is not contract");
        require(tx.origin != msg.sender,"msg.sender must equal tx.origin");

        uint balance = address(this).balance;
        owner.transfer(balance);

        emit LogTransferBalance(balance);
    }
    function extcodesize(address addr) view returns(uint){
        uint size;
        assembly{size := extcodesize(addr)}
        return size;
    }
}


// dropped 1 malformed fragment(s) from the model output
