# Palkeoramix decompiler. 

def storage:
  paused is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  owner is address at storage 0
  accountToBoughtNum is mapping of uint256 at storage 1
  totalSupplyForPresale is uint256 at storage 2
  accountBuyLimit is uint256 at storage 3
  remainPackage is uint256 at storage 4

def remainPackage(): # not payable
  return remainPackage

def paused(): # not payable
  return bool(paused)

def owner(): # not payable
  return owner

def accountToBoughtNum(address _param1): # not payable
  return accountToBoughtNum[_param1]

def totalSupplyForPresale(): # not payable
  return totalSupplyForPresale

def accountBuyLimit(): # not payable
  return accountBuyLimit

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def unpause(): # not payable
  require caller == owner
  require paused
  stor0 = 0
  log Unpause()

def pause(): # not payable
  require caller == owner
  require not paused
  stor0 = 1
  log Pause()

def withdrawETH(): # not payable
  require caller == owner
  call owner with:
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

def buyPresale() payable: 
  require not paused
  require accountToBoughtNum[caller] + 1 < accountBuyLimit
  require remainPackage > 0
  require call.value >= (10^16 * -remainPackage + 10000 / 500) + 2 * 10^16
  accountToBoughtNum[caller]++
  remainPackage--
  log BuyPresale(address account=caller)


