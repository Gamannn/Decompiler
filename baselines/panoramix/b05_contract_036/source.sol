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
  sellMultiplier is uint256 at storage 8
  buyPrice is uint256 at storage 9
  buyMultiplier is uint256 at storage 10
  stor11 is mapping of uint8 at storage 11

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def buyMultiplier(): # not payable
  return buyMultiplier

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
  return bool(stor11[_param1])

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

def sellMultiplier(): # not payable
  return sellMultiplier

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require owner == caller
  owner = newOwner

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def etherTransfer(address _to, uint256 _value): # not payable
  require owner == caller
  call _to with:
     value _value wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def burn(uint256 _value): # not payable
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def setPrices(uint256 newBuyPrice, uint256 newSellPrice, uint256 systyPrice, uint256 sysPermit): # not payable
  require owner == caller
  sellPrice = newBuyPrice
  sellMultiplier = newSellPrice
  buyPrice = systyPrice
  buyMultiplier = sysPermit

def freezeAccount(address target, bool freeze): # not payable
  require owner == caller
  stor11[address(target)] = uint8(freeze)
  log FrozenFunds(
        address target=address(target),
        bool frozen=freeze)

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining - 710 wei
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
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  require not stor11[caller]
  require not stor11[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def tokenTransfer(address _receiver, uint256 _amount): # not payable
  require owner == caller
  require _receiver
  require balanceOf[address(this.address)] >= _amount
  require balanceOf[address(_receiver)] + _amount > balanceOf[address(_receiver)]
  require not stor11[address(this.address)]
  require not stor11[address(_receiver)]
  balanceOf[address(this.address)] -= _amount
  balanceOf[_receiver] += _amount
  log Transfer(
        address from=_amount,
        address to=this.address,
        uint256 value=_receiver)

def _fallback(?) payable: # default function
  require buyPrice
  require caller
  require balanceOf[address(this.address)] >= call.value * buyMultiplier / buyPrice
  require balanceOf[caller] + (call.value * buyMultiplier / buyPrice) > balanceOf[caller]
  require not stor11[address(this.address)]
  require not stor11[caller]
  balanceOf[address(this.address)] -= call.value * buyMultiplier / buyPrice
  balanceOf[caller] += call.value * buyMultiplier / buyPrice
  log Transfer(
        address from=(call.value * buyMultiplier / buyPrice),
        address to=this.address,
        uint256 value=caller)

def buy() payable: 
  require buyMultiplier > 0
  require buyPrice
  require caller
  require balanceOf[address(this.address)] >= call.value * buyMultiplier / buyPrice
  require balanceOf[caller] + (call.value * buyMultiplier / buyPrice) > balanceOf[caller]
  require not stor11[address(this.address)]
  require not stor11[caller]
  balanceOf[address(this.address)] -= call.value * buyMultiplier / buyPrice
  balanceOf[caller] += call.value * buyMultiplier / buyPrice
  log Transfer(
        address from=(call.value * buyMultiplier / buyPrice),
        address to=this.address,
        uint256 value=caller)

def sell(uint256 amount): # not payable
  require sellMultiplier > 0
  require sellMultiplier
  require eth.balance(this.address) >= amount * sellPrice / sellMultiplier
  require this.address
  require balanceOf[caller] >= amount
  require balanceOf[address(this.address)] + amount > balanceOf[address(this.address)]
  require not stor11[caller]
  require not stor11[address(this.address)]
  balanceOf[caller] -= amount
  balanceOf[this.address] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=this.address)
  require sellMultiplier
  call caller with:
     value amount * sellPrice / sellMultiplier wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  require not stor11[address(sender)]
  require not stor11[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def genericTransfer(address _to, uint256 _value, bytes _data): # not payable
  mem[128 len _data.length] = _data[all]
  require owner == caller
  mem[ceil32(_data.length) + 128 len ceil32(_data.length)] = _data[all], mem[_data.length + 128 len ceil32(_data.length) - _data.length]
  if not _data.length % 32:
      call _to.mem[ceil32(_data.length) + 128 len 4] with:
         value _value wei
           gas gas_remaining - 34710 wei
          args mem[ceil32(_data.length) + 132 len _data.length - 4]
  else:
      mem[floor32(_data.length) + ceil32(_data.length) + 128] = mem[floor32(_data.length) + ceil32(_data.length) + -(_data.length % 32) + 160 len _data.length % 32]
      call _to.mem[ceil32(_data.length) + 128 len 4] with:
         value _value wei
           gas gas_remaining - 34710 wei
          args mem[ceil32(_data.length) + 132 len floor32(_data.length) + 28]
  require ext_call.success


