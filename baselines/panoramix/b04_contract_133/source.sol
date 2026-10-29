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
  require amount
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
      if EGGS_TO_HATCH_1SHRIMP:
          if EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[address(adr)].field_0 / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[address(adr)].field_0:
              return (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[address(adr)].field_0)
  else:
      if not block.timestamp - lastHatch[address(adr)]:
          return 0
      if block.timestamp - lastHatch[address(adr)]:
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
          if EGGS_TO_HATCH_1SHRIMP:
              if EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0:
                  if claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]:
                      return (claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
  else:
      if not block.timestamp - lastHatch[caller]:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if block.timestamp - lastHatch[caller]:
              if (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0:
                  if claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]:
                      return (claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
  revert

def calculateTrade(uint256 rt, uint256 rs, uint256 bs): # not payable
  if not stor2:
      if not stor3:
          if rt:
              if stor3 + (0 / rt) >= stor3:
                  if stor3 + (0 / rt):
                      return (0 / stor3 + (0 / rt))
      else:
          if stor3:
              if stor3 * rt / stor3 == rt:
                  if stor3 * rt >= 0:
                      if rt:
                          if stor3 + (stor3 * rt / rt) >= stor3:
                              if stor3 + (stor3 * rt / rt):
                                  return (0 / stor3 + (stor3 * rt / rt))
  else:
      if stor2:
          if stor2 * bs / stor2 == bs:
              if not stor2:
                  if not stor3:
                      if rt:
                          if stor3 + (0 / rt) >= stor3:
                              if stor3 + (0 / rt):
                                  return (stor2 * bs / stor3 + (0 / rt))
                  else:
                      if stor3:
                          if stor3 * rt / stor3 == rt:
                              if stor3 * rt >= 0:
                                  if rt:
                                      if stor3 + (stor3 * rt / rt) >= stor3:
                                          if stor3 + (stor3 * rt / rt):
                                              return (stor2 * bs / stor3 + (stor3 * rt / rt))
              else:
                  if stor2:
                      if stor2 * rs / stor2 == rs:
                          if not stor3:
                              if stor2 * rs >= stor2 * rs:
                                  if rt:
                                      if stor3 + (stor2 * rs / rt) >= stor3:
                                          if stor3 + (stor2 * rs / rt):
                                              return (stor2 * bs / stor3 + (stor2 * rs / rt))
                          else:
                              if stor3:
                                  if stor3 * rt / stor3 == rt:
                                      if (stor2 * rs) + (stor3 * rt) >= stor2 * rs:
                                          if rt:
                                              if stor3 + ((stor2 * rs) + (stor3 * rt) / rt) >= stor3:
                                                  if stor3 + ((stor2 * rs) + (stor3 * rt) / rt):
                                                      return (stor2 * bs / stor3 + ((stor2 * rs) + (stor3 * rt) / rt))
  revert

def calculateEggBuySimple(uint256 eth): # not payable
  if not stor2:
      if not stor3:
          if eth:
              if stor3 + (0 / eth) >= stor3:
                  if stor3 + (0 / eth):
                      return (0 / stor3 + (0 / eth))
      else:
          if stor3:
              if stor3 * eth / stor3 == eth:
                  if stor3 * eth >= 0:
                      if eth:
                          if stor3 + (stor3 * eth / eth) >= stor3:
                              if stor3 + (stor3 * eth / eth):
                                  return (0 / stor3 + (stor3 * eth / eth))
  else:
      if stor2:
          if stor2 * marketEggs / stor2 == marketEggs:
              if not stor2:
                  if not stor3:
                      if eth:
                          if stor3 + (0 / eth) >= stor3:
                              if stor3 + (0 / eth):
                                  return (stor2 * marketEggs / stor3 + (0 / eth))
                  else:
                      if stor3:
                          if stor3 * eth / stor3 == eth:
                              if stor3 * eth >= 0:
                                  if eth:
                                      if stor3 + (stor3 * eth / eth) >= stor3:
                                          if stor3 + (stor3 * eth / eth):
                                              return (stor2 * marketEggs / stor3 + (stor3 * eth / eth))
              else:
                  if stor2:
                      if stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address):
                          if not stor3:
                              if stor2 * eth.balance(this.address) >= stor2 * eth.balance(this.address):
                                  if eth:
                                      if stor3 + (stor2 * eth.balance(this.address) / eth) >= stor3:
                                          if stor3 + (stor2 * eth.balance(this.address) / eth):
                                              return (stor2 * marketEggs / stor3 + (stor2 * eth.balance(this.address) / eth))
                          else:
                              if stor3:
                                  if stor3 * eth / stor3 == eth:
                                      if (stor2 * eth.balance(this.address)) + (stor3 * eth) >= stor2 * eth.balance(this.address):
                                          if eth:
                                              if stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth) >= stor3:
                                                  if stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth):
                                                      return (stor2 * marketEggs / stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth))
  revert

def calculateEggSell(uint256 eggs): # not payable
  if not stor2:
      if not stor3:
          if eggs:
              if stor3 + (0 / eggs) >= stor3:
                  if stor3 + (0 / eggs):
                      return (0 / stor3 + (0 / eggs))
      else:
          if stor3:
              if stor3 * eggs / stor3 == eggs:
                  if stor3 * eggs >= 0:
                      if eggs:
                          if stor3 + (stor3 * eggs / eggs) >= stor3:
                              if stor3 + (stor3 * eggs / eggs):
                                  return (0 / stor3 + (stor3 * eggs / eggs))
  else:
      if stor2:
          if stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address):
              if not stor2:
                  if not stor3:
                      if eggs:
                          if stor3 + (0 / eggs) >= stor3:
                              if stor3 + (0 / eggs):
                                  return (stor2 * eth.balance(this.address) / stor3 + (0 / eggs))
                  else:
                      if stor3:
                          if stor3 * eggs / stor3 == eggs:
                              if stor3 * eggs >= 0:
                                  if eggs:
                                      if stor3 + (stor3 * eggs / eggs) >= stor3:
                                          if stor3 + (stor3 * eggs / eggs):
                                              return (stor2 * eth.balance(this.address) / stor3 + (stor3 * eggs / eggs))
              else:
                  if stor2:
                      if stor2 * marketEggs / stor2 == marketEggs:
                          if not stor3:
                              if stor2 * marketEggs >= stor2 * marketEggs:
                                  if eggs:
                                      if stor3 + (stor2 * marketEggs / eggs) >= stor3:
                                          if stor3 + (stor2 * marketEggs / eggs):
                                              return (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / eggs))
                          else:
                              if stor3:
                                  if stor3 * eggs / stor3 == eggs:
                                      if (stor2 * marketEggs) + (stor3 * eggs) >= stor2 * marketEggs:
                                          if eggs:
                                              if stor3 + ((stor2 * marketEggs) + (stor3 * eggs) / eggs) >= stor3:
                                                  if stor3 + ((stor2 * marketEggs) + (stor3 * eggs) / eggs):
                                                      return (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * eggs) / eggs))
  revert

def calculateEggBuy(uint256 eth, uint256 contractBalance): # not payable
  if not stor2:
      if not stor3:
          if eth:
              if stor3 + (0 / eth) >= stor3:
                  if stor3 + (0 / eth):
                      return (0 / stor3 + (0 / eth))
      else:
          if stor3:
              if stor3 * eth / stor3 == eth:
                  if stor3 * eth >= 0:
                      if eth:
                          if stor3 + (stor3 * eth / eth) >= stor3:
                              if stor3 + (stor3 * eth / eth):
                                  return (0 / stor3 + (stor3 * eth / eth))
  else:
      if stor2:
          if stor2 * marketEggs / stor2 == marketEggs:
              if not stor2:
                  if not stor3:
                      if eth:
                          if stor3 + (0 / eth) >= stor3:
                              if stor3 + (0 / eth):
                                  return (stor2 * marketEggs / stor3 + (0 / eth))
                  else:
                      if stor3:
                          if stor3 * eth / stor3 == eth:
                              if stor3 * eth >= 0:
                                  if eth:
                                      if stor3 + (stor3 * eth / eth) >= stor3:
                                          if stor3 + (stor3 * eth / eth):
                                              return (stor2 * marketEggs / stor3 + (stor3 * eth / eth))
              else:
                  if stor2:
                      if stor2 * contractBalance / stor2 == contractBalance:
                          if not stor3:
                              if stor2 * contractBalance >= stor2 * contractBalance:
                                  if eth:
                                      if stor3 + (stor2 * contractBalance / eth) >= stor3:
                                          if stor3 + (stor2 * contractBalance / eth):
                                              return (stor2 * marketEggs / stor3 + (stor2 * contractBalance / eth))
                          else:
                              if stor3:
                                  if stor3 * eth / stor3 == eth:
                                      if (stor2 * contractBalance) + (stor3 * eth) >= stor2 * contractBalance:
                                          if eth:
                                              if stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth) >= stor3:
                                                  if stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth):
                                                      return (stor2 * marketEggs / stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth))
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
          require hatcheryShrimp[caller].field_0 + (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require claimedEggs[stor8[caller]] + (claimedEggs[caller] / 5) >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require marketEggs + (claimedEggs[caller] / 10) >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require EGGS_TO_HATCH_1SHRIMP
          require EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0
          require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require hatcheryShrimp[caller].field_0 + (claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / EGGS_TO_HATCH_1SHRIMP) >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require claimedEggs[stor8[caller]] + (claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / 5) >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / 5
          require marketEggs + (claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / 10) >= marketEggs
          marketEggs += claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) / 10
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require hatcheryShrimp[caller].field_0 + (claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP) >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require claimedEggs[stor8[caller]] + (claimedEggs[caller] / 5) >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require marketEggs + (claimedEggs[caller] / 10) >= marketEggs
          marketEggs += claimedEggs[caller] / 10
      else:
          require block.timestamp - lastHatch[caller]
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0
          require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]
          require EGGS_TO_HATCH_1SHRIMP
          require hatcheryShrimp[caller].field_0 + (claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / EGGS_TO_HATCH_1SHRIMP) >= hatcheryShrimp[caller].field_0
          hatcheryShrimp[caller].field_0 += claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / EGGS_TO_HATCH_1SHRIMP
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require claimedEggs[stor8[caller]] + (claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / 5) >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / 5
          require marketEggs + (claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / 10) >= marketEggs
          marketEggs += claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / 10

def buyEggs() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  if not stor2:
      if not stor3:
          require call.value
          require stor3 + (0 / call.value) >= stor3
          require stor3 + (0 / call.value)
          if not 0 / stor3 + (0 / call.value):
              require 0 <= 0 / stor3 + (0 / call.value)
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require call.value
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require claimedEggs[caller] + (0 / stor3 + (0 / call.value)) >= claimedEggs[caller]
              claimedEggs[caller] += 0 / stor3 + (0 / call.value)
          else:
              require 0 / stor3 + (0 / call.value)
              require 5 * 0 / stor3 + (0 / call.value) / 0 / stor3 + (0 / call.value) == 5
              require 5 * 0 / stor3 + (0 / call.value) / 100 <= 0 / stor3 + (0 / call.value)
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require call.value
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require claimedEggs[caller] + (0 / stor3 + (0 / call.value)) - (5 * 0 / stor3 + (0 / call.value) / 100) >= claimedEggs[caller]
              claimedEggs[caller] = claimedEggs[caller] + (0 / stor3 + (0 / call.value)) - (5 * 0 / stor3 + (0 / call.value) / 100)
      else:
          require stor3
          require stor3 * call.value / stor3 == call.value
          require stor3 * call.value >= 0
          require call.value
          require stor3 + (stor3 * call.value / call.value) >= stor3
          require stor3 + (stor3 * call.value / call.value)
          if not 0 / stor3 + (stor3 * call.value / call.value):
              require 0 <= 0 / stor3 + (stor3 * call.value / call.value)
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require call.value
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require claimedEggs[caller] + (0 / stor3 + (stor3 * call.value / call.value)) >= claimedEggs[caller]
              claimedEggs[caller] += 0 / stor3 + (stor3 * call.value / call.value)
          else:
              require 0 / stor3 + (stor3 * call.value / call.value)
              require 5 * 0 / stor3 + (stor3 * call.value / call.value) / 0 / stor3 + (stor3 * call.value / call.value) == 5
              require 5 * 0 / stor3 + (stor3 * call.value / call.value) / 100 <= 0 / stor3 + (stor3 * call.value / call.value)
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require call.value
                  require 5 * call.value / call.value == 5
                  call ceoAddress with:
                     value 5 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require claimedEggs[caller] + (0 / stor3 + (stor3 * call.value / call.value)) - (5 * 0 / stor3 + (stor3 * call.value / call.value) / 100) >= claimedEggs[caller]
              claimedEggs[caller] = claimedEggs[caller] + (0 / stor3 + (stor3 * call.value / call.value)) - (5 * 0 / stor3 + (stor3 * call.value / call.value) / 100)
  else:
      require stor2
      require stor2 * marketEggs / stor2 == marketEggs
      if not stor2:
          if not stor3:
              require call.value
              require stor3 + (0 / call.value) >= stor3
              require stor3 + (0 / call.value)
              if not stor2 * marketEggs / stor3 + (0 / call.value):
                  require 0 <= stor2 * marketEggs / stor3 + (0 / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + (0 / call.value)) >= claimedEggs[caller]
                  claimedEggs[caller] += stor2 * marketEggs / stor3 + (0 / call.value)
              else:
                  require stor2 * marketEggs / stor3 + (0 / call.value)
                  require 5 * stor2 * marketEggs / stor3 + (0 / call.value) / stor2 * marketEggs / stor3 + (0 / call.value) == 5
                  require 5 * stor2 * marketEggs / stor3 + (0 / call.value) / 100 <= stor2 * marketEggs / stor3 + (0 / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + (0 / call.value)) - (5 * stor2 * marketEggs / stor3 + (0 / call.value) / 100) >= claimedEggs[caller]
                  claimedEggs[caller] = claimedEggs[caller] + (stor2 * marketEggs / stor3 + (0 / call.value)) - (5 * stor2 * marketEggs / stor3 + (0 / call.value) / 100)
          else:
              require stor3
              require stor3 * call.value / stor3 == call.value
              require stor3 * call.value >= 0
              require call.value
              require stor3 + (stor3 * call.value / call.value) >= stor3
              require stor3 + (stor3 * call.value / call.value)
              if not stor2 * marketEggs / stor3 + (stor3 * call.value / call.value):
                  require 0 <= stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)) >= claimedEggs[caller]
                  claimedEggs[caller] += stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)
              else:
                  require stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)
                  require 5 * stor2 * marketEggs / stor3 + (stor3 * call.value / call.value) / stor2 * marketEggs / stor3 + (stor3 * call.value / call.value) == 5
                  require 5 * stor2 * marketEggs / stor3 + (stor3 * call.value / call.value) / 100 <= stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)) - (5 * stor2 * marketEggs / stor3 + (stor3 * call.value / call.value) / 100) >= claimedEggs[caller]
                  claimedEggs[caller] = claimedEggs[caller] + (stor2 * marketEggs / stor3 + (stor3 * call.value / call.value)) - (5 * stor2 * marketEggs / stor3 + (stor3 * call.value / call.value) / 100)
      else:
          require stor2
          require (eth.balance(this.address) * stor2) - (call.value * stor2) / stor2 == eth.balance(this.address) - call.value
          if not stor3:
              require call.value
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) >= stor3
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
              if not stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value):
                  require 0 <= stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) >= claimedEggs[caller]
                  claimedEggs[caller] += stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
              else:
                  require stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  require 5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) == 5
                  require 5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100 <= stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) - (5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100) >= claimedEggs[caller]
                  claimedEggs[caller] = claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) - (5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100)
          else:
              require stor3
              require stor3 * call.value / stor3 == call.value
              require stor3 * call.value >= 0
              require call.value
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) >= stor3
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
              if not stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value):
                  require 0 <= stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) >= claimedEggs[caller]
                  claimedEggs[caller] += stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
              else:
                  require stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  require 5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) == 5
                  require 5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100 <= stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require call.value
                      require 5 * call.value / call.value == 5
                      call ceoAddress with:
                         value 5 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) - (5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100) >= claimedEggs[caller]
                  claimedEggs[caller] = claimedEggs[caller] + (stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) - (5 * stor2 * marketEggs / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100)

def sellEggs(): # not payable
  require initialized
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require stor3 + (0 / claimedEggs[caller]) >= stor3
                  require stor3 + (0 / claimedEggs[caller])
                  if not 0 / stor3 + (0 / claimedEggs[caller]):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedEggs[caller])
                      call caller with:
                         value 0 / stor3 + (0 / claimedEggs[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedEggs[caller])
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 0 / stor3 + (0 / claimedEggs[caller]) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100 <= 0 / stor3 + (0 / claimedEggs[caller])
                      call caller with:
                         value (0 / stor3 + (0 / claimedEggs[caller])) - (5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                  require stor3 * claimedEggs[caller] >= 0
                  require claimedEggs[caller]
                  require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) >= stor3
                  require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                  if not 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      call caller with:
                         value 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      require 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 <= 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      call caller with:
                         value (0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])) - (5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require stor3 + (0 / claimedEggs[caller]) >= stor3
                      require stor3 + (0 / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                      require stor3 * claimedEggs[caller] >= 0
                      require claimedEggs[caller]
                      require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) >= stor3
                      require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketEggs / stor2 == marketEggs
                  if not stor3:
                      require stor2 * marketEggs >= stor2 * marketEggs
                      require claimedEggs[caller]
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller]) >= stor3
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                      require (stor2 * marketEggs) + (stor3 * claimedEggs[caller]) >= stor2 * marketEggs
                      require claimedEggs[caller]
                      require stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) >= stor3
                      require stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require EGGS_TO_HATCH_1SHRIMP
          require EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller].field_0
          require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                  require stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                  require stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                  if not 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value (0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * 0 / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                  require (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) >= 0
                  require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                  require stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                  require stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                  if not 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      require 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                         value 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value (0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) >= 0
                      require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketEggs / stor2 == marketEggs
                  if not stor3:
                      require stor2 * marketEggs >= stor2 * marketEggs
                      require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require (stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) >= stor2 * marketEggs
                      require claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                      require stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (EGGS_TO_HATCH_1SHRIMP * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require stor3 + (0 / claimedEggs[caller]) >= stor3
                  require stor3 + (0 / claimedEggs[caller])
                  if not 0 / stor3 + (0 / claimedEggs[caller]):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedEggs[caller])
                      call caller with:
                         value 0 / stor3 + (0 / claimedEggs[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedEggs[caller])
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 0 / stor3 + (0 / claimedEggs[caller]) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100 <= 0 / stor3 + (0 / claimedEggs[caller])
                      call caller with:
                         value (0 / stor3 + (0 / claimedEggs[caller])) - (5 * 0 / stor3 + (0 / claimedEggs[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                  require stor3 * claimedEggs[caller] >= 0
                  require claimedEggs[caller]
                  require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) >= stor3
                  require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                  if not 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      call caller with:
                         value 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      require 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 <= 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      call caller with:
                         value (0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])) - (5 * 0 / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require stor3 + (0 / claimedEggs[caller]) >= stor3
                      require stor3 + (0 / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                      require stor3 * claimedEggs[caller] >= 0
                      require claimedEggs[caller]
                      require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) >= stor3
                      require stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedEggs[caller] / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketEggs / stor2 == marketEggs
                  if not stor3:
                      require stor2 * marketEggs >= stor2 * marketEggs
                      require claimedEggs[caller]
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller]) >= stor3
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedEggs[caller] / stor3 == claimedEggs[caller]
                      require (stor2 * marketEggs) + (stor3 * claimedEggs[caller]) >= stor2 * marketEggs
                      require claimedEggs[caller]
                      require stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) >= stor3
                      require stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller])) - (5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (stor3 * claimedEggs[caller]) / claimedEggs[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require block.timestamp - lastHatch[caller]
          require (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller].field_0
          require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                  require stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                  require stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                  if not 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                         value 5 * 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value (0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * 0 / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                  require (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) >= 0
                  require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                  require stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                  require stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                  if not 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      require 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                      if not hatcheryShrimp[caller].field_2:
                          hatcheryShrimp[caller].field_0 = 0
                      else:
                          require hatcheryShrimp[caller].field_2
                          require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                          hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                      marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      call ceoAddress with:
                         value 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      call caller with:
                         value (0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * 0 / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) >= 0
                      require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + ((claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketEggs / stor2 == marketEggs
                  if not stor3:
                      require stor2 * marketEggs >= stor2 * marketEggs
                      require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketEggs / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / stor3 == claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require (stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) >= stor2 * marketEggs
                      require claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                      require stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) >= stor3
                      require stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)):
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) == 5
                          if not hatcheryShrimp[caller].field_2:
                              hatcheryShrimp[caller].field_0 = 0
                          else:
                              require hatcheryShrimp[caller].field_2
                              require 3 * hatcheryShrimp[caller].field_2 / hatcheryShrimp[caller].field_2 == 3
                              hatcheryShrimp[caller].field_0 = 3 * hatcheryShrimp[caller].field_2
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0) >= marketEggs
                          marketEggs = marketEggs + claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)
                          call ceoAddress with:
                             value 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0))) - (5 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketEggs) + (claimedEggs[caller] * stor3) + (block.timestamp * hatcheryShrimp[caller].field_0 * stor3) - (lastHatch[caller] * hatcheryShrimp[caller].field_0 * stor3) / claimedEggs[caller] + (block.timestamp * hatcheryShrimp[caller].field_0) - (lastHatch[caller] * hatcheryShrimp[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


