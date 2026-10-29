# Palkeoramix decompiler. 

const BASEPRICE = 10^16

def storage:
  owner is address at storage 0
  currentPrice is uint256 at storage 1
  message is array of uint256 at storage 2

def owner(): # not payable
  return owner

def currentPrice(): # not payable
  return currentPrice

def message(): # not payable
  return message[0 len message.length].field_0

#
#  Regular functions
#

def _fallback(?): # not payable, default function
  revert

def withdraw() payable: 
  require owner == caller
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transferOwnership(address newOwner): # not payable
  require owner == caller
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def removeMessage(): # not payable
  require owner == caller
  bool(message.length) = 0
  message.length.field_1 = 0
  message.length.field_8 = mem[128 len 31]
  idx = 0
  while message.length + 31 / 32 > idx:
      message[idx].field_0 = 0
      idx = idx + 1
      continue 

def putMessage(string message) payable: 
  require call.value >= currentPrice
  if call.value > currentPrice:
      call caller with:
         value call.value - currentPrice wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
  currentPrice += 10^16
  require message.length <= 255
  message[].field_0 = Array(len=message.length, data=message[all])


