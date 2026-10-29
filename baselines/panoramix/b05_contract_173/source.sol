# Palkeoramix decompiler. 

const name = 'Automobilecoin'
const decimals = 18
const version = '1.0'
const symbol = 'AUB'

def storage:
  totalSupply is uint256 at storage 0
  owner is address at storage 1
  rate is uint256 at storage 2
  totalFundingSupply is uint256 at storage 3
  MAX_SUPPLY is uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  allowance is mapping of uint256 at storage 6

def totalSupply(): # not payable
  return totalSupply

def rate(): # not payable
  return rate

def MAX_SUPPLY(): # not payable
  return MAX_SUPPLY

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def totalFundingSupply(): # not payable
  return totalFundingSupply

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def setRate(uint256 _rate): # not payable
  require caller == owner
  rate = _rate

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

def withdrawCoinToOwner(uint256 _value): # not payable
  require caller == owner
  if not _value:
      require totalSupply >= totalSupply
      require MAX_SUPPLY >= totalSupply
  else:
      require _value
      require _value / _value == 1
      require totalSupply + _value >= totalSupply
      require MAX_SUPPLY >= totalSupply + _value
  if not _value:
      require totalSupply >= totalSupply
      log Transfer(
            address from=0,
            address to=0,
            uint256 value=caller)
  else:
      require _value
      require _value / _value == 1
      require totalSupply + _value >= totalSupply
      totalSupply += _value
      balanceOf[caller] += _value
      log Transfer(
            address from=_value,
            address to=0,
            uint256 value=caller)

def _fallback(?) payable: # default function
  if not call.value:
      require totalSupply >= totalSupply
      require MAX_SUPPLY >= totalSupply
  else:
      require call.value
      require call.value * rate / call.value == rate
      require totalSupply + (call.value * rate) >= totalSupply
      require MAX_SUPPLY >= totalSupply + (call.value * rate)
  if not call.value:
      require totalSupply >= totalSupply
      log Transfer(
            address from=0,
            address to=0,
            uint256 value=caller)
  else:
      require call.value
      require call.value * rate / call.value == rate
      require totalSupply + (call.value * rate) >= totalSupply
      totalSupply += call.value * rate
      balanceOf[caller] += call.value * rate
      log Transfer(
            address from=(call.value * rate),
            address to=0,
            uint256 value=caller)
  if not call.value:
      require totalFundingSupply >= totalFundingSupply
      stop
  require call.value
  require call.value * rate / call.value == rate
  require totalFundingSupply + (call.value * rate) >= totalFundingSupply
  totalFundingSupply += call.value * rate


