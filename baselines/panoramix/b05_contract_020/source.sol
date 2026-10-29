# Palkeoramix decompiler. 

def storage:
  name is array of struct at storage 0
  symbol is array of struct at storage 1
  decimals is uint8 at storage 2
  stor3 is uint256 at storage 3
  tokenReward is uint256 at storage 4
  totalSupply is uint256 at storage 5
  owner is address at storage 6
  status is array of struct at storage 7
  start_token_time is uint256 at storage 8
  stop_token_time is uint256 at storage 9
  transferLock is uint256 at storage 10
  balanceOf is mapping of uint256 at storage 11

def name(): # not payable
  return name[0 len name.length].field_0

def totalSupply(): # not payable
  return totalSupply

def status(): # not payable
  return status[0 len status.length].field_0

def decimals(): # not payable
  return decimals

def start_token_time(): # not payable
  return start_token_time

def stop_token_time(): # not payable
  return stop_token_time

def tokenReward(): # not payable
  return tokenReward

def balanceOf(address account): # not payable
  return balanceOf[account]

def transferLock(): # not payable
  return transferLock

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length].field_0

#
#  Regular functions
#

def setTransferLock(uint256 transferLock_status): # not payable
  require owner == caller
  transferLock = transferLock_status
  return 1

def change_owner(address new_owner): # not payable
  require owner == caller
  owner = new_owner
  log change_Owner(string newOwner=Array(len=12, data='Owner_change'))
  return 1

def change_tokenReward(uint256 _tokenReward): # not payable
  require owner == caller
  tokenReward = _tokenReward
  log change_TokenReward(uint256 newTokenReward=_tokenReward)
  return 1

def ETH_withdraw(uint256 amount): # not payable
  require owner == caller
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def change_time_stamp(uint256 _start_token_time, uint256 _stop_token_time): # not payable
  require owner == caller
  start_token_time = _start_token_time
  stop_token_time = _stop_token_time
  log change_Time_Stamp(
        uint256 change_start_time_stamp=_start_token_time,
        uint256 change_stop_time_stamp=_stop_token_time)
  return 1

def admin_token_add(uint256 _value): # not payable
  require owner == caller
  require _value * stor3 <= balanceOf[caller]
  balanceOf[caller] += _value * stor3
  totalSupply += _value * stor3
  log token_Add(
        address from=(_value * stor3),
        uint256 value=caller)
  return 1

def admin_token_burn(uint256 _value): # not payable
  require owner == caller
  require _value * stor3 <= balanceOf[caller]
  balanceOf[caller] += -1 * _value * stor3
  totalSupply += -1 * _value * stor3
  log token_Burn(
        address from=(_value * stor3),
        uint256 value=caller)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require not transferLock
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def admin_transfer(address _to, uint256 _value): # not payable
  require owner == caller
  require _value * stor3 <= balanceOf[caller]
  require balanceOf[address(_to)] + (_value * stor3) >= balanceOf[address(_to)]
  balanceOf[caller] += -1 * _value * stor3
  balanceOf[_to] += _value * stor3
  log Transfer(
        address from=(_value * stor3),
        address to=caller,
        uint256 value=_to)

def admin_from_To_transfer(address _from, address _to, uint256 _value): # not payable
  require owner == caller
  require _value * stor3 <= balanceOf[address(_from)]
  require balanceOf[address(_to)] + (_value * stor3) >= balanceOf[address(_to)]
  balanceOf[address(_from)] += -1 * _value * stor3
  balanceOf[_to] += _value * stor3
  log Transfer(
        address from=(_value * stor3),
        address to=_from,
        uint256 value=_to)

def change_name(string _tokenName): # not payable
  require owner == caller
  name[].field_0 = Array(len=_tokenName.length, data=_tokenName[all])
  mem[ceil32(_tokenName.length) + 192] = uint256(name.field_0)
  idx = ceil32(_tokenName.length) + 192
  s = 0
  while ceil32(_tokenName.length) + name.length + 192 > idx + 32:
      mem[idx + 32] = name[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log change_Name(string newName=Array(len=name.length, data=mem[ceil32(_tokenName.length) + 192 len name.length + (floor32(name.length - 1) + -name.length + 32 % 32)]))
  return 1

def change_status(string _status): # not payable
  require owner == caller
  status[].field_0 = Array(len=_status.length, data=_status[all])
  mem[ceil32(_status.length) + 192] = uint256(status.field_0)
  idx = ceil32(_status.length) + 192
  s = 0
  while ceil32(_status.length) + status.length + 192 > idx + 32:
      mem[idx + 32] = status[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log change_Status(string newStatus=Array(len=status.length, data=mem[ceil32(_status.length) + 192 len status.length + (floor32(status.length - 1) + -status.length + 32 % 32)]))
  return 1

def change_symbol(string _symbol): # not payable
  require owner == caller
  symbol[].field_0 = Array(len=_symbol.length, data=_symbol[all])
  mem[ceil32(_symbol.length) + 192] = uint256(symbol.field_0)
  idx = ceil32(_symbol.length) + 192
  s = 0
  while ceil32(_symbol.length) + symbol.length + 192 > idx + 32:
      mem[idx + 32] = symbol[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log change_Symbol(string newSymbol=Array(len=symbol.length, data=mem[ceil32(_symbol.length) + 192 len symbol.length + (floor32(symbol.length - 1) + -symbol.length + 32 % 32)]))
  return 1

def change_time_stamp_status(uint256 _start_token_time, uint256 _stop_token_time, string _status): # not payable
  require owner == caller
  start_token_time = _start_token_time
  stop_token_time = _stop_token_time
  status[].field_0 = Array(len=_status.length, data=_status[all])
  log change_Time_Stamp(
        uint256 change_start_time_stamp=start_token_time,
        uint256 change_stop_time_stamp=stop_token_time)
  mem[ceil32(_status.length) + 192] = uint256(status.field_0)
  idx = ceil32(_status.length) + 192
  s = 0
  while ceil32(_status.length) + status.length + 192 > idx + 32:
      mem[idx + 32] = status[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log change_Status(string newStatus=Array(len=status.length, data=mem[ceil32(_status.length) + 192 len status.length + (floor32(status.length - 1) + -status.length + 32 % 32)]))
  return 1

def _fallback(?) payable: # default function
  require start_token_time < block.timestamp
  require block.timestamp < stop_token_time
  mem[224] = uint256(status.field_0)
  idx = 224
  s = 0
  while status.length + 224 > idx + 32:
      mem[idx + 32] = status[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log Deposit(
        address from=caller,
        uint256 at=call.value,
        string reason=Array(len=status.length, data=mem[224 len status.length + (floor32(status.length - 1) + -status.length + 32 % 32)]))
  require tokenReward * call.value <= balanceOf[stor6]
  require balanceOf[caller] + (tokenReward * call.value) >= balanceOf[caller]
  balanceOf[stor6] += -1 * tokenReward * call.value
  balanceOf[caller] += tokenReward * call.value
  log Transfer(
        address from=(tokenReward * call.value),
        address to=owner,
        uint256 value=caller)


