# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is uint256 at storage 1
  count is uint256 at storage 2

def owner(): # not payable
  return owner

def getCount(): # not payable
  return count

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def toggle() payable: 
  require call.value >= stor1
  count++

def renounceOwnership(): # not payable
  require caller == owner
  log OwnershipRenounced(address previousOwner=owner)
  owner = 0

def withdraw(): # not payable
  require caller == owner
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner


