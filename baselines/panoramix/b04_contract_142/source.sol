# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  message is array of uint256 at storage 1
  stor2 is bool at storage 2
  stor2 is uint256 at storage 2
  stor2 is uint256 at storage 2 offset 1
  priceInWei is uint256 at storage 2
  maxLength is uint256 at storage 3

def priceInWei(): # not payable
  return priceInWei

def owner(): # not payable
  return owner

def maxLength(): # not payable
  return maxLength

def message(): # not payable
  return message[0 len message.length]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def withdraw(address _token, uint256 _amount): # not payable
  require caller == owner
  require eth.balance(this.address) >= _amount
  require _token
  call _token with:
     value _amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def set(string _nick) payable: 
  require call.value >= priceInWei
  require _nick.length <= maxLength
  log MessageSet(
        string message=Array(len=_nick.length, data=_nick[all]),
        uint256 priceInWei=priceInWei,
        uint256 newPriceInWei=2 * priceInWei,
        address payer=caller)
  bool(stor2.field_0) = 0
  uint255(stor2.field_1) = uint255(stor2.field_0)
  message.length = (2 * _nick.length) + 1
  s = 0
  idx = _nick + 36
  while _nick + _nick.length + 36 > idx:
      message[s] = cd[idx]
      s = s + 1
      idx = idx + 32
      continue 
  idx = Mask(251, 0, _nick.length + 31) >> 5
  while message.length + 31 / 32 > idx:
      message[idx] = 0
      idx = idx + 1
      continue 


