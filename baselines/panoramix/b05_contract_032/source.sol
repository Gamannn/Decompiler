# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is mapping of uint8 at storage 1
  name is array of uint256 at storage 2
  symbol is array of uint256 at storage 3
  decimals is uint8 at storage 4
  totalSupply is uint256 at storage 5
  stor6 is uint256 at storage 6
  usersCanTrade is uint8 at storage 7
  usersCanUnfreeze is uint8 at storage 7 offset 8
  ico is uint8 at storage 7 offset 16
  stor7 is uint256 at storage 7 offset 16
  stor7 is uint256 at storage 7 offset 8
  stor8 is mapping of uint8 at storage 8
  balanceOf is mapping of uint256 at storage 9
  allowance is mapping of uint256 at storage 10
  stor11 is mapping of uint8 at storage 11
  stor12 is mapping of uint8 at storage 12
  totalLockedRewardsOf is mapping of uint256 at storage 13
  lockedRewardsOf is mapping of uint256 at storage 14
  userRewarders is mapping of address at storage 15
  userRewardCount is mapping of uint32 at storage 16
  userRewarderCount is mapping of uint32 at storage 17
  totalRewardIssuedOut is mapping of uint256 at storage 18
  sellPrice is uint256 at storage 19
  buyPrice is uint256 at storage 20

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def usersCanUnfreeze(): # not payable
  return bool(usersCanUnfreeze)

def admins(address _param1): # not payable
  return bool(stor1[_param1])

def sellPrice(): # not payable
  return sellPrice

def canTrade(address token): # not payable
  return bool(stor12[token])

def ico(): # not payable
  return bool(ico)

def usersCanTrade(): # not payable
  return bool(usersCanTrade)

def admin(address _param1): # not payable
  return bool(stor8[_param1])

def totalRewardIssuedOut(address _param1): # not payable
  return totalRewardIssuedOut[_param1]

def balanceOf(address account): # not payable
  return balanceOf[account]

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def userRewarderCount(address _param1): # not payable
  return userRewarderCount[_param1]

def totalLockedRewardsOf(address _param1): # not payable
  return totalLockedRewardsOf[_param1]

def lockedRewardsOf(address _param1, address _param2): # not payable
  return lockedRewardsOf[_param1][_param2]

def userRewarders(address _param1, uint32 _param2): # not payable
  return userRewarders[_param1][_param2]

def frozen(address _param1): # not payable
  return bool(stor11[_param1])

def userRewardCount(address _param1, address _param2): # not payable
  return userRewardCount[_param1][_param2]

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def usersCanUnFreeze(bool can): # not payable
  Mask(248, 0, stor7.field_8) = Mask(248, 0, can)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def setMinBalance(uint256 minimumBalanceInFinney): # not payable
  require caller == owner
  stor6 = minimumBalanceInFinney

def setICO(bool enabled): # not payable
  require caller == owner
  Mask(240, 0, stor7.field_16) = Mask(240, 0, enabled)

def setUsersCanTrade(bool trade): # not payable
  require caller == owner
  usersCanTrade = uint8(trade)

def setPrices(uint256 newSellPrice, uint256 newBuyPrice): # not payable
  require caller == owner
  sellPrice = newSellPrice
  buyPrice = newBuyPrice

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def setCanTrade(address addr, bool trade): # not payable
  require caller == owner
  stor12[address(addr)] = uint8(trade)

def setAdmin(address admin, bool isAdmin): # not payable
  require caller == owner
  stor8[address(admin)] = uint8(isAdmin)

def makeAdmin(address newAdmin, bool isAdmin): # not payable
  require caller == owner
  stor1[address(newAdmin)] = uint8(isAdmin)

def withdraw(address _token, uint256 _amount): # not payable
  require caller == owner
  call _token with:
     value _amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log Withdrawn(
        address user=_amount,
        uint256 amount=_token)

def burn(uint256 _value): # not payable
  require caller == owner
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def freeze(address _target, bool _freeze): # not payable
  if _freeze:
      require stor8[caller]
  else:
      if not usersCanUnfreeze:
          require stor8[caller]
  stor11[address(_target)] = uint8(_freeze)
  log Frozen(
        address addr=_freeze,
        bool frozen=_target)

def increaseTotalSupply(address target, uint256 increaseBy): # not payable
  require caller == owner
  balanceOf[address(target)] += increaseBy
  totalSupply += increaseBy
  log Transfer(
        address from=increaseBy,
        address to=0,
        uint256 value=owner)
  log Transfer(
        address from=increaseBy,
        address to=owner,
        uint256 value=target)

def buy() payable: 
  if not usersCanTrade:
      require stor12[caller]
  require balanceOf[address(this.address)] >= call.value * buyPrice
  balanceOf[caller] += call.value * buyPrice
  balanceOf[address(this.address)] += -1 * call.value * buyPrice
  log Transfer(
        address from=(call.value * buyPrice),
        address to=this.address,
        uint256 value=caller)
  return (call.value * buyPrice)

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
  require caller == owner
  allowance[caller][address(_spender)] = _value
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining - 710 wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
  return 1

def sell(uint256 amount): # not payable
  require not stor11[caller]
  if not usersCanTrade:
      if not stor12[caller]:
          require sellPrice
          require stor6 > amount / sellPrice
  require balanceOf[caller] >= amount
  balanceOf[address(this.address)] += amount
  balanceOf[caller] -= amount
  require sellPrice
  call caller with:
     value amount / sellPrice wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=this.address)
  return (amount / sellPrice)

def transferAndFreeze(address target, uint256 amount): # not payable
  require bool(stor1[caller]) == 1
  require target
  require not stor11[caller]
  require balanceOf[caller] >= amount
  require balanceOf[address(target)] + amount > balanceOf[address(target)]
  balanceOf[caller] -= amount
  balanceOf[address(target)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=target)
  require stor8[caller]
  stor11[address(target)] = 1
  log Frozen(
        address addr=1,
        bool frozen=target)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require not stor11[address(sender)]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require not stor11[address(sender)]
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def transferReward(address _to, uint256 _value): # not payable
  require not stor11[caller]
  require lockedRewardsOf[caller][address(_to)] >= _value
  require totalLockedRewardsOf[caller] >= _value
  if eth.balance(caller) < stor6:
      require not stor11[caller]
      if not usersCanTrade:
          if not stor12[caller]:
              require sellPrice
              require stor6 > (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice
      require balanceOf[caller] >= (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[address(this.address)] = balanceOf[address(this.address)] + (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[caller] = balanceOf[caller] - (stor6 * sellPrice) + (eth.balance(caller) * sellPrice)
      require sellPrice
      call caller with:
         value (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Transfer(
            address from=((stor6 * sellPrice) - (eth.balance(caller) * sellPrice)),
            address to=caller,
            uint256 value=this.address)
  totalLockedRewardsOf[caller] -= _value
  lockedRewardsOf[caller][address(_to)] -= _value
  balanceOf[address(_to)] += _value
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=_to)

def transfer(address recipient, uint256 amount): # not payable
  if not stor8[caller]:
      require not ico
  require not stor11[caller]
  if eth.balance(caller) < stor6:
      require not stor11[caller]
      if not usersCanTrade:
          if not stor12[caller]:
              require sellPrice
              require stor6 > (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice
      require balanceOf[caller] >= (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[address(this.address)] = balanceOf[address(this.address)] + (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[caller] = balanceOf[caller] - (stor6 * sellPrice) + (eth.balance(caller) * sellPrice)
      require sellPrice
      call caller with:
         value (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Transfer(
            address from=((stor6 * sellPrice) - (eth.balance(caller) * sellPrice)),
            address to=caller,
            uint256 value=this.address)
  require recipient
  require not stor11[caller]
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def unlockReward(address addr, uint256 _value): # not payable
  require totalLockedRewardsOf[address(addr)] > _value
  require lockedRewardsOf[address(addr)][caller] >= _value
  if eth.balance(caller) < stor6:
      require not stor11[caller]
      if not usersCanTrade:
          if not stor12[caller]:
              require sellPrice
              require stor6 > (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice
      require balanceOf[caller] >= (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[address(this.address)] = balanceOf[address(this.address)] + (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[caller] = balanceOf[caller] - (stor6 * sellPrice) + (eth.balance(caller) * sellPrice)
      require sellPrice
      call caller with:
         value (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Transfer(
            address from=((stor6 * sellPrice) - (eth.balance(caller) * sellPrice)),
            address to=caller,
            uint256 value=this.address)
  if _value:
      totalLockedRewardsOf[address(addr)] -= _value
      lockedRewardsOf[address(addr)][caller] -= _value
      balanceOf[address(addr)] += _value
      log Unlock(
            address addr=caller,
            address from=_value,
            uint256 val=addr)
  else:
      totalLockedRewardsOf[address(addr)] -= lockedRewardsOf[address(addr)][caller]
      lockedRewardsOf[address(addr)][caller] = 0
      balanceOf[address(addr)] += lockedRewardsOf[address(addr)][caller]
      log Unlock(
            address addr=caller,
            address from=lockedRewardsOf[address(addr)][caller],
            uint256 val=addr)

def reward(address _to, uint256 _value, bool locked, string data): # not payable
  require _to
  require not stor11[caller]
  if eth.balance(caller) < stor6:
      require not stor11[caller]
      if not usersCanTrade:
          if not stor12[caller]:
              require sellPrice
              require stor6 > (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice
      require balanceOf[caller] >= (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[address(this.address)] = balanceOf[address(this.address)] + (stor6 * sellPrice) - (eth.balance(caller) * sellPrice)
      balanceOf[caller] = balanceOf[caller] - (stor6 * sellPrice) + (eth.balance(caller) * sellPrice)
      require sellPrice
      call caller with:
         value (stor6 * sellPrice) - (eth.balance(caller) * sellPrice) / sellPrice wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Transfer(
            address from=((stor6 * sellPrice) - (eth.balance(caller) * sellPrice)),
            address to=caller,
            uint256 value=this.address)
  if not locked:
      require _to
      require not stor11[caller]
      require balanceOf[caller] >= _value
      require balanceOf[address(_to)] + _value > balanceOf[address(_to)]
      balanceOf[caller] -= _value
      balanceOf[address(_to)] += _value
  else:
      require balanceOf[caller] >= _value
      require totalLockedRewardsOf[address(_to)] + _value > totalLockedRewardsOf[address(_to)]
      balanceOf[caller] -= _value
      totalLockedRewardsOf[address(_to)] += _value
      lockedRewardsOf[address(_to)][caller] += _value
      if not userRewardCount[address(_to)][caller]:
          userRewarderCount[address(_to)] = uint32(userRewarderCount[address(_to)] + 1)
          userRewarders[address(_to)][stor17[address(_to)]] = caller
      userRewardCount[address(_to)][caller] = uint32(userRewardCount[address(_to)][caller] + 1)
      totalRewardIssuedOut[caller] += _value
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=_to)
  log Reward(
        address from=caller,
        address to=address(_to),
        uint256 value=_value,
        string data=Array(len=data.length, data=data[all]),
        uint256 time=block.timestamp)


