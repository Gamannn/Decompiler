# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  buyPrice is uint256 at storage 5
  amountRaised is uint256 at storage 6
  deadline is uint256 at storage 7
  stor9 is uint8 at storage 9
  balanceOf is mapping of uint256 at storage 15
  allowance is mapping of uint256 at storage 16

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def deadline(): # not payable
  return deadline

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def amountRaised(): # not payable
  return amountRaised

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  if caller == owner:
      owner = newOwner

def setPrices(uint256 newBuyPrice): # not payable
  require caller == owner
  buyPrice = newBuyPrice

def postDeadline(): # not payable
  if block.timestamp >= deadline:
      call owner with:
         value amountRaised wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      amountRaised = 0
      stor9 = 1

def burn(uint256 _value): # not payable
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burnFrom(address _from, uint256 _value): # not payable
  require balanceOf[address(_from)] >= _value
  require _value <= allowance[address(_from)][caller]
  balanceOf[address(_from)] -= _value
  allowance[address(_from)][caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=_from)
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=_spender)
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining - 710 wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
  return 1

def _fallback(?) payable: # default function
  require not stor9
  require buyPrice
  require balanceOf[address(this.address)] >= 10^18 * call.value / buyPrice
  balanceOf[caller] += 10^18 * call.value / buyPrice
  balanceOf[address(this.address)] -= 10^18 * call.value / buyPrice
  log Transfer(
        address from=(10^18 * call.value / buyPrice),
        address to=this.address,
        uint256 value=caller)
  amountRaised += call.value
  if amountRaised >= 5 * 10^17:
      call owner with:
         value amountRaised wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      amountRaised = 0

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  require balanceOf[caller] + balanceOf[address(recipient)] == balanceOf[caller] + balanceOf[address(recipient)]

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  require balanceOf[address(sender)] + balanceOf[address(recipient)] == balanceOf[address(sender)] + balanceOf[address(recipient)]
  return 1


