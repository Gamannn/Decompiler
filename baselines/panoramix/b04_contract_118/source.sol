# Palkeoramix decompiler. 

const name = 'Bitron coin'
const decimals = 18
const symbol = 'BTO'

def storage:
  _totalsupply is uint256 at storage 0
  owner is address at storage 1
  _price_tokn is uint256 at storage 2
  stor3 is uint256 at storage 3
  stor6 is uint8 at storage 6
  stor6 is address at storage 6 offset 8
  postico_startdate is uint256 at storage 7
  stor8 is uint256 at storage 8
  stor9 is uint256 at storage 9
  priceFactor is uint256 at storage 10
  balanceOf is mapping of uint256 at storage 11
  allowance is mapping of uint256 at storage 12
  bonus is uint256 at storage 14
  stage is uint8 at storage 15

def totalSupply(): # not payable
  return _totalsupply

def _price_tokn(): # not payable
  return _price_tokn

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def bonus(): # not payable
  return bonus

def owner(): # not payable
  return owner

def postico_startdate(): # not payable
  return postico_startdate

def _totalsupply(): # not payable
  return _totalsupply

def stage(): # not payable
  require stage <= 3
  return stage

def allowance(address owner, address spender): # not payable
  require owner
  require spender
  return allowance[address(owner)][address(spender)]

def priceFactor(): # not payable
  return priceFactor

#
#  Regular functions
#

def PauseICO(): # not payable
  require caller == owner
  uint8(stor6.field_0) = 1

def ResumeICO(): # not payable
  require caller == owner
  uint8(stor6.field_0) = 0

def setpricefactor(uint256 newPricefactor): # not payable
  require caller == owner
  priceFactor = newPricefactor

def drain(): # not payable
  require caller == owner
  call address(stor6.field_8) with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  require spender
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def start_POSTICO(): # not payable
  require caller == owner
  require stage <= 3
  require not stage
  stage = 1
  uint8(stor6.field_0) = 0
  stor9 = 20000000 * 10^18
  balanceOf[address(this.address)] = stor9
  postico_startdate = block.timestamp
  stor8 = block.timestamp + (2160 * 24 * 3600)
  _price_tokn = 5
  log Transfer(
        address from=stor9,
        address to=0,
        uint256 value=this.address)

def end_ICO(): # not payable
  require caller == owner
  stage = 3
  require balanceOf[stor1] + balanceOf[address(this.address)] >= balanceOf[stor1]
  balanceOf[stor1] += balanceOf[address(this.address)]
  balanceOf[address(this.address)] = 0
  log Transfer(
        address from=balanceOf[address(this.address)],
        address to=this.address,
        uint256 value=owner)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  require balanceOf[address(newOwner)] + balanceOf[stor1] >= balanceOf[address(newOwner)]
  balanceOf[address(newOwner)] += balanceOf[stor1]
  balanceOf[stor1] = 0
  owner = newOwner
  log Transfer(
        address from=balanceOf[address(newOwner)],
        address to=caller,
        uint256 value=newOwner)

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require balanceOf[caller] >= amount
  require amount >= 0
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
  require balanceOf[address(sender)] >= amount
  require allowance[address(sender)][caller] >= amount
  require amount >= 0
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require stage <= 3
  require stage != 3
  require not uint8(stor6.field_0)
  require owner != caller
  if not priceFactor:
      if call.value:
          require call.value
          require not 0 / call.value
      require _price_tokn
      stor3 = 0 / _price_tokn
  else:
      require priceFactor
      require 100 * priceFactor / priceFactor == 100
      if not call.value:
          require _price_tokn
          stor3 = 0 / _price_tokn
      else:
          require call.value
          require 100 * call.value * priceFactor / call.value == 100 * priceFactor
          require _price_tokn
          stor3 = 100 * call.value * priceFactor / _price_tokn
  require caller
  require balanceOf[address(this.address)] >= stor3
  require stor3 > 0
  require stor3 <= balanceOf[address(this.address)]
  balanceOf[address(this.address)] -= stor3
  require balanceOf[caller] + stor3 >= balanceOf[caller]
  balanceOf[caller] += stor3
  log Transfer(
        address from=stor3,
        address to=this.address,
        uint256 value=caller)


