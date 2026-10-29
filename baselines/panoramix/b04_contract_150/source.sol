# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  EGGS_TO_HATCH_1SHRIMP is uint256 at storage 0
  STARTING_SHRIMP is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  initialized is uint8 at storage 4
  ceoAddress is address at storage 4 offset 8
  hatcheryShrimp is mapping of struct at storage 5
  claimedEggs is mapping of uint256 at storage 6
  lastHatch is mapping of uint256 at storage 7
  referrals is mapping of address at storage 8
  marketEggs is uint256 at storage 9

def ceoAddress(): # not payable
  return ceoAddress

def initialized(): # not payable
  return bool(initialized)

def marketEggs(): # not payable
  return marketEggs

def lastHatch(address _param1): # not payable
  return lastHatch[_param1]

def claimedEggs(address _param1): # not payable
  return claimedEggs[_param1]

def EGGS_TO_HATCH_1SHRIMP(): # not payable
  return EGGS_TO_HATCH_1SHRIMP

def hatcheryShrimp(address _param1): # not payable
  return hatcheryShrimp[_param1].field_0

def referrals(address _param1): # not payable
  return referrals[_param1]

def getMyShrimp(): # not payable
  return hatcheryShrimp[caller].field_0

def STARTING_SHRIMP(): # not payable
  return STARTING_SHRIMP

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def seedMarket(uint256 eggs) payable: 
  require not marketEggs
  initialized = 1
  marketEggs = eggs

def devFee(uint256 amount): # not payable
  if not amount:
      return 0
  require 5 * amount / amount == 5
  return (5 * amount / 100)

def getFreeShrimp(): # not payable
  require initialized
  require not hatcheryShrimp[caller].field_0
  lastHatch[caller] = block.timestamp
  hatcheryShrimp[caller].field_0 = STARTING_SHRIMP

def getEggsSinceLastHatch(address adr): # not payable
  require lastHatch[address(adr)] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[address(adr)]:
      if not EGGS_TO_HATCH_1SHRIMP:
          return 0
      if hatcheryShrimp[address(adr)].field_0 * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[address(adr)].field_0:
          return (hatcheryShrimp[address(adr)].field_0 * EGGS_TO_HATCH_1SHRIMP)
  else:
      if not block.timestamp - lastHatch[address(adr)]:
          return 0
      if (block.timestamp * hatcheryShrimp[address(adr)].field_0) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)].field_0) / block.timestamp - lastHatch[address(adr)] == hatcheryShrimp[address(adr)].field_0:
          return ((block.timestamp * hatcheryShrimp[address(adr)].field_0) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)].field_0))
  revert

def getMyEggs(): # not payable
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0:
              if (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller])
  else:
      if not block.timestamp - lastHatch[caller]:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0:
              if (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller])
  revert

def calculateTrade(uint256 rt, uint256 rs, uint256 bs): # not payable
  if not stor2:
      if not stor3:
          if rt:
              if (0 / rt) + stor3 >= stor3:
                  if (0 / rt) + stor3:
                      return (0 / (0 / rt) + stor3)
      else:
          if rt * stor3 / stor3 == rt:
              if rt * stor3 >= 0:
                  if rt:
                      if (rt * stor3 / rt) + stor3 >= stor3:
                          if (rt * stor3 / rt) + stor3:
                              return (0 / (rt * stor3 / rt) + stor3)
  else:
      if bs * stor2 / stor2 == bs:
          if not stor2:
              if not stor3:
                  if rt:
                      if (0 / rt) + stor3 >= stor3:
                          if (0 / rt) + stor3:
                              return (bs * stor2 / (0 / rt) + stor3)
              else:
                  if rt * stor3 / stor3 == rt:
                      if rt * stor3 >= 0:
                          if rt:
                              if (rt * stor3 / rt) + stor3 >= stor3:
                                  if (rt * stor3 / rt) + stor3:
                                      return (bs * stor2 / (rt * stor3 / rt) + stor3)
          else:
              if rs * stor2 / stor2 == rs:
                  if not stor3:
                      if rs * stor2 >= rs * stor2:
                          if rt:
                              if (rs * stor2 / rt) + stor3 >= stor3:
                                  if (rs * stor2 / rt) + stor3:
                                      return (bs * stor2 / (rs * stor2 / rt) + stor3)
                  else:
                      if rt * stor3 / stor3 == rt:
                          if (rt * stor3) + (rs * stor2) >= rs * stor2:
                              if rt:
                                  if ((rt * stor3) + (rs * stor2) / rt) + stor3 >= stor3:
                                      if ((rt * stor3) + (rs * stor2) / rt) + stor3:
                                          return (bs * stor2 / ((rt * stor3) + (rs * stor2) / rt) + stor3)
  revert

def calculateEggBuySimple(uint256 eth): # not payable
  if not stor2:
      if not stor3:
          if eth:
              if (0 / eth) + stor3 >= stor3:
                  if (0 / eth) + stor3:
                      return (0 / (0 / eth) + stor3)
      else:
          if eth * stor3 / stor3 == eth:
              if eth * stor3 >= 0:
                  if eth:
                      if (eth * stor3 / eth) + stor3 >= stor3:
                          if (eth * stor3 / eth) + stor3:
                              return (0 / (eth * stor3 / eth) + stor3)
  else:
      if marketEggs * stor2 / stor2 == marketEggs:
          if not stor2:
              if not stor3:
                  if eth:
                      if (0 / eth) + stor3 >= stor3:
                          if (0 / eth) + stor3:
                              return (marketEggs * stor2 / (0 / eth) + stor3)
              else:
                  if eth * stor3 / stor3 == eth:
                      if eth * stor3 >= 0:
                          if eth:
                              if (eth * stor3 / eth) + stor3 >= stor3:
                                  if (eth * stor3 / eth) + stor3:
                                      return (marketEggs * stor2 / (eth * stor3 / eth) + stor3)
          else:
              if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                  if not stor3:
                      if eth.balance(this.address) * stor2 >= eth.balance(this.address) * stor2:
                          if eth:
                              if (eth.balance(this.address) * stor2 / eth) + stor3 >= stor3:
                                  if (eth.balance(this.address) * stor2 / eth) + stor3:
                                      return (marketEggs * stor2 / (eth.balance(this.address) * stor2 / eth) + stor3)
                  else:
                      if eth * stor3 / stor3 == eth:
                          if (eth * stor3) + (eth.balance(this.address) * stor2) >= eth.balance(this.address) * stor2:
                              if eth:
                                  if ((eth * stor3) + (eth.balance(this.address) * stor2) / eth) + stor3 >= stor3:
                                      if ((eth * stor3) + (eth.balance(this.address) * stor2) / eth) + stor3:
                                          return (marketEggs * stor2 / ((eth * stor3) + (eth.balance(this.address) * stor2) / eth) + stor3)
  revert

def calculateEggSell(uint256 eggs): # not payable
  if not stor2:
      if not stor3:
          if eggs:
              if (0 / eggs) + stor3 >= stor3:
                  if (0 / eggs) + stor3:
                      return (0 / (0 / eggs) + stor3)
      else:
          if eggs * stor3 / stor3 == eggs:
              if eggs * stor3 >= 0:
                  if eggs:
                      if (eggs * stor3 / eggs) + stor3 >= stor3:
                          if (eggs * stor3 / eggs) + stor3:
                              return (0 / (eggs * stor3 / eggs) + stor3)
  else:
      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
          if not stor2:
              if not stor3:
                  if eggs:
                      if (0 / eggs) + stor3 >= stor3:
                          if (0 / eggs) + stor3:
                              return (eth.balance(this.address) * stor2 / (0 / eggs) + stor3)
              else:
                  if eggs * stor3 / stor3 == eggs:
                      if eggs * stor3 >= 0:
                          if eggs:
                              if (eggs * stor3 / eggs) + stor3 >= stor3:
                                  if (eggs * stor3 / eggs) + stor3:
                                      return (eth.balance(this.address) * stor2 / (eggs * stor3 / eggs) + stor3)
          else:
              if marketEggs * stor2 / stor2 == marketEggs:
                  if not stor3:
                      if marketEggs * stor2 >= marketEggs * stor2:
                          if eggs:
                              if (marketEggs * stor2 / eggs) + stor3 >= stor3:
                                  if (marketEggs * stor2 / eggs) + stor3:
                                      return (eth.balance(this.address) * stor2 / (marketEggs * stor2 / eggs) + stor3)
                  else:
                      if eggs * stor3 / stor3 == eggs:
                          if (eggs * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                              if eggs:
                                  if ((eggs * stor3) + (marketEggs * stor2) / eggs) + stor3 >= stor3:
                                      if ((eggs * stor3) + (marketEggs * stor2) / eggs) + stor3:
                                          return (eth.balance(this.address) * stor2 / ((eggs * stor3) + (marketEggs * stor2) / eggs) + stor3)
  revert

def calculateEggBuy(uint256 eth, uint256 contractBalance): # not payable
  if not stor2:
      if not stor3:
          if eth:
              if (0 / eth) + stor3 >= stor3:
                  if (0 / eth) + stor3:
                      return (0 / (0 / eth) + stor3)
      else:
          if eth * stor3 / stor3 == eth:
              if eth * stor3 >= 0:
                  if eth:
                      if (eth * stor3 / eth) + stor3 >= stor3:
                          if (eth * stor3 / eth) + stor3:
                              return (0 / (eth * stor3 / eth) + stor3)
  else:
      if marketEggs * stor2 / stor2 == marketEggs:
          if not stor2:
              if not stor3:
                  if eth:
                      if (0 / eth) + stor3 >= stor3:
                          if (0 / eth) + stor3:
                              return (marketEggs * stor2 / (0 / eth) + stor3)
              else:
                  if eth * stor3 / stor3 == eth:
                      if eth * stor3 >= 0:
                          if eth:
                              if (eth * stor3 / eth) + stor3 >= stor3:
                                  if (eth * stor3 / eth) + stor3:
                                      return (marketEggs * stor2 / (eth * stor3 / eth) + stor3)
          else:
              if contractBalance * stor2 / stor2 == contractBalance:
                  if not stor3:
                      if contractBalance * stor2 >= contractBalance * stor2:
                          if eth:
                              if (contractBalance * stor2 / eth) + stor3 >= stor3:
                                  if (contractBalance * stor2 / eth) + stor3:
                                      return (marketEggs * stor2 / (contractBalance * stor2 / eth) + stor3)
                  else:
                      if eth * stor3 / stor3 == eth:
                          if (eth * stor3) + (contractBalance * stor2) >= contractBalance * stor2:
                              if eth:
                                  if ((eth * stor3) + (contractBalance * stor2) / eth) + stor3 >= stor3:
                                      if ((eth * stor3) + (contractBalance * stor2) / eth) + stor3:
                                          return (marketEggs * stor2 / ((eth * stor3) + (contractBalance * stor2) / eth) + stor3)
  revert

def hatchEggs(address ref): # not payable
  require initialized
  if not referrals[caller]:
      if referrals[caller] != caller:
          referrals[caller] = ref
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller].field_0 >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0
          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller].field_0 >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 5
          require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 10
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller].field_0 >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require ((block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller].field_0 >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / 5
          require ((block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] / 10

def buyEggs() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  if not stor2:
      if not stor3:
          require call.value
          require (0 / call.value) + stor3 >= stor3
          require (0 / call.value) + stor3
          if not 0 / (0 / call.value) + stor3:
              require 0 <= 0 / (0 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] += 0 / (0 / call.value) + stor3
          else:
              require 5 * 0 / (0 / call.value) + stor3 / 0 / (0 / call.value) + stor3 == 5
              require 5 * 0 / (0 / call.value) + stor3 / 100 <= 0 / (0 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (0 / call.value) + stor3) - (5 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] = (0 / (0 / call.value) + stor3) - (5 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
      else:
          require call.value * stor3 / stor3 == call.value
          require call.value * stor3 >= 0
          require call.value
          require (call.value * stor3 / call.value) + stor3 >= stor3
          require (call.value * stor3 / call.value) + stor3
          if not 0 / (call.value * stor3 / call.value) + stor3:
              require 0 <= 0 / (call.value * stor3 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] += 0 / (call.value * stor3 / call.value) + stor3
          else:
              require 5 * 0 / (call.value * stor3 / call.value) + stor3 / 0 / (call.value * stor3 / call.value) + stor3 == 5
              require 5 * 0 / (call.value * stor3 / call.value) + stor3 / 100 <= 0 / (call.value * stor3 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (call.value * stor3 / call.value) + stor3) - (5 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] = (0 / (call.value * stor3 / call.value) + stor3) - (5 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
  else:
      require marketEggs * stor2 / stor2 == marketEggs
      if not stor2:
          if not stor3:
              require call.value
              require (0 / call.value) + stor3 >= stor3
              require (0 / call.value) + stor3
              if not marketEggs * stor2 / (0 / call.value) + stor3:
                  require 0 <= marketEggs * stor2 / (0 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor2 / (0 / call.value) + stor3
              else:
                  require 5 * marketEggs * stor2 / (0 / call.value) + stor3 / marketEggs * stor2 / (0 / call.value) + stor3 == 5
                  require 5 * marketEggs * stor2 / (0 / call.value) + stor3 / 100 <= marketEggs * stor2 / (0 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (0 / call.value) + stor3) - (5 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor2 / (0 / call.value) + stor3) - (5 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
          else:
              require call.value * stor3 / stor3 == call.value
              require call.value * stor3 >= 0
              require call.value
              require (call.value * stor3 / call.value) + stor3 >= stor3
              require (call.value * stor3 / call.value) + stor3
              if not marketEggs * stor2 / (call.value * stor3 / call.value) + stor3:
                  require 0 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
              else:
                  require 5 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 == 5
                  require 5 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (5 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (5 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
      else:
          require (eth.balance(this.address) * stor2) - (call.value * stor2) / stor2 == eth.balance(this.address) - call.value
          if not stor3:
              require call.value
              require ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 >= stor3
              require ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              if not marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                  require 0 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              else:
                  require 5 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 5
                  require 5 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (5 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (5 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]
          else:
              require call.value * stor3 / stor3 == call.value
              require call.value * stor3 >= 0
              require call.value
              require ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 >= stor3
              require ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              if not marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                  require 0 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              else:
                  require 5 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 5
                  require 5 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (5 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (5 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]

def sellEggs(): # not payable
  require initialized
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor3 >= stor3
                  require (0 / claimedEggs[caller]) + stor3
                  if not 0 / (0 / claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 0 / (0 / claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor3) - (5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                  require claimedEggs[caller] * stor3 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                  if not 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor3 >= stor3
                      require (0 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require claimedEggs[caller] * stor3 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require claimedEggs[caller]
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 >= stor3
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0
          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                  require (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                  if not 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 5 * 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * 0 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) >= 0
                  require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                  require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                  if not 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 5 * 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * 0 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                      require (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) >= 0
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                      require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 >= stor3
                      require ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller].field_0 * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor3 >= stor3
                  require (0 / claimedEggs[caller]) + stor3
                  if not 0 / (0 / claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 0 / (0 / claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor3) - (5 * 0 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                  require claimedEggs[caller] * stor3 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                  if not 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (5 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor3 >= stor3
                      require (0 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require claimedEggs[caller] * stor3 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require claimedEggs[caller]
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 >= stor3
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                  require (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                  require (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                  if not 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 5 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                  require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) >= 0
                  require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                  require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                  require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                  if not 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      call caller with:
                         value 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 5 * 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                      if not hatcheryShrimp[caller].field_0 / 3:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                          hatcheryShrimp[caller].field_0 = 0
                          hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 5 * 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      call caller with:
                         value (0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * 0 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                      require (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) >= 0
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                      require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 >= stor3
                      require ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3:
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 == 5
                          if not hatcheryShrimp[caller].field_0 / 3:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require 2 * hatcheryShrimp[caller].field_0 / 3 / hatcheryShrimp[caller].field_0 / 3 == 2
                              hatcheryShrimp[caller].field_0 = 0
                              hatcheryShrimp[caller].field_1 = uint255(hatcheryShrimp[caller].field_0 / 3)
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3) - (5 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


