# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  owner is address at storage 2 offset 8
  paused is uint8 at storage 3 offset 160
  stor3 is uint128 at storage 3 offset 160
  _freezeAddress is address at storage 3
  totalSupply is uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  allowance is mapping of uint256 at storage 6
  freezeOf is mapping of uint256 at storage 7

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def paused(): # not payable
  return bool(paused)

def _freeze(): # not payable
  return _freezeAddress

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[account]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def freezeOf(address _param1): # not payable
  require calldata.size - 4 >= 32
  return freezeOf[_param1]

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def pause(): # not payable
  if owner != caller:
      if _freezeAddress != caller:
          revert with 0, 'no permission'
  stor3 = 1
  log Pause(address account=caller)

def unpause(): # not payable
  if owner != caller:
      if _freezeAddress != caller:
          revert with 0, 'no permission'
  stor3 = 0
  log Unpause(address account=caller)

def withdrawEther(uint256 amount): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'no permission'
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if paused:
      revert with 0, 'contract is paused'
  require amount > 0
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require calldata.size - 4 >= 32
  if paused:
      revert with 0, 'contract is paused'
  if balanceOf[caller] < _value:
      revert with 0, 'balance not enough'
  require _value > 0
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def freeze(address _addr, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  if paused:
      revert with 0, 'contract is paused'
  if owner != caller:
      if _freezeAddress != caller:
          revert with 0, 'no permission'
  if balanceOf[address(_addr)] < _value:
      revert with 0, 'address balance not enough'
  require _value > 0
  require _value <= balanceOf[address(_addr)]
  balanceOf[address(_addr)] -= _value
  require freezeOf[address(_addr)] + _value >= freezeOf[address(_addr)]
  freezeOf[address(_addr)] += _value
  log Freeze(
        address from=_value,
        uint256 value=_addr)
  return 1

def unfreeze(address _addr, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  if paused:
      revert with 0, 'contract is paused'
  if owner != caller:
      if _freezeAddress != caller:
          revert with 0, 'no permission'
  if freezeOf[address(_addr)] < _value:
      revert with 0, 'freeze balance not enough'
  require _value > 0
  require _value <= freezeOf[address(_addr)]
  freezeOf[address(_addr)] -= _value
  require balanceOf[address(_addr)] + _value >= balanceOf[address(_addr)]
  balanceOf[address(_addr)] += _value
  log Unfreeze(
        address from=_value,
        uint256 value=_addr)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if paused:
      revert with 0, 'contract is paused'
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x6845524332303a207472616e736665722066726f6d20746865207a65726f20616464726573,
                  mem[201 len 27]
  require amount > 0
  if balanceOf[caller] <= amount:
      revert with 0, 'balance not enouth'
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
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
  require calldata.size - 4 >= 96
  if paused:
      revert with 0, 'contract is paused'
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x6845524332303a207472616e736665722066726f6d20746865207a65726f20616464726573,
                  mem[201 len 27]
  require recipient == caller
  require amount > 0
  if balanceOf[address(sender)] < amount:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  38,
                  0xfe7468652062616c616e6365206f662066726f6d2061646472657373206e6f7420656e6f7567,
                  mem[202 len 26]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  if amount > allowance[address(sender)][caller]:
      revert with 0, 'from allowance not enough'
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


