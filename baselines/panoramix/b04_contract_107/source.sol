# Palkeoramix decompiler. 

const name = 'CTokenGB'
const decimals = 6
const symbol = 'CTGB'
const decr = 0
const INITIAL_SUPPLY = 21 * 10^14
const FREE_SUPPLY = 10^14

def storage:
  balanceOf is mapping of uint256 at storage 0
  totalSupply is uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  owner is address at storage 3
  nextFreeCount is uint256 at storage 4
  stor5 is mapping of uint8 at storage 5

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def nextFreeCount(): # not payable
  return nextFreeCount

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def renounceOwnership(): # not payable
  require caller == owner
  log OwnershipRenounced(address previousOwner=owner)
  owner = 0

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def safeWithdrawal(uint256 _value): # not payable
  require caller == owner
  if _value:
      call owner with:
         value _value wei
           gas 2300 * is_zero(value) wei
  else:
      call owner with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
  require ext_call.success

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require allowance[caller][address(_spender)] + _addedValue >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def decreaseApproval(address _spender, uint256 _subtractedValue): # not payable
  if _subtractedValue <= allowance[caller][address(_spender)]:
      allowance[caller][address(_spender)] -= _subtractedValue
  else:
      allowance[caller][address(_spender)] = 0
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  if not stor5[caller]:
      stor5[caller] = 1
      require balanceOf[address(this.address)] >= nextFreeCount
      require balanceOf[caller] + nextFreeCount > balanceOf[caller]
      require nextFreeCount <= balanceOf[address(this.address)]
      balanceOf[address(this.address)] -= nextFreeCount
      require balanceOf[caller] + nextFreeCount >= balanceOf[caller]
      balanceOf[caller] += nextFreeCount
      log Transfer(
            address from=nextFreeCount,
            address to=this.address,
            uint256 value=caller)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


