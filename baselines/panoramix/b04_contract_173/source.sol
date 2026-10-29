# Palkeoramix decompiler. 

def storage:
  doomsday is uint256 at storage 0
  stor1 is address at storage 1
  saviorAddress is address at storage 2
  blessings is uint256 at storage 3
  tithes is uint256 at storage 4
  lifePoints is uint256 at storage 5

def blessings(): # not payable
  return blessings

def doomsday(): # not payable
  return doomsday

def lifePoints(): # not payable
  return lifePoints

def tithes(): # not payable
  return tithes

def savior(): # not payable
  return saviorAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def WithdrawTithes(): # not payable
  tithes = 0
  call stor1 with:
     value tithes wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def ClaimBlessings(): # not payable
  require saviorAddress == caller
  require block.timestamp > doomsday
  blessings = 0
  call saviorAddress with:
     value blessings wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def ExtendLife() payable: 
  require call.value >= 10^15
  require block.timestamp <= doomsday
  blessings += 8 * call.value / 10
  tithes += 2 * call.value / 10
  saviorAddress = caller
  doomsday = block.timestamp + 1800
  lifePoints++


