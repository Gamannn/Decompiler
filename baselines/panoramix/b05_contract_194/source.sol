# Palkeoramix decompiler. 

const name = 'COINDOGS'
const symbol = ''
const tokenOwner = 0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02
const INITIAL_SUPPLY = 25 * 10^6

def storage:
  balanceOf is mapping of uint256 at storage 0
  totalSupply is uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  owner is address at storage 3
  price is uint256 at storage 4
  collectedTokens is uint256 at storage 5
  collectedEthers is uint256 at storage 6
  startTime is uint256 at storage 7
  weiRaised is uint256 at storage 8
  tokensSold is uint256 at storage 9
  isFinished is uint8 at storage 10
  storCAEC is uint256 at storage 0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8

def collectedEthers(): # not payable
  return collectedEthers

def totalSupply(): # not payable
  return totalSupply

def weiRaised(): # not payable
  return weiRaised

def tokensSold(): # not payable
  return tokensSold

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def collectedTokens(): # not payable
  return collectedTokens

def startTime(): # not payable
  return startTime

def isFinished(): # not payable
  return bool(isFinished)

def owner(): # not payable
  return owner

def price(): # not payable
  return price

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def stop(): # not payable
  require caller == owner
  isFinished = 1
  return 1

def changePrice(uint256 _newPrice): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  price = _newPrice

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  if newOwner:
      owner = newOwner

def withdraw(): # not payable
  require caller == owner
  call 0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02 with:
     value collectedEthers wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      return 0
  collectedEthers = 0
  return 1

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require calldata.size - 4 >= 32
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  log 0xfeddf252: _value, caller, 0

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require calldata.size - 4 >= 64
  require _addedValue + allowance[caller][address(_spender)] >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=(_addedValue + allowance[caller][address(_spender)]),
        address spender=caller,
        uint256 value=_spender)
  return 1

def decreaseApproval(address _spender, uint256 _subtractedValue): # not payable
  require calldata.size - 4 >= 64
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
  require calldata.size - 4 >= 64
  require recipient
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log 0xfeddf252: amount, caller, recipient
  return 1

def burnFrom(address _from, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  require _value <= allowance[address(_from)][caller]
  require _value <= allowance[address(_from)][caller]
  allowance[address(_from)][caller] -= _value
  require _value <= balanceOf[address(_from)]
  require _value <= balanceOf[address(_from)]
  balanceOf[address(_from)] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=_from)
  log 0xfeddf252: _value, _from, 0

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require recipient
  require amount <= balanceOf[address(sender)]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log 0xfeddf252: amount, sender, recipient
  return 1

def _fallback(?) payable: # default function
  require block.timestamp >= startTime
  require not isFinished
  require price
  require (call.value / price) + tokensSold >= tokensSold
  require (call.value / price) + tokensSold <= totalSupply
  require totalSupply - (call.value / price) - tokensSold >= 0
  require call.value >= price
  require price
  require call.value / price <= storCAEC
  storCAEC -= call.value / price
  require (call.value / price) + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] = (call.value / price) + balanceOf[caller]
  require (call.value / price) + collectedTokens >= collectedTokens
  collectedTokens += call.value / price
  require call.value + collectedEthers >= collectedEthers
  collectedEthers += call.value
  require call.value + weiRaised >= weiRaised
  weiRaised += call.value
  require (call.value / price) + tokensSold >= tokensSold
  tokensSold += call.value / price
  log 0xfeddf252: (call.value / price), 0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02, caller


