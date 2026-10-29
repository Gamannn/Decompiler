# Palkeoramix decompiler. 
#
#  I failed with these: 
#  - isMarginSetup(address owner)
#  - setupMargin()
#  - getMarginAddress(address owner)
#  All the rest is below.
#

def storage:
  stor0 is uint256 at storage 0
  stor1 is uint128 at storage 1 offset 160
  stor1 is address at storage 1
  stor1 is uint256 at storage 1
  stor4 is array of uint256 at storage 4
  _last_create_address is address at storage 0x10000000000000000000000000000000000000004

def _last_create_address(): # not payable
  return _last_create_address

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def managerPropose(address new_manager): # not payable
  require calldata.size - 4 >= 32
  if caller xor stor0:
      revert with 1
  address(stor1.field_0) = new_manager
  Mask(96, 0, stor1.field_160) = 0

def managerSet(): # not payable
  if caller xor uint256(stor1.field_0):
      revert with 1
  stor4[stor0] = 0
  stor4[uint256(stor1.field_0)] = 1
  stor0 = uint256(stor1.field_0)

def getCapital(address asset, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if not stor4[caller]:
      revert with 1
  if not asset:
      call caller with:
         value amount wei
           gas gas_remaining wei
  else:
      call asset.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, amount
  if not ext_call.success:
      revert with 2
  if asset:
      if not ext_call.return_data[0]:
          revert with 3


