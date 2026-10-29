# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  totalSupply is uint256 at storage 3
  stor4 is address at storage 4
  buyPrice is uint256 at storage 8
  balanceOf is mapping of uint256 at storage 9
  allowance is mapping of uint256 at storage 10
  stor11 is mapping of uint256 at storage 11

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def sellPrice(): # not payable
  return buyPrice

def balanceOf(address account): # not payable
  return balanceOf[account]

def buyPrice(): # not payable
  return buyPrice

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def buy() payable: 
  require buyPrice
  balanceOf[caller] += 100 * call.value / buyPrice
  stor11[stor4] += call.value
  totalSupply += 100 * call.value / buyPrice
  return 0

def withdraw(): # not payable
  stor11[caller] = 0
  call caller with:
     value stor11[caller] wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def burn(uint256 _value): # not payable
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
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
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  require balanceOf[address(sender)] + balanceOf[address(recipient)] == balanceOf[address(sender)] + balanceOf[address(recipient)]
  return 1


