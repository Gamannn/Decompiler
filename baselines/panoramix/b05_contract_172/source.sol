# Palkeoramix decompiler. 

const name = 'AUSCOIN'
const decimals = 18
const version = '1.0'
const MAX_SUPPLY = (17500 * 10^18 * 3600)

def storage:
  owner is address at storage 1
  symbol is array of uint256 at storage 2
  totalSupply is uint256 at storage 3
  balanceOf is mapping of uint256 at storage 4
  allowance is mapping of uint256 at storage 5

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  log GetETH(
        address _from=call.value,
        uint256 _value=caller)

def etherProceeds(): # not payable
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

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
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


