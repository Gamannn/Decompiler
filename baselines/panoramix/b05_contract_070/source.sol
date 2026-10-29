# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0

def owner(): # not payable
  return owner

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def sendToMe(): # not payable
  require caller == owner
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def sendTokensToMe(address token, uint256 amount): # not payable
  require caller == owner
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, amount
  require ext_call.success


