# Palkeoramix decompiler. 

def storage:
  stor0 is uint256 at storage 0
  totalSupply is uint256 at storage 1
  stor2 is array of uint256 at storage 2
  stor3 is array of uint256 at storage 3
  submitted is uint256 at storage 4
  tier is uint256 at storage 5
  name is array of uint256 at storage 6
  decimals is uint8 at storage 7
  symbol is array of uint256 at storage 8
  swap is uint8 at storage 9
  wait is uint8 at storage 9 offset 8
  extended is uint8 at storage 9 offset 16
  stor9 is uint256 at storage 9 offset 16
  stor9 is uint256 at storage 9 offset 8
  endTime is uint256 at storage 10
  stor11 is uint256 at storage 11
  stor12 is uint256 at storage 12
  stor13 is uint256 at storage 13
  stor14 is uint256 at storage 14
  stor15 is uint256 at storage 15
  payRate is uint256 at storage 16
  stor17 is uint256 at storage 17
  stor18 is uint256 at storage 18
  stor19 is uint256 at storage 19
  balanceOf is mapping of uint256 at storage 20
  allowance is mapping of uint256 at storage 21
  foundationAddress is address at storage 22
  owner is address at storage 23
  devAddress is address at storage 24

def name(): # not payable
  return name[0 len name.length]

def tier(): # not payable
  return tier

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def endTime(): # not payable
  return endTime

def foundation(): # not payable
  return foundationAddress

def wait(): # not payable
  return bool(wait)

def extended(): # not payable
  return bool(extended)

def submitted(): # not payable
  return submitted

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def swap(): # not payable
  return bool(swap)

def owner(): # not payable
  return owner

def dev(): # not payable
  return devAddress

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def payRate(): # not payable
  return payRate

#
#  Regular functions
#

def currentTier(): # not payable
  if tier != 5:
      return (tier + 1)
  return 5

def changeOwner(address _newOwner): # not payable
  require caller == owner
  owner = _newOwner

def changeDev(address _receiver): # not payable
  require caller == devAddress
  devAddress = _receiver

def changeFoundation(address _receiver): # not payable
  require caller == foundationAddress
  foundationAddress = _receiver

def balanceMinusFeesOutstanding(): # not payable
  return (eth.balance(this.address) - stor18 - ((530 * submitted) - (530 * stor17) / 10000))

def leftInTier(): # not payable
  if tier == 5:
      return 0
  require tier < stor2.length
  return (stor2[stor5] - submitted)

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require balanceOf[address(sender)] >= amount
  require allowance[address(sender)][caller] >= amount
  balanceOf[address(recipient)] += amount
  balanceOf[address(sender)] -= amount
  if allowance[address(sender)][caller] < -1:
      allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def payFees(): # not payable
  if block.timestamp >= endTime:
      if swap:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
      else:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
          else:
              if extended:
                  Mask(248, 0, stor9.field_8) = 1
                  endTime = stor14
                  log WaitStarted(uint256 endTime=endTime)
              else:
                  if tier != 5:
                      endTime = stor13
                      Mask(240, 0, stor9.field_16) = 1
                      log MiningExtended(
                            uint256 end_time=endTime,
                            uint256 swap_time=stor11,
                            uint256 swap_end_time=stor12)
                  else:
                      Mask(248, 0, stor9.field_8) = 1
                      endTime = stor11
                      log WaitStarted(uint256 endTime=endTime)
  stor17 = submitted
  stor19 = 0
  stor18 = 0
  if stor18 + ((530 * submitted) - (530 * stor17) / 10000) > 0:
      call foundationAddress with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 2 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call owner with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 4 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call devAddress with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 4 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  if block.timestamp >= endTime:
      if swap:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
      else:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
          else:
              if extended:
                  Mask(248, 0, stor9.field_8) = 1
                  endTime = stor14
                  log WaitStarted(uint256 endTime=endTime)
              else:
                  if tier != 5:
                      endTime = stor13
                      Mask(240, 0, stor9.field_16) = 1
                      log MiningExtended(
                            uint256 end_time=endTime,
                            uint256 swap_time=stor11,
                            uint256 swap_end_time=stor12)
                  else:
                      Mask(248, 0, stor9.field_8) = 1
                      endTime = stor11
                      log WaitStarted(uint256 endTime=endTime)
  if recipient != this.address:
      balanceOf[caller] -= amount
      balanceOf[address(recipient)] += amount
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=recipient)
  else:
      require swap
      if not payRate:
          stor19 = stor18 + ((530 * submitted) - (530 * stor17) / 10000)
          payRate = eth.balance(this.address) - stor19
          require totalSupply / 10^18
          payRate = payRate / totalSupply / 10^18
      balanceOf[caller] -= amount
      totalSupply -= amount
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=recipient)
      call caller with:
         value amount * payRate / 10^18 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  return 1

def restart(): # not payable
  require swap
  require block.timestamp >= endTime
  stor18 = 2000 * eth.balance(this.address) / 10000
  if block.timestamp >= endTime:
      if swap:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
      else:
          if wait:
              swap = 1
              Mask(248, 0, stor9.field_8) = 0
              if not extended:
                  endTime = stor12
              else:
                  endTime = stor15
              log SwapStarted(uint256 endTime=endTime)
          else:
              if extended:
                  Mask(248, 0, stor9.field_8) = 1
                  endTime = stor14
                  log WaitStarted(uint256 endTime=endTime)
              else:
                  if tier != 5:
                      endTime = stor13
                      Mask(240, 0, stor9.field_16) = 1
                      log MiningExtended(
                            uint256 end_time=endTime,
                            uint256 swap_time=stor11,
                            uint256 swap_end_time=stor12)
                  else:
                      Mask(248, 0, stor9.field_8) = 1
                      endTime = stor11
                      log WaitStarted(uint256 endTime=endTime)
  stor17 = submitted
  stor19 = 0
  stor18 = 0
  if stor18 + ((530 * submitted) - (530 * stor17) / 10000) > 0:
      call foundationAddress with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 2 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call owner with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 4 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call devAddress with:
         value stor18 + ((530 * submitted) - (530 * stor17) / 10000) / 4 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  swap = 0
  Mask(248, 0, stor9.field_8) = 0
  Mask(240, 0, stor9.field_16) = 0
  endTime = block.timestamp + (120 * 24 * 3600)
  stor11 = endTime + (24 * 3600)
  stor12 = stor11 + (24 * 3600)
  stor13 = block.timestamp + (168 * 24 * 3600)
  stor14 = stor13 + (120 * 24 * 3600)
  stor15 = stor14 + (24 * 3600)
  stor17 = 0
  submitted = 0
  stor19 = 0
  payRate = 0
  tier = 0
  log MiningStart(
        uint256 end_time=endTime,
        uint256 swap_time=stor11,
        uint256 swap_end_time=stor12)

def _fallback(?) payable: # default function
  require caller
  require tier != 5
  require not swap
  require not wait
  if submitted + call.value <= stor0:
      submitted += call.value
      require tier < stor2.length
      if submitted + call.value <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] += call.value * stor3[stor5]
          totalSupply += call.value * stor3[stor5]
          log Mined(
                address miner=(call.value * stor3[stor5]),
                uint256 amount=caller)
          log Transfer(
                address from=(call.value * stor3[stor5]),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if submitted + call.value <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if submitted + call.value <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if submitted + call.value <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if tier == 5:
          if tier == 5:
              if tier == 5:
                  if submitted + call.value <= stor2[stor5]:
                      require tier < stor3.length
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require tier < stor2.length
                  require tier < stor3.length
                  tier++
                  if tier == 5:
                      if tier == 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                  else:
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
              else:
                  if tier == 5:
                      if submitted + call.value <= stor2[stor5]:
                          require tier < stor3.length
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
          else:
              if tier == 5:
                  if tier == 5:
                      if submitted + call.value <= stor2[stor5]:
                          require tier < stor3.length
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
              else:
                  if tier == 5:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              log Mined(
                                    address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    uint256 amount=caller)
                              log Transfer(
                                    address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    address to=this.address,
                                    uint256 value=caller)
                              stop
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                              if tier != 5:
                                  require tier < stor2.length
                          else:
                              require tier < stor2.length
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
      else:
          if tier == 5:
              if tier == 5:
                  if tier == 5:
                      if submitted + call.value <= stor2[stor5]:
                          require tier < stor3.length
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
              else:
                  if tier == 5:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              log Mined(
                                    address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    uint256 amount=caller)
                              log Transfer(
                                    address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    address to=this.address,
                                    uint256 value=caller)
                              stop
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                              if tier != 5:
                                  require tier < stor2.length
                          else:
                              require tier < stor2.length
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
          else:
              if tier == 5:
                  if tier == 5:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                  else:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              log Mined(
                                    address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    uint256 amount=caller)
                              log Transfer(
                                    address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    address to=this.address,
                                    uint256 value=caller)
                              stop
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                              if tier != 5:
                                  require tier < stor2.length
                          else:
                              require tier < stor2.length
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
              else:
                  if tier == 5:
                      if tier == 5:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if submitted + call.value <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
                      else:
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              log Mined(
                                    address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    uint256 amount=caller)
                              log Transfer(
                                    address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                    address to=this.address,
                                    uint256 value=caller)
                              stop
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if submitted + call.value <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                              if tier != 5:
                                  require tier < stor2.length
                          else:
                              require tier < stor2.length
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
                  else:
                      if submitted + call.value <= stor2[stor5]:
                          require tier < stor3.length
                          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          log Mined(
                                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                uint256 amount=caller)
                          log Transfer(
                                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + (submitted * stor3[stor5]) + (call.value * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                                address to=this.address,
                                uint256 value=caller)
                          stop
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      require tier < stor2.length
                      if submitted + call.value <= stor2[stor5]:
                          require tier < stor3.length
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      if tier == 5:
                          if tier == 5:
                              if tier != 5:
                                  require tier < stor2.length
                          else:
                              require tier < stor2.length
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
                      else:
                          require tier < stor2.length
                          if tier == 5:
                              if tier == 5:
                              else:
                                  if submitted + call.value > stor2[stor5]:
                          else:
                              if tier == 5:
                                  if submitted + call.value > stor2[stor5]:
                              else:
                                  if submitted + call.value <= stor2[stor5]:
                                      require tier < stor3.length
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require tier < stor2.length
  else:
      call caller with:
         value submitted + call.value + -stor0 - 1 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      submitted = stor0 + 1
      require tier < stor2.length
      if stor0 + 1 <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] + stor3[stor5] - (submitted * stor3[stor5]) + (stor0 * stor3[stor5])
          totalSupply = totalSupply + stor3[stor5] - (submitted * stor3[stor5]) + (stor0 * stor3[stor5])
          log Mined(
                address miner=(stor3[stor5] - (submitted * stor3[stor5]) + (stor0 * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=(stor3[stor5] - (submitted * stor3[stor5]) + (stor0 * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if stor0 + 1 <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if stor0 + 1 <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if stor0 + 1 <= stor2[stor5]:
          require tier < stor3.length
          balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
          log Mined(
                address miner=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                uint256 amount=caller)
          log Transfer(
                address from=((-1 * submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])),
                address to=this.address,
                uint256 value=caller)
          stop
      require tier < stor2.length
      require tier < stor3.length
      tier++
      require tier < stor2.length
      if tier == 5:
          if stor0 + 1 <= stor2[stor5]:
              require tier < stor3.length
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          require tier < stor2.length
          require tier < stor3.length
          tier++
          if tier == 5:
              if tier == 5:
                  require tier < stor2.length
                  if tier == 5:
                      if tier == 5:
                          if tier == 5:
                          else:
                              if stor0 + 1 > stor2[stor5]:
                      else:
                          if tier == 5:
                              if stor0 + 1 > stor2[stor5]:
                          else:
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                  else:
                      if tier == 5:
                          if tier == 5:
                              if stor0 + 1 > stor2[stor5]:
                          else:
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                      else:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
              else:
                  if tier == 5:
                      require tier < stor2.length
                      if tier == 5:
                          if tier == 5:
                              if stor0 + 1 > stor2[stor5]:
                          else:
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                      else:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                  else:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
          else:
              if tier == 5:
                  if tier == 5:
                      require tier < stor2.length
                      if tier == 5:
                          if tier == 5:
                              if stor0 + 1 > stor2[stor5]:
                          else:
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                      else:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                  else:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
              else:
                  if tier == 5:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                  else:
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
      else:
          if tier == 5:
              if stor0 + 1 <= stor2[stor5]:
                  require tier < stor3.length
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require tier < stor2.length
              require tier < stor3.length
              tier++
              if tier == 5:
                  if tier == 5:
                      require tier < stor2.length
                      if tier == 5:
                          if tier == 5:
                              if stor0 + 1 > stor2[stor5]:
                          else:
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                      else:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                  else:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
              else:
                  if tier == 5:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                  else:
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
          else:
              if tier == 5:
                  if stor0 + 1 <= stor2[stor5]:
                      require tier < stor3.length
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require tier < stor2.length
                  require tier < stor3.length
                  tier++
                  if tier == 5:
                      if tier == 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          if tier == 5:
                          else:
                              require tier < stor3.length
                              tier++
                      else:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                  else:
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
              else:
                  if tier == 5:
                      if stor0 + 1 <= stor2[stor5]:
                          require tier < stor3.length
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require tier < stor2.length
                      require tier < stor3.length
                      tier++
                      if tier == 5:
                          if tier != 5:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                      else:
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                  else:
                      if tier == 5:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          require tier < stor2.length
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require tier < stor2.length
                          require tier < stor3.length
                          tier++
                          if tier == 5:
                          else:
                              if tier != 5:
                      else:
                          if stor0 + 1 <= stor2[stor5]:
                              require tier < stor3.length
                              balanceOf[caller] = balanceOf[caller] - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                              totalSupply = totalSupply - (submitted * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) - (stor2[stor5] * stor3[stor5]) + (stor2[stor5] * stor3[stor5]) + stor3[stor5] + (stor0 * stor3[stor5]) - (stor2[stor5] * stor3[stor5])
                          else:
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              require tier < stor2.length
                              if stor0 + 1 <= stor2[stor5]:
                                  require tier < stor3.length
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require tier < stor2.length
                              require tier < stor3.length
                              tier++
                              if tier == 5:
                                  if tier != 5:
                              else:
                                  if tier != 5:
                                      require tier < stor2.length
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


