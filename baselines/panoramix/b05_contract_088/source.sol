# Palkeoramix decompiler. 

def storage:
  isLock is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  owner is address at storage 0
  stor2 is uint256 at storage 2
  m_nameToAddr is mapping of address at storage 3
  m_addrToName is mapping of uint256 at storage 4
  oldInviteAddr is address at storage 5

def isLock(): # not payable
  return bool(isLock)

def owner(): # not payable
  return owner

def oldInviteAddr(): # not payable
  return oldInviteAddr

def m_nameToAddr(bytes32 _param1): # not payable
  return m_nameToAddr[_param1]

def m_addrToName(address _param1): # not payable
  return m_addrToName[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def transferOwnership(address newOwner): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'only owner can call this function'
  if newOwner:
      owner = newOwner

def updateLock(bool b): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'only owner can call this function'
  if bool(isLock) == b:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, ' updateLock new status == old status'
  stor0 = Mask(96, 0, b)

def GetAddressByName(bytes32 name): # not payable
  require ext_code.size(oldInviteAddr)
  call oldInviteAddr.GetAddressByName(bytes32 name) with:
       gas gas_remaining wei
      args name
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      return m_nameToAddr[name]
  return ext_call.return_data[12 len 20]

def GetNameByAddr(address addr): # not payable
  require ext_code.size(oldInviteAddr)
  call oldInviteAddr.m_addrToName(address _param1) with:
       gas gas_remaining wei
      args addr
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      return m_addrToName[address(addr)]
  return ext_call.return_data[0]

def transferToOwner(): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'only owner can call this function'
  if ext_code.size(caller) > 0:
      revert with 0, 'address must is not contract'
  if tx.origin != caller:
      revert with 0, 'msg.sender must equipt tx.origin'
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log transferToOwnerEvent(uint256 price=eth.balance(this.address))

def checkUp(address addr, bytes32 name): # not payable
  if m_nameToAddr[name]:
      return 1
  if m_addrToName[address(addr)]:
      return 2
  require ext_code.size(oldInviteAddr)
  call oldInviteAddr.checkUp(address addr, bytes32 name) with:
       gas gas_remaining wei
      args address(addr), name
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[31 len 1]:
      return 0
  return ext_call.return_data[31 len 1]

def createInviteName(bytes32 name) payable: 
  if isLock:
      revert with 0, 'contract current is lock status'
  if ext_code.size(caller) > 0:
      revert with 0, 'address must is not contract'
  if tx.origin != caller:
      revert with 0, 'msg.sender must equipt tx.origin'
  require call.value == stor2
  if m_nameToAddr[name]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  'current name has been used or current address has been one name'
  if m_addrToName[caller]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  'current name has been used or current address has been one name'
  require ext_code.size(oldInviteAddr)
  call oldInviteAddr.checkUp(address addr, bytes32 name) with:
       gas gas_remaining wei
      args caller, name
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[31 len 1]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  'current name has been used or current address has been one name'
  m_nameToAddr[name] = caller
  m_addrToName[caller] = name
  log createInviteNameEvent(
        address addr=caller,
        bytes32 name=name)


