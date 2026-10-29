# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  symbol is array of uint256 at storage 1
  name is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  remainingSupply is uint256 at storage 6
  balanceOf is mapping of uint256 at storage 7
  allowance is mapping of uint256 at storage 8

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def remainingSupply(): # not payable
  return remainingSupply

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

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

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount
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

def mint(address _to, uint256 _amount): # not payable
  require caller == owner
  require _to
  require _amount <= balanceOf[address(this.address)]
  require _amount <= balanceOf[address(this.address)]
  balanceOf[address(this.address)] -= _amount
  require balanceOf[address(_to)] + _amount >= balanceOf[address(_to)]
  balanceOf[address(_to)] += _amount
  log Transfer(
        address from=_amount,
        address to=caller,
        uint256 value=_to)
  remainingSupply = balanceOf[address(this.address)]
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount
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


