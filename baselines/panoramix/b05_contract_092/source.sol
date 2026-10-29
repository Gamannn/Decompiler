# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  totalSupply is uint256 at storage 3
  owner is address at storage 4
  balanceOf is mapping of uint256 at storage 5
  freezeOf is mapping of uint256 at storage 6
  allowance is mapping of uint256 at storage 7

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[account]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def freezeOf(address _param1): # not payable
  return freezeOf[_param1]

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def approve(address spender, uint256 amount): # not payable
  require amount > 0
  allowance[caller][address(spender)] = amount
  return 1

def withdrawEther(uint256 amount): # not payable
  require caller == owner
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def burn(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  require _value > 0
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def freeze(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  require _value > 0
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value + freezeOf[caller] >= freezeOf[caller]
  require _value + freezeOf[caller] >= _value
  freezeOf[caller] += _value
  log Freeze(
        address from=_value,
        uint256 value=caller)
  return 1

def unfreeze(uint256 _value): # not payable
  require _value <= freezeOf[caller]
  require _value > 0
  require _value <= freezeOf[caller]
  freezeOf[caller] -= _value
  require _value + balanceOf[caller] >= balanceOf[caller]
  require _value + balanceOf[caller] >= _value
  balanceOf[caller] += _value
  log Unfreeze(
        address from=_value,
        uint256 value=caller)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount > 0
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  require amount + balanceOf[recipient] >= amount
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount > 0
  require amount <= balanceOf[address(sender)]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  require amount + balanceOf[recipient] >= amount
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


