# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  EGGS_TO_HATCH_1ALIEN is uint256 at storage 0
  stor1 is uint16 at storage 1
  stor1 is uint256 at storage 1 offset 16
  STARTING_ALIEN is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  initialized is uint8 at storage 4
  ceoAddress is address at storage 4 offset 8
  hatcheryAlien is mapping of uint256 at storage 5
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

def hatcheryAlien(address _param1): # not payable
  return hatcheryAlien[_param1]

def EGGS_TO_HATCH_1ALIEN(): # not payable
  return EGGS_TO_HATCH_1ALIEN

def referrals(address _param1): # not payable
  return referrals[_param1]

def getMyAlien(): # not payable
  return hatcheryAlien[caller]

def STARTING_ALIEN(): # not payable
  return STARTING_ALIEN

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

def getFreeAlien(): # not payable
  require initialized
  require not hatcheryAlien[caller]
  lastHatch[caller] = block.timestamp
  hatcheryAlien[caller] = STARTING_ALIEN

def setFreeAlien(uint16 _newFreeAlien): # not payable
  require ceoAddress == caller
  require _newFreeAlien >= 10
  uint16(stor1.field_0) = _newFreeAlien
  Mask(240, 0, stor1.field_16) = 0

def getEggsSinceLastHatch(address adr): # not payable
  require lastHatch[address(adr)] <= block.timestamp
  if EGGS_TO_HATCH_1ALIEN < block.timestamp - lastHatch[address(adr)]:
      if not EGGS_TO_HATCH_1ALIEN:
          return 0
      if hatcheryAlien[address(adr)] * EGGS_TO_HATCH_1ALIEN / EGGS_TO_HATCH_1ALIEN == hatcheryAlien[address(adr)]:
          return (hatcheryAlien[address(adr)] * EGGS_TO_HATCH_1ALIEN)
  else:
      if not block.timestamp - lastHatch[address(adr)]:
          return 0
      if (block.timestamp * hatcheryAlien[address(adr)]) - (lastHatch[address(adr)] * hatcheryAlien[address(adr)]) / block.timestamp - lastHatch[address(adr)] == hatcheryAlien[address(adr)]:
          return ((block.timestamp * hatcheryAlien[address(adr)]) - (lastHatch[address(adr)] * hatcheryAlien[address(adr)]))
  revert

def getMyEggs(): # not payable
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1ALIEN < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1ALIEN:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN / EGGS_TO_HATCH_1ALIEN == hatcheryAlien[caller]:
              if (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller])
  else:
      if not block.timestamp - lastHatch[caller]:
          if claimedEggs[caller] >= claimedEggs[caller]:
              return claimedEggs[caller]
      else:
          if (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) / block.timestamp - lastHatch[caller] == hatcheryAlien[caller]:
              if (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] >= claimedEggs[caller]:
                  return ((block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller])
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
  if EGGS_TO_HATCH_1ALIEN < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1ALIEN:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1ALIEN
          require (claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN) + hatcheryAlien[caller] >= hatcheryAlien[caller]
          hatcheryAlien[caller] += claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
          log onHatchEggs(
                address customerAddress=(claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN),
                uint256 Aliens=caller,
                address referredBy=ref)
      else:
          require hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN / EGGS_TO_HATCH_1ALIEN == hatcheryAlien[caller]
          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1ALIEN
          require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN) + hatcheryAlien[caller] >= hatcheryAlien[caller]
          hatcheryAlien[caller] += (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / 5
          require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / 10
          log onHatchEggs(
                address customerAddress=((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN),
                uint256 Aliens=caller,
                address referredBy=ref)
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1ALIEN
          require (claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN) + hatcheryAlien[caller] >= hatcheryAlien[caller]
          hatcheryAlien[caller] += claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require (claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += claimedEggs[caller] / 5
          require (claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += claimedEggs[caller] / 10
          log onHatchEggs(
                address customerAddress=(claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN),
                uint256 Aliens=caller,
                address referredBy=ref)
      else:
          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) / block.timestamp - lastHatch[caller] == hatcheryAlien[caller]
          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] >= claimedEggs[caller]
          require EGGS_TO_HATCH_1ALIEN
          require ((block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN) + hatcheryAlien[caller] >= hatcheryAlien[caller]
          hatcheryAlien[caller] += (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN
          claimedEggs[caller] = 0
          lastHatch[caller] = block.timestamp
          require ((block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / 5) + claimedEggs[stor8[caller]] >= claimedEggs[stor8[caller]]
          claimedEggs[stor8[caller]] += (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / 5
          require ((block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / 10) + marketEggs >= marketEggs
          marketEggs += (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / 10
          log onHatchEggs(
                address customerAddress=((block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] / EGGS_TO_HATCH_1ALIEN),
                uint256 Aliens=caller,
                address referredBy=ref)

def buyEggs() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  if not stor2:
      if not stor3:
          require call.value
          require (0 / call.value) + stor3 >= stor3
          require (0 / call.value) + stor3
          if not call.value:
              if not 0 / (0 / call.value) + stor3:
                  require 0 <= 0 / (0 / call.value) + stor3
                  call ceoAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require (0 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += 0 / (0 / call.value) + stor3
                  log onBuyEggs(
                        address customerAddress=0 / (0 / call.value) + stor3,
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
              else:
                  require 4 * 0 / (0 / call.value) + stor3 / 0 / (0 / call.value) + stor3 == 4
                  require 4 * 0 / (0 / call.value) + stor3 / 100 <= 0 / (0 / call.value) + stor3
                  call ceoAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require (0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
                  log onBuyEggs(
                        address customerAddress=(0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100),
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
          else:
              require 4 * call.value / call.value == 4
              if not 0 / (0 / call.value) + stor3:
                  require 0 <= 0 / (0 / call.value) + stor3
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += 0 / (0 / call.value) + stor3
                  log onBuyEggs(
                        address customerAddress=0 / (0 / call.value) + stor3,
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
              else:
                  require 4 * 0 / (0 / call.value) + stor3 / 0 / (0 / call.value) + stor3 == 4
                  require 4 * 0 / (0 / call.value) + stor3 / 100 <= 0 / (0 / call.value) + stor3
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
                  log onBuyEggs(
                        address customerAddress=(0 / (0 / call.value) + stor3) - (4 * 0 / (0 / call.value) + stor3 / 100),
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
      else:
          require call.value * stor3 / stor3 == call.value
          require call.value * stor3 >= 0
          require call.value
          require (call.value * stor3 / call.value) + stor3 >= stor3
          require (call.value * stor3 / call.value) + stor3
          if not call.value:
              if not 0 / (call.value * stor3 / call.value) + stor3:
                  require 0 <= 0 / (call.value * stor3 / call.value) + stor3
                  call ceoAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require (0 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += 0 / (call.value * stor3 / call.value) + stor3
                  log onBuyEggs(
                        address customerAddress=0 / (call.value * stor3 / call.value) + stor3,
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
              else:
                  require 4 * 0 / (call.value * stor3 / call.value) + stor3 / 0 / (call.value * stor3 / call.value) + stor3 == 4
                  require 4 * 0 / (call.value * stor3 / call.value) + stor3 / 100 <= 0 / (call.value * stor3 / call.value) + stor3
                  call ceoAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require (0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
                  log onBuyEggs(
                        address customerAddress=(0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100),
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
          else:
              require 4 * call.value / call.value == 4
              if not 0 / (call.value * stor3 / call.value) + stor3:
                  require 0 <= 0 / (call.value * stor3 / call.value) + stor3
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] += 0 / (call.value * stor3 / call.value) + stor3
                  log onBuyEggs(
                        address customerAddress=0 / (call.value * stor3 / call.value) + stor3,
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
              else:
                  require 4 * 0 / (call.value * stor3 / call.value) + stor3 / 0 / (call.value * stor3 / call.value) + stor3 == 4
                  require 4 * 0 / (call.value * stor3 / call.value) + stor3 / 100 <= 0 / (call.value * stor3 / call.value) + stor3
                  call ceoAddress with:
                     value 4 * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                  claimedEggs[caller] = (0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
                  log onBuyEggs(
                        address customerAddress=(0 / (call.value * stor3 / call.value) + stor3) - (4 * 0 / (call.value * stor3 / call.value) + stor3 / 100),
                        uint256 eggs=call.value,
                        uint256 incomingEthereum=caller)
  else:
      require marketEggs * stor2 / stor2 == marketEggs
      if not stor2:
          if not stor3:
              require call.value
              require (0 / call.value) + stor3 >= stor3
              require (0 / call.value) + stor3
              if not call.value:
                  if not marketEggs * stor2 / (0 / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / (0 / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / (0 / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / (0 / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / (0 / call.value) + stor3 / marketEggs * stor2 / (0 / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100 <= marketEggs * stor2 / (0 / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
              else:
                  require 4 * call.value / call.value == 4
                  if not marketEggs * stor2 / (0 / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / (0 / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / (0 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / (0 / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / (0 / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / (0 / call.value) + stor3 / marketEggs * stor2 / (0 / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100 <= marketEggs * stor2 / (0 / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / (0 / call.value) + stor3) - (4 * marketEggs * stor2 / (0 / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
          else:
              require call.value * stor3 / stor3 == call.value
              require call.value * stor3 >= 0
              require call.value
              require (call.value * stor3 / call.value) + stor3 >= stor3
              require (call.value * stor3 / call.value) + stor3
              if not call.value:
                  if not marketEggs * stor2 / (call.value * stor3 / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / (call.value * stor3 / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
              else:
                  require 4 * call.value / call.value == 4
                  if not marketEggs * stor2 / (call.value * stor3 / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / (call.value * stor3 / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (4 * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
      else:
          require (eth.balance(this.address) * stor2) - (call.value * stor2) / stor2 == eth.balance(this.address) - call.value
          if not stor3:
              require call.value
              require ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 >= stor3
              require ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              if not call.value:
                  if not marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
              else:
                  require 4 * call.value / call.value == 4
                  if not marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
          else:
              require call.value * stor3 / stor3 == call.value
              require call.value * stor3 >= 0
              require call.value
              require ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 >= stor3
              require ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              if not call.value:
                  if not marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
              else:
                  require 4 * call.value / call.value == 4
                  if not marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3:
                      require 0 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] += marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      log onBuyEggs(
                            address customerAddress=marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3,
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)
                  else:
                      require 4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == 4
                      require 4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                      call ceoAddress with:
                         value 4 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller] >= claimedEggs[caller]
                      claimedEggs[caller] = (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller]
                      log onBuyEggs(
                            address customerAddress=(marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (4 * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100),
                            uint256 eggs=call.value,
                            uint256 incomingEthereum=caller)

def sellEggs(): # not payable
  require initialized
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1ALIEN < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1ALIEN:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor3 >= stor3
                  require (0 / claimedEggs[caller]) + stor3
                  if not 0 / (0 / claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=0 / (0 / claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 0 / (0 / claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor3) - (4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=(0 / (0 / claimedEggs[caller]) + stor3) - (4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
              else:
                  require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                  require claimedEggs[caller] * stor3 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                  if not 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=(0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor3 >= stor3
                      require (0 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require claimedEggs[caller] * stor3 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require claimedEggs[caller]
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 >= stor3
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
      else:
          require hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN / EGGS_TO_HATCH_1ALIEN == hatcheryAlien[caller]
          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                  require (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                  require (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                  if not 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                            uint256 eggs=0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                            uint256 eggs=(0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * 0 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
              else:
                  require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                  require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) >= 0
                  require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                  require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                  require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                  if not 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                      require 0 <= 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                            uint256 eggs=0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                            uint256 eggs=(0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * 0 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                      require (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) >= 0
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                      require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) / stor3 == (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]
                      require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 >= stor3
                      require ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (hatcheryAlien[caller] * EGGS_TO_HATCH_1ALIEN) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require claimedEggs[caller]
                  require (0 / claimedEggs[caller]) + stor3 >= stor3
                  require (0 / claimedEggs[caller]) + stor3
                  if not 0 / (0 / claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (0 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (0 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=0 / (0 / claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 0 / (0 / claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (0 / claimedEggs[caller]) + stor3) - (4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=(0 / (0 / claimedEggs[caller]) + stor3) - (4 * 0 / (0 / claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
              else:
                  require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                  require claimedEggs[caller] * stor3 >= 0
                  require claimedEggs[caller]
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                  require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                  if not 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs += claimedEggs[caller]
                      call ceoAddress with:
                         value 4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=claimedEggs[caller],
                            uint256 eggs=(0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * 0 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedEggs[caller]
                      require (0 / claimedEggs[caller]) + stor3 >= stor3
                      require (0 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require claimedEggs[caller] * stor3 >= 0
                      require claimedEggs[caller]
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 >= stor3
                      require (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (claimedEggs[caller] * stor3 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require claimedEggs[caller]
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require claimedEggs[caller] * stor3 / stor3 == claimedEggs[caller]
                      require (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require claimedEggs[caller]
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 >= stor3
                      require ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs += claimedEggs[caller]
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((claimedEggs[caller] * stor3) + (marketEggs * stor2) / claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
      else:
          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) / block.timestamp - lastHatch[caller] == hatcheryAlien[caller]
          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] >= claimedEggs[caller]
          if not stor2:
              if not stor3:
                  require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                  require (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                  require (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                  if not 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                      require 0 <= 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                            uint256 eggs=0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                            uint256 eggs=(0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * 0 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
              else:
                  require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                  require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) >= 0
                  require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                  require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                  require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                  if not 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                      require 0 <= 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                           gas 2300 wei
                      require ext_call.success
                      call caller with:
                         value 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                            uint256 eggs=0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                            uint256 ethereumEarned=caller)
                  else:
                      require 4 * 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                      require 4 * 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      claimedEggs[caller] = 0
                      lastHatch[caller] = block.timestamp
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                      marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                      call ceoAddress with:
                         value 4 * 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      call caller with:
                         value (0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      log onSellEggs(
                            address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                            uint256 eggs=(0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * 0 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                            uint256 ethereumEarned=caller)
          else:
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                      require (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) >= 0
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                      require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
              else:
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                      require (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / (marketEggs * stor2 / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)
                  else:
                      require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) / stor3 == (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require (block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                      require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]
                      require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 >= stor3
                      require ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                      if not eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3:
                          require 0 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                               gas 2300 wei
                          require ext_call.success
                          call caller with:
                             value eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3,
                                uint256 ethereumEarned=caller)
                      else:
                          require 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 == 4
                          require 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 <= eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3
                          claimedEggs[caller] = 0
                          lastHatch[caller] = block.timestamp
                          require (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs >= marketEggs
                          marketEggs = (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller] + marketEggs
                          call ceoAddress with:
                             value 4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          call caller with:
                             value (eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          log onSellEggs(
                                address customerAddress=(block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller],
                                uint256 eggs=(eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3) - (4 * eth.balance(this.address) * stor2 / ((block.timestamp * hatcheryAlien[caller] * stor3) - (lastHatch[caller] * hatcheryAlien[caller] * stor3) + (claimedEggs[caller] * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryAlien[caller]) - (lastHatch[caller] * hatcheryAlien[caller]) + claimedEggs[caller]) + stor3 / 100),
                                uint256 ethereumEarned=caller)


