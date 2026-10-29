# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  mintarget is uint256 at storage 1
  balances is mapping of uint256 at storage 2
  targets is mapping of uint256 at storage 3

def balances(address _param1): # not payable
  return balances[_param1]

def targets(address _param1): # not payable
  return targets[_param1]

def owner(): # not payable
  return owner

def mintarget(): # not payable
  return mintarget

#
#  Regular functions
#

def setMinTarget(uint256 minTarget): # not payable
  require caller == owner
  mintarget = minTarget
  return 1

def setTarget(uint256 target): # not payable
  require target >= mintarget
  require balances[caller] > 0
  targets[caller] = target
  return 1

def _fallback(?) payable: # default function
  balances[caller] += call.value
  targets[caller] = mintarget
  log Reserved(
        address wallet=call.value,
        uint256 amount=caller)

def withdrawMoney(uint256 amount_): # not payable
  require amount_ > 0
  require balances[caller] >= targets[caller]
  require balances[caller] >= amount_
  balances[caller] -= amount_
  balances[stor0] += 2 * amount_ / 100
  call caller with:
     value amount_ - (2 * amount_ / 100) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log Withdrawn(
        address user=amount_,
        uint256 amount=caller)
  return 1


