# Palkeoramix decompiler. 

def storage:
  paused is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  owner is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  currentSupply is uint256 at storage 5
  balanceOf is mapping of uint256 at storage 6
  allowance is mapping of uint256 at storage 7
  stor8 is mapping of uint8 at storage 8

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def paused(): # not payable
  return bool(paused)

def balanceOf(address account): # not payable
  return balanceOf[account]

def currentSupply(): # not payable
  return currentSupply

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def frozenAccount(address _param1): # not payable
  return bool(stor8[_param1])

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def Supplies(): # not payable
  return totalSupply, currentSupply

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def pause(): # not payable
  require caller == owner
  require not paused
  stor0 = 1
  log Pause()
  return 1

def unpause(): # not payable
  require caller == owner
  require bool(paused) == 1
  stor0 = 0
  log Unpause()
  return 1

def freezeAccount(address _holder): # not payable
  require caller == owner
  stor8[address(_holder)] = 1
  log FrozenFunds(
        address target=address(_holder),
        bool frozen=1)

def unfreezeAccount(address _holder): # not payable
  require caller == owner
  stor8[address(_holder)] = 0
  log FrozenFunds(
        address target=address(_holder),
        bool frozen=0)

def burn(uint256 _value): # not payable
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  currentSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def approve(address spender, uint256 amount): # not payable
  require not paused
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def mintToken(address target, uint256 mintedAmount): # not payable
  require caller == owner
  require totalSupply >= currentSupply + mintedAmount
  balanceOf[address(target)] += mintedAmount
  currentSupply += mintedAmount
  log Transfer(
        address from=mintedAmount,
        address to=0,
        uint256 value=this.address)
  log Transfer(
        address from=mintedAmount,
        address to=this.address,
        uint256 value=target)

def burnFrom(address _from, uint256 _value): # not payable
  require balanceOf[address(_from)] >= _value
  require _value <= allowance[address(_from)][caller]
  balanceOf[address(_from)] -= _value
  allowance[address(_from)][caller] -= _value
  currentSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=_from)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require not paused
  require recipient
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require not stor8[caller]
  require not stor8[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  require not paused
  allowance[caller][address(_spender)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=_spender)
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require not paused
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require not stor8[address(sender)]
  require not stor8[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


