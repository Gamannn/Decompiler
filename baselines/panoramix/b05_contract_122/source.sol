# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  allowance is mapping of uint256 at storage 6
  buyPrice is uint256 at storage 8

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[account]

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def selfdestructs() payable: 
  require caller == owner
  selfdestruct(owner)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def setPrices(uint256 newBuyPrice): # not payable
  require caller == owner
  buyPrice = newBuyPrice

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def burn(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def buy() payable: 
  require buyPrice
  require caller
  require call.value / buyPrice <= balanceOf[address(this.address)]
  require balanceOf[caller] + (call.value / buyPrice) > balanceOf[caller]
  balanceOf[address(this.address)] -= call.value / buyPrice
  balanceOf[caller] += call.value / buyPrice
  log Transfer(
        address from=(call.value / buyPrice),
        address to=this.address,
        uint256 value=caller)

def burnFrom(address _from, uint256 _value): # not payable
  require _value <= balanceOf[address(_from)]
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
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, this.address, Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def _fallback(?) payable: # default function
  call owner with:
     value call.value wei
       gas 2300 * is_zero(value) wei
  require caller
  require buyPrice * call.value <= balanceOf[stor0]
  require balanceOf[caller] + (buyPrice * call.value) > balanceOf[caller]
  balanceOf[stor0] += -1 * buyPrice * call.value
  balanceOf[caller] += buyPrice * call.value
  log Transfer(
        address from=(buyPrice * call.value),
        address to=owner,
        uint256 value=caller)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require amount <= balanceOf[address(sender)]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


