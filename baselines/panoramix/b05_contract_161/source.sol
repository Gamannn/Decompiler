# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  totalSupply is uint256 at storage 2
  decimals is uint8 at storage 3
  stor3 is address at storage 3
  owner is address at storage 3 offset 8
  balanceOf is mapping of uint256 at storage 4
  allowance is mapping of uint256 at storage 5
  startTime is uint256 at storage 6
  endTime is uint256 at storage 7
  price is uint256 at storage 8
  weiRaised is uint256 at storage 9
  paused is uint8 at storage 10
  stor11 is uint256 at storage 11
  cap is uint256 at storage 12

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def endTime(): # not payable
  return endTime

def cap(): # not payable
  return cap

def weiRaised(): # not payable
  return weiRaised

def paused(): # not payable
  return bool(paused)

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def startTime(): # not payable
  return startTime

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def price(): # not payable
  return price

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def destroy(): # not payable
  require caller == owner
  selfdestruct(owner)

def destroyAndSend(address _recipient): # not payable
  require caller == owner
  selfdestruct(_recipient)

def unpause(): # not payable
  require caller == owner
  require paused
  paused = 0
  log Unpause()

def pause(): # not payable
  require caller == owner
  require not paused
  paused = 1
  log Pause()

def changeCap(uint256 _cap): # not payable
  require caller == owner
  require _cap > 0
  cap = _cap

def hasEnded(): # not payable
  if block.timestamp > endTime:
      return (block.timestamp > endTime)
  return weiRaised >= cap

def changePrice(uint256 _newPrice): # not payable
  require caller == owner
  price = _newPrice
  log Price(uint256 value=price)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)

def withdrawToOwner(uint256 amountWei): # not payable
  require caller == owner
  require eth.balance(this.address) >= amountWei
  call owner with:
     value amountWei wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def withdrawToAdress(address _to, uint256 _amount): # not payable
  require caller == owner
  require _to
  require eth.balance(this.address) >= _amount
  call _to with:
     value _amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def approve(address spender, uint256 amount): # not payable
  require not paused
  if amount:
      require not allowance[caller][address(spender)]
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def reclaimToken(address token): # not payable
  require caller == owner
  require ext_code.size(token)
  call token.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  stor11 = ext_call.return_data[0]
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args stor3, stor11
  require ext_call.success
  stor11 = 0

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require not paused
  require allowance[caller][address(_spender)] + _addedValue >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def decreaseApproval(address _spender, uint256 _subtractedValue): # not payable
  require not paused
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
  require not paused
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

def mint(address _to, uint256 _amount): # not payable
  require caller == owner
  require totalSupply + _amount >= totalSupply
  totalSupply += _amount
  require balanceOf[address(_to)] + _amount >= balanceOf[address(_to)]
  balanceOf[address(_to)] += _amount
  log Mint(
        address to=_amount,
        uint256 amount=_to)
  log Transfer(
        address from=_amount,
        address to=0,
        uint256 value=_to)
  return 1

def _fallback(?) payable: # default function
  require not paused
  require caller
  require weiRaised + call.value >= weiRaised
  if block.timestamp < startTime:
      require block.timestamp >= startTime
  else:
      require block.timestamp <= endTime
  require call.value
  require weiRaised + call.value <= cap
  require price
  require weiRaised + call.value >= weiRaised
  weiRaised += call.value
  require call.value / price <= balanceOf[stor3]
  balanceOf[stor3] -= call.value / price
  require balanceOf[caller] + (call.value / price) >= balanceOf[caller]
  balanceOf[caller] += call.value / price
  log Transfer(
        address from=(call.value / price),
        address to=owner,
        uint256 value=caller)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require not paused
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

def buyTokens(address beneficiary) payable: 
  require not paused
  require beneficiary
  require weiRaised + call.value >= weiRaised
  if block.timestamp < startTime:
      require block.timestamp >= startTime
  else:
      require block.timestamp <= endTime
  require call.value
  require weiRaised + call.value <= cap
  require price
  require weiRaised + call.value >= weiRaised
  weiRaised += call.value
  require call.value / price <= balanceOf[stor3]
  balanceOf[stor3] -= call.value / price
  require balanceOf[address(beneficiary)] + (call.value / price) >= balanceOf[address(beneficiary)]
  balanceOf[address(beneficiary)] += call.value / price
  log Transfer(
        address from=(call.value / price),
        address to=owner,
        uint256 value=beneficiary)


