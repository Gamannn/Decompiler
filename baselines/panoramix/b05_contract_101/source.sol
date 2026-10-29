# Palkeoramix decompiler. 

const name = 'PotaToken'
const decimals = 6
const symbol = 'POTATO'

def storage:
  totalSupply is uint256 at storage 0
  stor1 is uint256 at storage 1
  owner is address at storage 2
  balanceOf is mapping of uint256 at storage 3
  allowance is mapping of uint256 at storage 4

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def disable(): # not payable
  require owner == caller
  stor1 = block.timestamp

def enable(): # not payable
  require owner == caller
  stor1 = block.timestamp + (168 * 24 * 3600)

def withdraw(): # not payable
  require owner == caller
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def _fallback(?) payable: # default function
  require block.timestamp < stor1
  totalSupply += call.value / 10^15
  balanceOf[caller] += call.value / 10^15

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  if balanceOf[caller] < amount:
      return 0
  if amount <= 0:
      return 0
  if balanceOf[address(recipient)] + amount <= balanceOf[address(recipient)]:
      return 0
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if balanceOf[address(sender)] < amount:
      return 0
  if allowance[address(sender)][caller] < amount:
      return 0
  if amount <= 0:
      return 0
  if balanceOf[address(recipient)] + amount <= balanceOf[address(recipient)]:
      return 0
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


