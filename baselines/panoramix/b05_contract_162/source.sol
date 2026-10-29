# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  stor3 is mapping of uint8 at storage 3
  name is array of uint256 at storage 4
  symbol is array of uint256 at storage 5
  decimals is uint8 at storage 6
  totalSupply is uint256 at storage 7
  stor9 is uint256 at storage 9
  stor10 is uint8 at storage 10
  stor10 is uint8 at storage 10 offset 8
  stor10 is uint256 at storage 10 offset 8

def name(): # not payable
  return name[0 len name.length].field_0

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[account]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length].field_0

def frozenAccount(address _param1): # not payable
  return bool(stor3[_param1])

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def stop(): # not payable
  require caller == owner
  uint8(stor10.field_0) = 1

def start(): # not payable
  require caller == owner
  uint8(stor10.field_0) = 0

def set_prices(uint256 _eth_amount): # not payable
  require caller == owner
  stor9 = _eth_amount

def set_sell(bool _selling): # not payable
  require caller == owner
  Mask(248, 0, stor10.field_8) = Mask(248, 0, _selling)

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def set_Name(string _name): # not payable
  require caller == owner
  name[].field_0 = Array(len=_name.length, data=_name[all])

def set_symbol(string _symbol): # not payable
  require caller == owner
  symbol[].field_0 = Array(len=_symbol.length, data=_symbol[all])

def withdrawal_Eth(uint256 amount_wei): # not payable
  require caller == owner
  call caller with:
     value amount_wei wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def freezeAccount(address target, bool freeze): # not payable
  require caller == owner
  stor3[address(target)] = uint8(freeze)
  log FrozenFunds(
        address target=address(target),
        bool frozen=freeze)

def withdrawal_Lem(uint256 amount): # not payable
  require caller == owner
  require balanceOf[address(this.address)] >= amount
  balanceOf[address(this.address)] -= amount
  balanceOf[caller] += amount

def _fallback(?) payable: # default function
  require stor9
  require uint8(stor10.field_8)
  require stor9
  require balanceOf[address(this.address)] > 100 * call.value / stor9
  balanceOf[caller] += 100 * call.value / stor9
  balanceOf[address(this.address)] += -100 * call.value / stor9
  log Transfer(
        address from=(100 * call.value / stor9),
        address to=this.address,
        uint256 value=caller)

def buy() payable: 
  require stor9
  require uint8(stor10.field_8)
  require stor9
  require balanceOf[address(this.address)] > 100 * call.value / stor9
  balanceOf[caller] += 100 * call.value / stor9
  balanceOf[address(this.address)] += -100 * call.value / stor9
  log Transfer(
        address from=(100 * call.value / stor9),
        address to=this.address,
        uint256 value=caller)
  return (100 * call.value / stor9)

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def TokenERC20(uint256 initialSupply, string tokenName, string tokenSymbol): # not payable
  totalSupply = 10^11
  balanceOf[caller] = totalSupply
  bool(name.length) = 0
  name.length.field_1 = 11
  name.length.field_8 = 'Leimen coin' / 256
  idx = 0
  while name.length + 31 / 32 > idx:
      name[idx].field_0 = 0
      idx = idx + 1
      continue 
  bool(symbol.length) = 0
  symbol.length.field_1 = 3
  symbol.length.field_8 = 'Lem' / 256
  idx = 0
  while symbol.length + 31 / 32 > idx:
      symbol[idx].field_0 = 0
      idx = idx + 1
      continue 

def transfer(address recipient, uint256 amount): # not payable
  require not stor3[caller]
  require not uint8(stor10.field_0)
  require recipient
  require amount >= 0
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
  require not stor3[address(sender)]
  require not uint8(stor10.field_0)
  require recipient
  require amount >= 0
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


