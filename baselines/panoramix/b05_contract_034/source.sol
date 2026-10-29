# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  EGGS_TO_HATCH_1SHRIMP is uint256 at storage 0
  stor1 is uint256 at storage 1
  stor2 is uint256 at storage 2
  initialized is uint8 at storage 3
  ceoAddress is address at storage 3 offset 8
  hatcheryShrimp is mapping of uint256 at storage 4
  claimedEggs is mapping of uint256 at storage 5
  lastHatch is mapping of uint256 at storage 6
  referrals is mapping of address at storage 7
  marketEggs is uint256 at storage 8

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
  return hatcheryShrimp[_param1]

def referrals(address _param1): # not payable
  return referrals[_param1]

def getMyShrimp(): # not payable
  return hatcheryShrimp[caller]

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
  require 4 * amount / amount == 4
  return (4 * amount / 100)

def getEggsSinceLastHatch(address adr): # not payable
  require lastHatch[address(adr)] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[address(adr)]:
      if not EGGS_TO_HATCH_1SHRIMP:
          return 0
      if hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[address(adr)]:
          return (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP)
  else:
      if not block.timestamp - lastHatch[address(adr)]:
          return 0
      if (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) / block.timestamp - lastHatch[address(adr)] == hatcheryShrimp[address(adr)]:
          return ((block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]))
  revert

def getMyEggs(): # not payable
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]:
              if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller])
  else:
      if not block.timestamp - lastHatch[caller]:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]:
              if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller])
  revert

def calculateTrade(uint256 rt, uint256 rs, uint256 bs): # not payable
  if not stor1:
      if not stor2:
          if rt:
              if (0 / rt) + stor2 >= stor2:
                  if (0 / rt) + stor2:
                      return (0 / (0 / rt) + stor2)
      else:
          if rt * stor2 / stor2 == rt:
              if rt * stor2 >= 0:
                  if rt:
                      if (rt * stor2 / rt) + stor2 >= stor2:
                          if (rt * stor2 / rt) + stor2:
                              return (0 / (rt * stor2 / rt) + stor2)
  else:
      if bs * stor1 / stor1 == bs:
          if not stor1:
              if not stor2:
                  if rt:
                      if (0 / rt) + stor2 >= stor2:
                          if (0 / rt) + stor2:
                              return (bs * stor1 / (0 / rt) + stor2)
              else:
                  if rt * stor2 / stor2 == rt:
                      if rt * stor2 >= 0:
                          if rt:
                              if (rt * stor2 / rt) + stor2 >= stor2:
                                  if (rt * stor2 / rt) + stor2:
                                      return (bs * stor1 / (rt * stor2 / rt) + stor2)
          else:
              if rs * stor1 / stor1 == rs:
                  if not stor2:
                      if rs * stor1 >= rs * stor1:
                          if rt:
                              if (rs * stor1 / rt) + stor2 >= stor2:
                                  if (rs * stor1 / rt) + stor2:
                                      return (bs * stor1 / (rs * stor1 / rt) + stor2)
                  else:
                      if rt * stor2 / stor2 == rt:
                          if (rt * stor2) + (rs * stor1) >= rs * stor1:
                              if rt:
                                  if ((rt * stor2) + (rs * stor1) / rt) + stor2 >= stor2:
                                      if ((rt * stor2) + (rs * stor1) / rt) + stor2:
                                          return (bs * stor1 / ((rt * stor2) + (rs * stor1) / rt) + stor2)
  revert

def calculateEggBuySimple(uint256 eth): # not payable
  if not stor1:
      if not stor2:
          if eth:
              if (0 / eth) + stor2 >= stor2:
                  if (0 / eth) + stor2:
                      return (0 / (0 / eth) + stor2)
      else:
          if eth * stor2 / stor2 == eth:
              if eth * stor2 >= 0:
                  if eth:
                      if (eth * stor2 / eth) + stor2 >= stor2:
                          if (eth * stor2 / eth) + stor2:
                              return (0 / (eth * stor2 / eth) + stor2)
  else:
      if marketEggs * stor1 / stor1 == marketEggs:
          if not stor1:
              if not stor2:
                  if eth:
                      if (0 / eth) + stor2 >= stor2:
                          if (0 / eth) + stor2:
                              return (marketEggs * stor1 / (0 / eth) + stor2)
              else:
                  if eth * stor2 / stor2 == eth:
                      if eth * stor2 >= 0:
                          if eth:
                              if (eth * stor2 / eth) + stor2 >= stor2:
                                  if (eth * stor2 / eth) + stor2:
                                      return (marketEggs * stor1 / (eth * stor2 / eth) + stor2)
          else:
              if eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address):
                  if not stor2:
                      if eth.balance(this.address) * stor1 >= eth.balance(this.address) * stor1:
                          if eth:
                              if (eth.balance(this.address) * stor1 / eth) + stor2 >= stor2:
                                  if (eth.balance(this.address) * stor1 / eth) + stor2:
                                      return (marketEggs * stor1 / (eth.balance(this.address) * stor1 / eth) + stor2)
                  else:
                      if eth * stor2 / stor2 == eth:
                          if (eth * stor2) + (eth.balance(this.address) * stor1) >= eth.balance(this.address) * stor1:
                              if eth:
                                  if ((eth * stor2) + (eth.balance(this.address) * stor1) / eth) + stor2 >= stor2:
                                      if ((eth * stor2) + (eth.balance(this.address) * stor1) / eth) + stor2:
                                          return (marketEggs * stor1 / ((eth * stor2) + (eth.balance(this.address) * stor1) / eth) + stor2)
  revert

def calculateEggSell(uint256 eggs): # not payable
  if not stor1:
      if not stor2:
          if eggs:
              if (0 / eggs) + stor2 >= stor2:
                  if (0 / eggs) + stor2:
                      return (0 / (0 / eggs) + stor2)
      else:
          if eggs * stor2 / stor2 == eggs:
              if eggs * stor2 >= 0:
                  if eggs:
                      if (eggs * stor2 / eggs) + stor2 >= stor2:
                          if (eggs * stor2 / eggs) + stor2:
                              return (0 / (eggs * stor2 / eggs) + stor2)
  else:
      if eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address):
          if not stor1:
              if not stor2:
                  if eggs:
                      if (0 / eggs) + stor2 >= stor2:
                          if (0 / eggs) + stor2:
                              return (eth.balance(this.address) * stor1 / (0 / eggs) + stor2)
              else:
                  if eggs * stor2 / stor2 == eggs:
                      if eggs * stor2 >= 0:
                          if eggs:
                              if (eggs * stor2 / eggs) + stor2 >= stor2:
                                  if (eggs * stor2 / eggs) + stor2:
                                      return (eth.balance(this.address) * stor1 / (eggs * stor2 / eggs) + stor2)
          else:
              if marketEggs * stor1 / stor1 == marketEggs:
                  if not stor2:
                      if marketEggs * stor1 >= marketEggs * stor1:
                          if eggs:
                              if (marketEggs * stor1 / eggs) + stor2 >= stor2:
                                  if (marketEggs * stor1 / eggs) + stor2:
                                      return (eth.balance(this.address) * stor1 / (marketEggs * stor1 / eggs) + stor2)
                  else:
                      if eggs * stor2 / stor2 == eggs:
                          if (eggs * stor2) + (marketEggs * stor1) >= marketEggs * stor1:
                              if eggs:
                                  if ((eggs * stor2) + (marketEggs * stor1) / eggs) + stor2 >= stor2:
                                      if ((eggs * stor2) + (marketEggs * stor1) / eggs) + stor2:
                                          return (eth.balance(this.address) * stor1 / ((eggs * stor2) + (marketEggs * stor1) / eggs) + stor2)
  revert

def calculateEggBuy(uint256 eth, uint256 contractBalance): # not payable
  if not stor1:
      if not stor2:
          if eth:
              if (0 / eth) + stor2 >= stor2:
                  if (0 / eth) + stor2:
                      return (0 / (0 / eth) + stor2)
      else:
          if eth * stor2 / stor2 == eth:
              if eth * stor2 >= 0:
                  if eth:
                      if (eth * stor2 / eth) + stor2 >= stor2:
                          if (eth * stor2 / eth) + stor2:
                              return (0 / (eth * stor2 / eth) + stor2)
  else:
      if marketEggs * stor1 / stor1 == marketEggs:
          if not stor1:
              if not stor2:
                  if eth:
                      if (0 / eth) + stor2 >= stor2:
                          if (0 / eth) + stor2:
                              return (marketEggs * stor1 / (0 / eth) + stor2)
              else:
                  if eth * stor2 / stor2 == eth:
                      if eth * stor2 >= 0:
                          if eth:
                              if (eth * stor2 / eth) + stor2 >= stor2:
                                  if (eth * stor2 / eth) + stor2:
                                      return (marketEggs * stor1 / (eth * stor2 / eth) + stor2)
          else:
              if contractBalance * stor1 / stor1 == contractBalance:
                  if not stor2:
                      if contractBalance * stor1 >= contractBalance * stor1:
                          if eth:
                              if (contractBalance * stor1 / eth) + stor2 >= stor2:
                                  if (contractBalance * stor1 / eth) + stor2:
                                      return (marketEggs * stor1 / (contractBalance * stor1 / eth) + stor2)
                  else:
                      if eth * stor2 / stor2 == eth:
                          if (eth * stor2) + (contractBalance * stor1) >= contractBalance * stor1:
                              if eth:
                                  if ((eth * stor2) + (contractBalance * stor1) / eth) + stor2 >= stor2:
                                      if ((eth * stor2) + (contractBalance * stor1) / eth) + stor2:
                                          return (marketEggs * stor1 / ((eth * stor2) + (contractBalance * stor1) / eth) + stor2)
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
          require (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
          hatcheryShrimp[caller] += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor7[caller]] >= claimedEggs[stor7[caller]]
          claimedEggs[stor7[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
          hatcheryShrimp[caller] += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 5) + claimedEggs[stor7[caller]] >= claimedEggs[stor7[caller]]
          claimedEggs[stor7[caller]] += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 5
          require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] / 10
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
          hatcheryShrimp[caller] += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor7[caller]] >= claimedEggs[stor7[caller]]
          claimedEggs[stor7[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
          hatcheryShrimp[caller] += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / 5) + claimedEggs[stor7[caller]] >= claimedEggs[stor7[caller]]
          claimedEggs[stor7[caller]] += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / 5
          require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] / 10

def buyEggs() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  if not stor1:
      if not stor2:
          require call.value
          require (0 / call.value) + stor2 >= stor2
          require (0 / call.value) + stor2
          if not 0 / (0 / call.value) + stor2:
              require 0 <= 0 / (0 / call.value) + stor2
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 4 * call.value / call.value == 4
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              require (0 / (0 / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] += 0 / (0 / call.value) + stor2
          else:
              require 4 * 0 / (0 / call.value) + stor2 / 0 / (0 / call.value) + stor2 == 4
              require 4 * 0 / (0 / call.value) + stor2 / 100 <= 0 / (0 / call.value) + stor2
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 4 * call.value / call.value == 4
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              require (0 / (0 / call.value) + stor2) - (4 * 0 / (0 / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] = (0 / (0 / call.value) + stor2) - (4 * 0 / (0 / call.value) + stor2 / 100) + claimedEggs[caller]
      else:
          require call.value * stor2 / stor2 == call.value
          require call.value * stor2 >= 0
          require call.value
          require (call.value * stor2 / call.value) + stor2 >= stor2
          require (call.value * stor2 / call.value) + stor2
          if not 0 / (call.value * stor2 / call.value) + stor2:
              require 0 <= 0 / (call.value * stor2 / call.value) + stor2
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 4 * call.value / call.value == 4
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              require (0 / (call.value * stor2 / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] += 0 / (call.value * stor2 / call.value) + stor2
          else:
              require 4 * 0 / (call.value * stor2 / call.value) + stor2 / 0 / (call.value * stor2 / call.value) + stor2 == 4
              require 4 * 0 / (call.value * stor2 / call.value) + stor2 / 100 <= 0 / (call.value * stor2 / call.value) + stor2
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require 4 * call.value / call.value == 4
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              require (0 / (call.value * stor2 / call.value) + stor2) - (4 * 0 / (call.value * stor2 / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
              claimedEggs[caller] = (0 / (call.value * stor2 / call.value) + stor2) - (4 * 0 / (call.value * stor2 / call.value) + stor2 / 100) + claimedEggs[caller]
  else:
      require marketEggs * stor1 / stor1 == marketEggs
      if not stor1:
          if not stor2:
              require call.value
              require (0 / call.value) + stor2 >= stor2
              require (0 / call.value) + stor2
              if not marketEggs * stor1 / (0 / call.value) + stor2:
                  require 0 <= marketEggs * stor1 / (0 / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / (0 / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor1 / (0 / call.value) + stor2
              else:
                  require 4 * marketEggs * stor1 / (0 / call.value) + stor2 / marketEggs * stor1 / (0 / call.value) + stor2 == 4
                  require 4 * marketEggs * stor1 / (0 / call.value) + stor2 / 100 <= marketEggs * stor1 / (0 / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / (0 / call.value) + stor2) - (4 * marketEggs * stor1 / (0 / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor1 / (0 / call.value) + stor2) - (4 * marketEggs * stor1 / (0 / call.value) + stor2 / 100) + claimedEggs[caller]
          else:
              require call.value * stor2 / stor2 == call.value
              require call.value * stor2 >= 0
              require call.value
              require (call.value * stor2 / call.value) + stor2 >= stor2
              require (call.value * stor2 / call.value) + stor2
              if not marketEggs * stor1 / (call.value * stor2 / call.value) + stor2:
                  require 0 <= marketEggs * stor1 / (call.value * stor2 / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / (call.value * stor2 / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor1 / (call.value * stor2 / call.value) + stor2
              else:
                  require 4 * marketEggs * stor1 / (call.value * stor2 / call.value) + stor2 / marketEggs * stor1 / (call.value * stor2 / call.value) + stor2 == 4
                  require 4 * marketEggs * stor1 / (call.value * stor2 / call.value) + stor2 / 100 <= marketEggs * stor1 / (call.value * stor2 / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / (call.value * stor2 / call.value) + stor2) - (4 * marketEggs * stor1 / (call.value * stor2 / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor1 / (call.value * stor2 / call.value) + stor2) - (4 * marketEggs * stor1 / (call.value * stor2 / call.value) + stor2 / 100) + claimedEggs[caller]
      else:
          require (eth.balance(this.address) * stor1) - (call.value * stor1) / stor1 == eth.balance(this.address) - call.value
          if not stor2:
              require call.value
              require ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 >= stor2
              require ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
              if not marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2:
                  require 0 <= marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
              else:
                  require 4 * marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 == 4
                  require 4 * marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100 <= marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) - (4 * marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) - (4 * marketEggs * stor1 / ((eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100) + claimedEggs[caller]
          else:
              require call.value * stor2 / stor2 == call.value
              require call.value * stor2 >= 0
              require call.value
              require ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 >= stor2
              require ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
              if not marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2:
                  require 0 <= marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
              else:
                  require 4 * marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 == 4
                  require 4 * marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100 <= marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require 4 * call.value / call.value == 4
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) - (4 * marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2) - (4 * marketEggs * stor1 / ((call.value * stor2) + (eth.balance(this.address) * stor1) - (call.value * stor1) / call.value) + stor2 / 100) + claimedEggs[caller]

def sellEggs(): # not payable
  require initialized
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor1:
              if not stor2:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor2 >= stor2
                  require (0 / claimedEggs[caller]) + stor2
                  if not 0 / (0 / claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 0 / (0 / claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100 <= 0 / (0 / claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor2) - (4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                  require claimedEggs[caller] * stor2 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 >= stor2
                  require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                  if not 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 <= 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2) - (4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address)
              if not stor1:
                  if not stor2:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor2 >= stor2
                      require (0 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                      require claimedEggs[caller] * stor2 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 >= stor2
                      require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor1 / stor1 == marketEggs
                  if not stor2:
                      require marketEggs * stor1 >= marketEggs * stor1
                      require claimedEggs[caller]
                      require (marketEggs * stor1 / claimedEggs[caller]) + stor2 >= stor2
                      require (marketEggs * stor1 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor2) + (marketEggs * stor1) >= marketEggs * stor1
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 >= stor2
                      require ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor1:
              if not stor2:
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                  require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                  if not 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / stor2 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) >= 0
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                  require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                  require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                  if not 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address)
              if not stor1:
                  if not stor2:
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                      require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / stor2 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) >= 0
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor1 / stor1 == marketEggs
                  if not stor2:
                      require marketEggs * stor1 >= marketEggs * stor1
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                      require (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) / stor2 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) >= marketEggs * stor1
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 >= stor2
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor1:
              if not stor2:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor2 >= stor2
                  require (0 / claimedEggs[caller]) + stor2
                  if not 0 / (0 / claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 0 / (0 / claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100 <= 0 / (0 / claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor2) - (4 * 0 / (0 / claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                  require claimedEggs[caller] * stor2 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 >= stor2
                  require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                  if not 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 <= 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2) - (4 * 0 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address)
              if not stor1:
                  if not stor2:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor2 >= stor2
                      require (0 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (0 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                      require claimedEggs[caller] * stor2 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 >= stor2
                      require (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (claimedEggs[caller] * stor2 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor1 / stor1 == marketEggs
                  if not stor2:
                      require marketEggs * stor1 >= marketEggs * stor1
                      require claimedEggs[caller]
                      require (marketEggs * stor1 / claimedEggs[caller]) + stor2 >= stor2
                      require (marketEggs * stor1 / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require claimedEggs[caller] * stor2 / stor2 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor2) + (marketEggs * stor1) >= marketEggs * stor1
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 >= stor2
                      require ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((claimedEggs[caller] * stor2) + (marketEggs * stor1) / claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor1:
              if not stor2:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                  require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                  require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                  if not 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / stor2 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                  require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) >= 0
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                  require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                  require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                  if not 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      call caller with:
                         value 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 4 * 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 4 * 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      call caller with:
                         value (0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * 0 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require eth.balance(this.address) * stor1 / stor1 == eth.balance(this.address)
              if not stor1:
                  if not stor2:
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                      require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / stor2 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) >= 0
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                      require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require marketEggs * stor1 / stor1 == marketEggs
                  if not stor2:
                      require marketEggs * stor1 >= marketEggs * stor1
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                      require (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / (marketEggs * stor1 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) / stor2 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require (block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) >= marketEggs * stor1
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 >= stor2
                      require ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                      if not eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2:
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 == 4
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100 <= eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2
                          call caller with:
                             value (eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2) - (4 * eth.balance(this.address) * stor1 / ((block.timestamp * hatcheryShrimp[caller] * stor2) - (lastHatch[caller] * hatcheryShrimp[caller] * stor2) + (claimedEggs[caller] * stor2) + (marketEggs * stor1) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller]) + stor2 / 100) wei
                               gas 2300 * is_zero(value) wei
  require ext_call.success


