# Palkeoramix decompiler. 

const name = 'Netsolar'
const decimals = 0
const symbol = 'NSN'
const INITIAL_SUPPLY = 3 * 10^9

def storage:
  owner is address at storage 0
  stor1 is uint256 at storage 1
  showMyTokenBalance is mapping of uint256 at storage 2
  stor3 is address at storage 3
  allowance is mapping of uint256 at storage 4
  stor5 is uint256 at storage 5

def balanceOf(address account): # not payable
  return showMyTokenBalance[address(account)]

def owner(): # not payable
  return owner

def showMyTokenBalance(address addr): # not payable
  return showMyTokenBalance[address(addr)]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def totalSupply(): # not payable
  return (stor1 - showMyTokenBalance[0])

def NSN(address wallet): # not payable
  require caller == owner
  stor3 = wallet
  stor1 = 3 * 10^9
  showMyTokenBalance[address(wallet)] = 3 * 10^9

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

def _fallback(?) payable: # default function
  require stor5
  showMyTokenBalance[caller] += call.value / stor5
  log Transfer(
        address from=(call.value / stor5),
        address to=0,
        uint256 value=caller)

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require amount <= showMyTokenBalance[caller]
  require amount <= showMyTokenBalance[caller]
  showMyTokenBalance[caller] -= amount
  require amount + showMyTokenBalance[recipient] >= showMyTokenBalance[recipient]
  showMyTokenBalance[address(recipient)] = amount + showMyTokenBalance[recipient]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def pullBack(address wallet, address buyer, uint256 tokenAmount): # not payable
  require caller == owner
  require tokenAmount >= showMyTokenBalance[address(buyer)]
  require tokenAmount + showMyTokenBalance[address(buyer)] >= showMyTokenBalance[address(buyer)]
  showMyTokenBalance[address(buyer)] += tokenAmount
  require tokenAmount + showMyTokenBalance[wallet] >= showMyTokenBalance[wallet]
  showMyTokenBalance[address(wallet)] = tokenAmount + showMyTokenBalance[wallet]
  log Transfer(
        address from=tokenAmount,
        address to=buyer,
        uint256 value=wallet)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount <= showMyTokenBalance[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= showMyTokenBalance[address(sender)]
  showMyTokenBalance[address(sender)] -= amount
  require amount + showMyTokenBalance[recipient] >= showMyTokenBalance[recipient]
  showMyTokenBalance[address(recipient)] = amount + showMyTokenBalance[recipient]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


