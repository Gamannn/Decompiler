# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  allowance is mapping of uint256 at storage 6
  sellPrice is uint256 at storage 7
  buyPrice is uint256 at storage 8
  stor9 is mapping of uint8 at storage 9

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def sellPrice(): # not payable
  return sellPrice

def balanceOf(address account): # not payable
  return balanceOf[account]

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def frozenAccount(address _param1): # not payable
  return bool(stor9[_param1])

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def transferOwnership(address newOwner): # not payable
  require owner == caller
  owner = newOwner

def setPrices(uint256 newSellPrice, uint256 newBuyPrice): # not payable
  require owner == caller
  sellPrice = newSellPrice
  buyPrice = newBuyPrice

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def burn(uint256 _value): # not payable
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def freezeAccount(address target, bool freeze): # not payable
  require owner == caller
  stor9[address(target)] = uint8(freeze)
  log FrozenFunds(
        address target=address(target),
        bool frozen=freeze)

def mintToken(address target, uint256 mintedAmount): # not payable
  require owner == caller
  balanceOf[address(target)] += mintedAmount
  totalSupply += mintedAmount
  log Transfer(
        address from=mintedAmount,
        address to=0,
        uint256 value=this.address)
  log Transfer(
        address from=mintedAmount,
        address to=this.address,
        uint256 value=target)

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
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

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require not stor9[caller]
  require not stor9[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def buy() payable: 
  require caller
  require balanceOf[address(this.address)] >= call.value * buyPrice
  require balanceOf[caller] + (call.value * buyPrice) >= balanceOf[caller]
  require not stor9[address(this.address)]
  require not stor9[caller]
  balanceOf[address(this.address)] += -1 * call.value * buyPrice
  balanceOf[caller] += call.value * buyPrice
  log Transfer(
        address from=(call.value * buyPrice),
        address to=this.address,
        uint256 value=caller)

def sell(uint256 amount): # not payable
  require eth.balance(this.address) >= amount * sellPrice
  require this.address
  require balanceOf[caller] >= amount
  require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
  require not stor9[caller]
  require not stor9[address(this.address)]
  balanceOf[caller] -= amount
  balanceOf[this.address] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=this.address)
  require sellPrice
  call caller with:
     value amount / sellPrice wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require not stor9[address(sender)]
  require not stor9[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


