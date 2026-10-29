# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  EGGS_TO_HATCH_1SHRIMP is uint256 at storage 0
  STARTING_SHRIMP is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  initialized is uint8 at storage 4
  ceoAddress is address at storage 4 offset 8
  hatcheryShrimp is mapping of uint256 at storage 5
  claimedEggs is mapping of struct at storage 6
  lastHatch is mapping of uint256 at storage 7
  referrals is mapping of address at storage 8
  marketEggs is uint256 at storage 9
  stor10 is mapping of uint8 at storage 10
  currentIcePrice is uint256 at storage 11
  currentIceDelta is uint256 at storage 12
  currentGoldPrice is uint256 at storage 13
  currentGoldPercentIncrease is uint256 at storage 14
  currentDevFee is uint256 at storage 15
  goldOwner is address at storage 16

def hasDoubler(address _param1): # not payable
  return bool(stor10[_param1])

def ceoAddress(): # not payable
  return ceoAddress

def initialized(): # not payable
  return bool(initialized)

def CurrentDevFee(): # not payable
  return currentDevFee

def marketEggs(): # not payable
  return marketEggs

def lastHatch(address _param1): # not payable
  return lastHatch[_param1]

def CurrentIceDelta(): # not payable
  return currentIceDelta

def CurrentGoldPrice(): # not payable
  return currentGoldPrice

def claimedEggs(address _param1): # not payable
  return claimedEggs[_param1].field_0

def EGGS_TO_HATCH_1SHRIMP(): # not payable
  return EGGS_TO_HATCH_1SHRIMP

def hatcheryShrimp(address _param1): # not payable
  return hatcheryShrimp[_param1]

def referrals(address _param1): # not payable
  return referrals[_param1]

def getMyShrimp(): # not payable
  return hatcheryShrimp[caller]

def CurrentIcePrice(): # not payable
  return currentIcePrice

def GoldOwner(): # not payable
  return goldOwner

def CurrentGoldPercentIncrease(): # not payable
  return currentGoldPercentIncrease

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

def getFreeShrimp(): # not payable
  require initialized
  require not hatcheryShrimp[caller]
  lastHatch[caller] = block.timestamp
  hatcheryShrimp[caller] = STARTING_SHRIMP

def devFee(uint256 amount): # not payable
  if not amount:
      return 0
  require currentDevFee * amount / amount == currentDevFee
  return (currentDevFee * amount / 100)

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

def getMyEggs(): # not payable
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          if claimedEggs[caller].field_0 >= claimedEggs[caller].field_0:
              if not stor10[caller]:
                  if goldOwner != caller:
                      return claimedEggs[caller].field_0
                  if not claimedEggs[caller].field_0:
                      return 0
                  if 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4:
                      return (4 * claimedEggs[caller].field_0)
              else:
                  if not claimedEggs[caller].field_0:
                      return 0
                  if 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2:
                      if goldOwner != caller:
                          return (2 * claimedEggs[caller].field_0)
                      if not 2 * claimedEggs[caller].field_0:
                          return 0
                      if 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4:
                          return (8 * claimedEggs[caller].field_0)
      else:
          if hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]:
              if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0:
                  if not stor10[caller]:
                      if goldOwner != caller:
                          return ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0)
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          return 0
                      if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4:
                          return (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0)
                  else:
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          return 0
                      if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2:
                          if goldOwner != caller:
                              return (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0)
                          if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              return 0
                          if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4:
                              return (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0)
  else:
      if not block.timestamp - lastHatch[caller]:
          if claimedEggs[caller].field_0 >= claimedEggs[caller].field_0:
              if not stor10[caller]:
                  if goldOwner != caller:
                      return claimedEggs[caller].field_0
                  if not claimedEggs[caller].field_0:
                      return 0
                  if 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4:
                      return (4 * claimedEggs[caller].field_0)
              else:
                  if not claimedEggs[caller].field_0:
                      return 0
                  if 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2:
                      if goldOwner != caller:
                          return (2 * claimedEggs[caller].field_0)
                      if not 2 * claimedEggs[caller].field_0:
                          return 0
                      if 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4:
                          return (8 * claimedEggs[caller].field_0)
      else:
          if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]:
              if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0:
                  if not stor10[caller]:
                      if goldOwner != caller:
                          return ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0)
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          return 0
                      if 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4:
                          return (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0)
                  else:
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          return 0
                      if 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2:
                          if goldOwner != caller:
                              return (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0)
                          if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              return 0
                          if 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4:
                              return (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0)
  revert

def getEggsOff(address adr): # not payable
  require lastHatch[address(adr)] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[address(adr)]:
      if not EGGS_TO_HATCH_1SHRIMP:
          if claimedEggs[address(adr)].field_0 >= claimedEggs[address(adr)].field_0:
              if not stor10[address(adr)]:
                  if goldOwner != adr:
                      return claimedEggs[address(adr)].field_0
                  if not claimedEggs[address(adr)].field_0:
                      return 0
                  if 4 * claimedEggs[address(adr)].field_0 / claimedEggs[address(adr)].field_0 == 4:
                      return (4 * claimedEggs[address(adr)].field_0)
              else:
                  if not claimedEggs[address(adr)].field_0:
                      return 0
                  if 2 * claimedEggs[address(adr)].field_0 / claimedEggs[address(adr)].field_0 == 2:
                      if goldOwner != adr:
                          return (2 * claimedEggs[address(adr)].field_0)
                      if not 2 * claimedEggs[address(adr)].field_0:
                          return 0
                      if 8 * claimedEggs[address(adr)].field_0 / 2 * claimedEggs[address(adr)].field_0 == 4:
                          return (8 * claimedEggs[address(adr)].field_0)
      else:
          if hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[address(adr)]:
              if (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 >= claimedEggs[address(adr)].field_0:
                  if not stor10[address(adr)]:
                      if goldOwner != adr:
                          return ((hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0)
                      if not (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0:
                          return 0
                      if 4 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 / (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 == 4:
                          return (4 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0)
                  else:
                      if not (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0:
                          return 0
                      if 2 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 / (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 == 2:
                          if goldOwner != adr:
                              return (2 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0)
                          if not 2 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0:
                              return 0
                          if 8 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 / 2 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0 == 4:
                              return (8 * (hatcheryShrimp[address(adr)] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[address(adr)].field_0)
  else:
      if not block.timestamp - lastHatch[address(adr)]:
          if claimedEggs[address(adr)].field_0 >= claimedEggs[address(adr)].field_0:
              if not stor10[address(adr)]:
                  if goldOwner != adr:
                      return claimedEggs[address(adr)].field_0
                  if not claimedEggs[address(adr)].field_0:
                      return 0
                  if 4 * claimedEggs[address(adr)].field_0 / claimedEggs[address(adr)].field_0 == 4:
                      return (4 * claimedEggs[address(adr)].field_0)
              else:
                  if not claimedEggs[address(adr)].field_0:
                      return 0
                  if 2 * claimedEggs[address(adr)].field_0 / claimedEggs[address(adr)].field_0 == 2:
                      if goldOwner != adr:
                          return (2 * claimedEggs[address(adr)].field_0)
                      if not 2 * claimedEggs[address(adr)].field_0:
                          return 0
                      if 8 * claimedEggs[address(adr)].field_0 / 2 * claimedEggs[address(adr)].field_0 == 4:
                          return (8 * claimedEggs[address(adr)].field_0)
      else:
          if (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) / block.timestamp - lastHatch[address(adr)] == hatcheryShrimp[address(adr)]:
              if (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 >= claimedEggs[address(adr)].field_0:
                  if not stor10[address(adr)]:
                      if goldOwner != adr:
                          return ((block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0)
                      if not (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0:
                          return 0
                      if 4 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 / (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 == 4:
                          return (4 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0)
                  else:
                      if not (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0:
                          return 0
                      if 2 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 / (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 == 2:
                          if goldOwner != adr:
                              return (2 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0)
                          if not 2 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0:
                              return 0
                          if 8 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 / 2 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0 == 4:
                              return (8 * (block.timestamp * hatcheryShrimp[address(adr)]) - (lastHatch[address(adr)] * hatcheryShrimp[address(adr)]) + claimedEggs[address(adr)].field_0)
  revert

def BuyDoubler() payable: 
  require initialized
  require call.value >= currentIcePrice
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = 0
                  claimedEggs[caller].field_1 = claimedEggs[caller].field_0
              else:
                  if not claimedEggs[caller].field_0:
                      require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  else:
                      require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                      require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
          else:
              if not claimedEggs[caller].field_0:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              else:
                  require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                  if goldOwner != caller:
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                  else:
                      if not 2 * claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      else:
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
      else:
          require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0)
              else:
                  if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                      require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  else:
                      require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                      require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
          else:
              if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              else:
                  require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
                  if goldOwner != caller:
                      require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                  else:
                      if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      else:
                          require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                          require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = 0
                  claimedEggs[caller].field_1 = claimedEggs[caller].field_0
              else:
                  if not claimedEggs[caller].field_0:
                      require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  else:
                      require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                      require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
          else:
              if not claimedEggs[caller].field_0:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              else:
                  require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                  if goldOwner != caller:
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                  else:
                      if not 2 * claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      else:
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
      else:
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0)
              else:
                  if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                      require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  else:
                      require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                      require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
          else:
              if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              else:
                  require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
                  if goldOwner != caller:
                      require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                  else:
                      if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      else:
                          require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                          require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
  lastHatch[caller] = block.timestamp
  stor10[caller] = 1
  currentIcePrice += currentIceDelta
  if call.value <= currentIcePrice:
      if not call.value:
          call ceoAddress with:
               gas 2300 wei
      else:
          require currentDevFee * call.value / call.value == currentDevFee
          call ceoAddress with:
             value currentDevFee * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      if not currentIcePrice:
          call ceoAddress with:
               gas 2300 wei
      else:
          require currentDevFee * currentIcePrice / currentIcePrice == currentDevFee
          call ceoAddress with:
             value currentDevFee * currentIcePrice / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if call.value - currentIcePrice > 0:
          call caller with:
             value call.value - currentIcePrice wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]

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
                  require currentDevFee * call.value / call.value == currentDevFee
                  call ceoAddress with:
                     value currentDevFee * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (0 / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              claimedEggs[caller].field_0 += 0 / (0 / call.value) + stor3
          else:
              require currentDevFee * 0 / (0 / call.value) + stor3 / 0 / (0 / call.value) + stor3 == currentDevFee
              require currentDevFee * 0 / (0 / call.value) + stor3 / 100 <= 0 / (0 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require currentDevFee * call.value / call.value == currentDevFee
                  call ceoAddress with:
                     value currentDevFee * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (0 / call.value) + stor3) - (currentDevFee * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              claimedEggs[caller].field_0 = (0 / (0 / call.value) + stor3) - (currentDevFee * 0 / (0 / call.value) + stor3 / 100) + claimedEggs[caller].field_0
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
                  require currentDevFee * call.value / call.value == currentDevFee
                  call ceoAddress with:
                     value currentDevFee * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              claimedEggs[caller].field_0 += 0 / (call.value * stor3 / call.value) + stor3
          else:
              require currentDevFee * 0 / (call.value * stor3 / call.value) + stor3 / 0 / (call.value * stor3 / call.value) + stor3 == currentDevFee
              require currentDevFee * 0 / (call.value * stor3 / call.value) + stor3 / 100 <= 0 / (call.value * stor3 / call.value) + stor3
              if not call.value:
                  call ceoAddress with:
                       gas 2300 wei
              else:
                  require currentDevFee * call.value / call.value == currentDevFee
                  call ceoAddress with:
                     value currentDevFee * call.value / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require (0 / (call.value * stor3 / call.value) + stor3) - (currentDevFee * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
              claimedEggs[caller].field_0 = (0 / (call.value * stor3 / call.value) + stor3) - (currentDevFee * 0 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller].field_0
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
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (0 / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 += marketEggs * stor2 / (0 / call.value) + stor3
              else:
                  require currentDevFee * marketEggs * stor2 / (0 / call.value) + stor3 / marketEggs * stor2 / (0 / call.value) + stor3 == currentDevFee
                  require currentDevFee * marketEggs * stor2 / (0 / call.value) + stor3 / 100 <= marketEggs * stor2 / (0 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (0 / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (marketEggs * stor2 / (0 / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / (0 / call.value) + stor3 / 100) + claimedEggs[caller].field_0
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
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 += marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
              else:
                  require currentDevFee * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 == currentDevFee
                  require currentDevFee * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100 <= marketEggs * stor2 / (call.value * stor3 / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (marketEggs * stor2 / (call.value * stor3 / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / (call.value * stor3 / call.value) + stor3 / 100) + claimedEggs[caller].field_0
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
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 += marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              else:
                  require currentDevFee * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == currentDevFee
                  require currentDevFee * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller].field_0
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
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 += marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
              else:
                  require currentDevFee * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 == currentDevFee
                  require currentDevFee * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100 <= marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3
                  if not call.value:
                      call ceoAddress with:
                           gas 2300 wei
                  else:
                      require currentDevFee * call.value / call.value == currentDevFee
                      call ceoAddress with:
                         value currentDevFee * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = (marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3) - (currentDevFee * marketEggs * stor2 / ((call.value * stor3) + (eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) + stor3 / 100) + claimedEggs[caller].field_0

def hatchEggs(address ref): # not payable
  require initialized
  if not referrals[caller]:
      if referrals[caller] != caller:
          referrals[caller] = ref
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if not EGGS_TO_HATCH_1SHRIMP:
          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += claimedEggs[caller].field_0 / 5
                  require (claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += claimedEggs[caller].field_0 / 10
              else:
                  if not claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (4 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 4 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (4 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 4 * claimedEggs[caller].field_0 / 5
                  require (4 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 4 * claimedEggs[caller].field_0 / 10
          else:
              if not claimedEggs[caller].field_0:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  require marketEggs >= marketEggs
                  stop
              require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (2 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 2 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (2 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 2 * claimedEggs[caller].field_0 / 5
                  require (2 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 2 * claimedEggs[caller].field_0 / 10
              else:
                  if not 2 * claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (8 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 8 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (8 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 8 * claimedEggs[caller].field_0 / 5
                  require (8 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 8 * claimedEggs[caller].field_0 / 10
      else:
          require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5
                  require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10
              else:
                  if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5
                  require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10
          else:
              if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  require marketEggs >= marketEggs
                  stop
              require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5
                  require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10
              else:
                  if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 5
                  require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 10
  else:
      if not block.timestamp - lastHatch[caller]:
          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += claimedEggs[caller].field_0 / 5
                  require (claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += claimedEggs[caller].field_0 / 10
              else:
                  if not claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (4 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 4 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (4 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 4 * claimedEggs[caller].field_0 / 5
                  require (4 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 4 * claimedEggs[caller].field_0 / 10
          else:
              if not claimedEggs[caller].field_0:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  require marketEggs >= marketEggs
                  stop
              require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (2 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 2 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (2 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 2 * claimedEggs[caller].field_0 / 5
                  require (2 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 2 * claimedEggs[caller].field_0 / 10
              else:
                  if not 2 * claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (8 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 8 * claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (8 * claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 8 * claimedEggs[caller].field_0 / 5
                  require (8 * claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 8 * claimedEggs[caller].field_0 / 10
      else:
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5
                  require ((block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10
              else:
                  if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5
                  require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10
          else:
              if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  require marketEggs >= marketEggs
                  stop
              require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  require EGGS_TO_HATCH_1SHRIMP
                  require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5
                  require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10
              else:
                  if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                      require EGGS_TO_HATCH_1SHRIMP
                      require (0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                      hatcheryShrimp[caller] += 0 / EGGS_TO_HATCH_1SHRIMP
                      claimedEggs[caller].field_0 = 0
                      lastHatch[caller] = block.timestamp
                      require claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                      require marketEggs >= marketEggs
                      stop
                  require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                  require EGGS_TO_HATCH_1SHRIMP
                  require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP) + hatcheryShrimp[caller] >= hatcheryShrimp[caller]
                  hatcheryShrimp[caller] += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / EGGS_TO_HATCH_1SHRIMP
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
                  require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5) + claimedEggs[stor8[caller]].field_0 >= claimedEggs[stor8[caller]].field_0
                  claimedEggs[stor8[caller]].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 5
                  require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10) + marketEggs >= marketEggs
                  marketEggs += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 10

def sellEggs(): # not payable
  require initialized
  require lastHatch[caller] <= block.timestamp
  if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[caller]:
      if EGGS_TO_HATCH_1SHRIMP:
          require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  if not stor2:
                      if not stor3:
                          if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              if (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                      if not 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if currentDevFee * 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 / 0 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) >= 0:
                                  if (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                      if ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                              if not 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if currentDevFee * 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 / 0 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if stor2:
                      require marketEggs * stor2 / stor2 == marketEggs
                      if stor3:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3
                      else:
                          require marketEggs * stor2 >= marketEggs * stor2
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          require (marketEggs * stor2 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require (marketEggs * stor2 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3
                          if eth.balance(this.address) * stor2 / (marketEggs * stor2 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                  else:
                      if not stor3:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3
                          if not eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require currentDevFee * eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 == currentDevFee
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) >= 0
                      require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3
                      require ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3
                      if eth.balance(this.address) * stor2 / ((hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP * stor3) + (claimedEggs[caller].field_0 * stor3) / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                  if not stor2:
                      if stor3:
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if stor3:
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      if not 0 / stor3:
              else:
                  if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4:
                      if not stor2:
                          if not stor3:
                              if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                  if (0 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                      if (0 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                  if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0:
                                      if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                          if (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                              if (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                              if stor2:
                                  if marketEggs * stor2 / stor2 == marketEggs:
                                      if stor3:
                                          if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                              if (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                                                  if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                      if ((4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if marketEggs * stor2 >= marketEggs * stor2:
                                              if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                  if (marketEggs * stor2 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                      if (marketEggs * stor2 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not stor3:
                                      if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                          if (0 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                              if (0 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                          if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0:
                                              if 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                  if (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                      if (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          else:
              if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                  if not stor2:
                      if stor3:
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if stor3:
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      if not 0 / stor3:
              else:
                  if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2:
                      if goldOwner != caller:
                          if not stor2:
                              if not stor3:
                                  if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                      if (0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                      if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0:
                                          if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                              if (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                  if (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                                  if stor2:
                                      if marketEggs * stor2 / stor2 == marketEggs:
                                          if stor3:
                                              if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                  if (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                                                      if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                          if ((2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if marketEggs * stor2 >= marketEggs * stor2:
                                                  if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                      if (marketEggs * stor2 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                          if (marketEggs * stor2 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not stor3:
                                          if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                              if (0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                  if (0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                              if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0:
                                                  if 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                      if (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                                          if (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              if not stor2:
                                  if stor3:
                              else:
                                  if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                                      if not stor2:
                                          if stor3:
                                      else:
                                          if marketEggs * stor2 / stor2 == marketEggs:
                                              if stor3:
                                                  if not 0 / stor3:
                          else:
                              if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4:
                                  if not stor2:
                                      if not stor3:
                                          require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                                          require (0 / 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + stor3 >= stor3
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                                      require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0
                                      require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                                      if stor2:
                                          if marketEggs * stor2 / stor2 == marketEggs:
                                              if stor3:
                                                  if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                      if (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if marketEggs * stor2 >= marketEggs * stor2:
                                                      if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not stor3:
                                              require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                              if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 * stor3 >= 0:
                                                  if 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          revert
      require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
      if not stor10[caller]:
          if goldOwner != caller:
              if not stor2:
                  if stor3:
                      require claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0
                      require claimedEggs[caller].field_0 * stor3 >= 0
                      require claimedEggs[caller].field_0
                      require (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 >= stor3
                      require (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3
                      if not 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require currentDevFee * 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 / 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 == currentDevFee
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require claimedEggs[caller].field_0
                  require (0 / claimedEggs[caller].field_0) + stor3 >= stor3
                  require (0 / claimedEggs[caller].field_0) + stor3
                  if 0 / (0 / claimedEggs[caller].field_0) + stor3:
                      require currentDevFee * 0 / (0 / claimedEggs[caller].field_0) + stor3 / 0 / (0 / claimedEggs[caller].field_0) + stor3 == currentDevFee
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  claimedEggs[caller].field_0 = 0
                  lastHatch[caller] = block.timestamp
              else:
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if not stor2:
                      if not stor3:
                          if claimedEggs[caller].field_0:
                              if (0 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / claimedEggs[caller].field_0) + stor3:
                                      if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if currentDevFee * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0:
                              if claimedEggs[caller].field_0 * stor3 >= 0:
                                  if claimedEggs[caller].field_0:
                                      if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                              if not eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if currentDevFee * eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require claimedEggs[caller].field_0
                      require (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 >= stor3
                      require (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3
                      if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require currentDevFee * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 == currentDevFee
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0
                  require (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                  require claimedEggs[caller].field_0
                  require ((claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / claimedEggs[caller].field_0) + stor3 >= stor3
                  require ((claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / claimedEggs[caller].field_0) + stor3
                  if eth.balance(this.address) * stor2 / ((claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / claimedEggs[caller].field_0) + stor3:
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not claimedEggs[caller].field_0:
              if not stor2:
                  if stor3:
              else:
                  if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                      if not stor2:
                          if stor3:
                      else:
                          if marketEggs * stor2 / stor2 == marketEggs:
                              if stor3:
                                  if not 0 / stor3:
          else:
              if 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4:
                  if not stor2:
                      if not stor3:
                          require 4 * claimedEggs[caller].field_0
                          require (0 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / 4 * claimedEggs[caller].field_0) + stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0:
                          if 4 * claimedEggs[caller].field_0 * stor3 >= 0:
                              if 4 * claimedEggs[caller].field_0:
                                  if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                      if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if not stor3:
                                  if 4 * claimedEggs[caller].field_0:
                                      if (0 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (0 / 4 * claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0:
                                      if 4 * claimedEggs[caller].field_0 * stor3 >= 0:
                                          if 4 * claimedEggs[caller].field_0:
                                              if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                                  if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if not stor3:
                                      if marketEggs * stor2 >= marketEggs * stor2:
                                          if 4 * claimedEggs[caller].field_0:
                                              if (marketEggs * stor2 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                                  if (marketEggs * stor2 / 4 * claimedEggs[caller].field_0) + stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0:
                                          if (4 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                                              if 4 * claimedEggs[caller].field_0:
                                                  if ((4 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                                      if ((4 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 4 * claimedEggs[caller].field_0) + stor3:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          revert
      if not claimedEggs[caller].field_0:
          if not stor2:
              if stor3:
          else:
              if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                  if not stor2:
                      if stor3:
                  else:
                      if marketEggs * stor2 / stor2 == marketEggs:
                          if stor3:
                              if not 0 / stor3:
          revert
      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
      if goldOwner != caller:
          if not stor2:
              if not stor3:
                  require 2 * claimedEggs[caller].field_0
                  require (0 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3
                  require (0 / 2 * claimedEggs[caller].field_0) + stor3
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0:
                  if 2 * claimedEggs[caller].field_0 * stor3 >= 0:
                      if 2 * claimedEggs[caller].field_0:
                          if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                              if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          else:
              if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                  if not stor2:
                      if not stor3:
                          if 2 * claimedEggs[caller].field_0:
                              if (0 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / 2 * claimedEggs[caller].field_0) + stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0:
                              if 2 * claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 2 * claimedEggs[caller].field_0:
                                      if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if marketEggs * stor2 / stor2 == marketEggs:
                          if not stor3:
                              if marketEggs * stor2 >= marketEggs * stor2:
                                  if 2 * claimedEggs[caller].field_0:
                                      if (marketEggs * stor2 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (marketEggs * stor2 / 2 * claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0:
                                  if (2 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2:
                                      if 2 * claimedEggs[caller].field_0:
                                          if ((2 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                              if ((2 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 2 * claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          revert
      if not 2 * claimedEggs[caller].field_0:
          if not stor2:
              if stor3:
          else:
              if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                  if not stor2:
                      if stor3:
                  else:
                      if marketEggs * stor2 / stor2 == marketEggs:
                          if stor3:
                              if not 0 / stor3:
          revert
      require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
      if not stor2:
          if not stor3:
              require 8 * claimedEggs[caller].field_0
              require (0 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          require 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0
          require 8 * claimedEggs[caller].field_0 * stor3 >= 0
          require 8 * claimedEggs[caller].field_0
          require (8 * claimedEggs[caller].field_0 * stor3 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3
          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
      require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
      if stor2:
          require marketEggs * stor2 / stor2 == marketEggs
          if stor3:
              require 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0
              require (8 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
              require 8 * claimedEggs[caller].field_0
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          require marketEggs * stor2 >= marketEggs * stor2
      else:
          if not stor3:
              require 8 * claimedEggs[caller].field_0
              require (0 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          require 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0
          require 8 * claimedEggs[caller].field_0 * stor3 >= 0
      require 8 * claimedEggs[caller].field_0
  else:
      if block.timestamp - lastHatch[caller]:
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  if not stor2:
                      if not stor3:
                          if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                      if not 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if currentDevFee * 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 / 0 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) >= 0:
                                  if (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                      if ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                              if not 0 / ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if currentDevFee * 0 / ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 / 0 / ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if stor2:
                      require marketEggs * stor2 / stor2 == marketEggs
                      if stor3:
                          require (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketEggs * stor2 >= marketEggs * stor2
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                      require (marketEggs * stor2 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
                  else:
                      if not stor3:
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
                          if not eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require currentDevFee * eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 == currentDevFee
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / stor3 == (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) >= 0
                      require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                      require ((block.timestamp * hatcheryShrimp[caller] * stor3) - (lastHatch[caller] * hatcheryShrimp[caller] * stor3) + (claimedEggs[caller].field_0 * stor3) / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
              else:
                  if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                      if not stor2:
                          if stor3:
                      else:
                          if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                              if not stor2:
                                  if stor3:
                              else:
                                  if marketEggs * stor2 / stor2 == marketEggs:
                                      if stor3:
                                          if not 0 / stor3:
                      revert
                  require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                  if not stor2:
                      if not stor3:
                          if 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if (0 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                      if (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if stor2:
                      require marketEggs * stor2 / stor2 == marketEggs
                      if stor3:
                          require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                          require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require ((4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketEggs * stor2 >= marketEggs * stor2
                      require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (marketEggs * stor2 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                  else:
                      if not stor3:
                          require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (0 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0
                      require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
          else:
              if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                  if not stor2:
                      if stor3:
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if stor3:
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      if not 0 / stor3:
                  revert
              require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  if not stor2:
                      if not stor3:
                          if 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if (0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                      if (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if stor2:
                      require marketEggs * stor2 / stor2 == marketEggs
                      if stor3:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require ((2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketEggs * stor2 >= marketEggs * stor2
                      require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (marketEggs * stor2 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                  else:
                      if not stor3:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0
                      require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3
              else:
                  if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                      if not stor2:
                          if stor3:
                      else:
                          if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                              if not stor2:
                                  if stor3:
                              else:
                                  if marketEggs * stor2 / stor2 == marketEggs:
                                      if stor3:
                                          if not 0 / stor3:
                                              if marketEggs * stor2 >= marketEggs * stor2:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                  if not stor2:
                      if not stor3:
                          if 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if (0 / 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + stor3 >= stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              if 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if stor2:
                      require marketEggs * stor2 / stor2 == marketEggs
                      if stor3:
                          require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketEggs * stor2 >= marketEggs * stor2
                  else:
                      if not stor3:
                          require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 / stor3 == 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                      require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 * stor3 >= 0
      else:
          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
          if not stor10[caller]:
              if goldOwner != caller:
                  if not stor2:
                      if not stor3:
                          require claimedEggs[caller].field_0
                          require (0 / claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / claimedEggs[caller].field_0) + stor3
                          if 0 / (0 / claimedEggs[caller].field_0) + stor3:
                              require currentDevFee * 0 / (0 / claimedEggs[caller].field_0) + stor3 / 0 / (0 / claimedEggs[caller].field_0) + stor3 == currentDevFee
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          claimedEggs[caller].field_0 = 0
                          lastHatch[caller] = block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0:
                          if claimedEggs[caller].field_0 * stor3 >= 0:
                              if claimedEggs[caller].field_0:
                                  if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                      if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                          if not 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if currentDevFee * 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 / 0 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if stor2:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      require claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0
                                      require (claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                                      require claimedEggs[caller].field_0
                                      require ((claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / claimedEggs[caller].field_0) + stor3 >= stor3
                                      require ((claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / claimedEggs[caller].field_0) + stor3
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if marketEggs * stor2 >= marketEggs * stor2:
                                      if claimedEggs[caller].field_0:
                                          if (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                              if (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3:
                                                  if not eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if currentDevFee * eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (marketEggs * stor2 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not stor3:
                                  if claimedEggs[caller].field_0:
                                      if (0 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (0 / claimedEggs[caller].field_0) + stor3:
                                              if not eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if currentDevFee * eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (0 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[caller].field_0 * stor3 / stor3 == claimedEggs[caller].field_0:
                                      if claimedEggs[caller].field_0 * stor3 >= 0:
                                          if claimedEggs[caller].field_0:
                                              if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 >= stor3:
                                                  if (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                                      if not eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if currentDevFee * eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 / eth.balance(this.address) * stor2 / (claimedEggs[caller].field_0 * stor3 / claimedEggs[caller].field_0) + stor3 == currentDevFee:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              if not claimedEggs[caller].field_0:
                  if not stor2:
                      if stor3:
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if stor3:
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      if not 0 / stor3:
                  revert
              require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
              if not stor2:
                  if not stor3:
                      require 4 * claimedEggs[caller].field_0
                      require (0 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3
                      require (0 / 4 * claimedEggs[caller].field_0) + stor3
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0
                  require 4 * claimedEggs[caller].field_0 * stor3 >= 0
                  require 4 * claimedEggs[caller].field_0
                  require (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3
                  require (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      if 4 * claimedEggs[caller].field_0:
                          if (0 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                              if (0 / 4 * claimedEggs[caller].field_0) + stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0:
                          if 4 * claimedEggs[caller].field_0 * stor3 >= 0:
                              if 4 * claimedEggs[caller].field_0:
                                  if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                      if (4 * claimedEggs[caller].field_0 * stor3 / 4 * claimedEggs[caller].field_0) + stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require marketEggs * stor2 / stor2 == marketEggs
              if not stor3:
                  require marketEggs * stor2 >= marketEggs * stor2
                  require 4 * claimedEggs[caller].field_0
                  require (marketEggs * stor2 / 4 * claimedEggs[caller].field_0) + stor3 >= stor3
                  require (marketEggs * stor2 / 4 * claimedEggs[caller].field_0) + stor3
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require 4 * claimedEggs[caller].field_0 * stor3 / stor3 == 4 * claimedEggs[caller].field_0
              require (4 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
              require 4 * claimedEggs[caller].field_0
              require ((4 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 4 * claimedEggs[caller].field_0) + stor3 >= stor3
          else:
              if not claimedEggs[caller].field_0:
                  if not stor2:
                      if stor3:
                  else:
                      if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                          if not stor2:
                              if stor3:
                          else:
                              if marketEggs * stor2 / stor2 == marketEggs:
                                  if stor3:
                                      if not 0 / stor3:
                  revert
              require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
              if goldOwner != caller:
                  if not stor2:
                      if not stor3:
                          require 2 * claimedEggs[caller].field_0
                          require (0 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3
                          require (0 / 2 * claimedEggs[caller].field_0) + stor3
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0
                      require 2 * claimedEggs[caller].field_0 * stor3 >= 0
                      require 2 * claimedEggs[caller].field_0
                      require (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3
                      require (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if not stor2:
                      if not stor3:
                          if 2 * claimedEggs[caller].field_0:
                              if (0 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                  if (0 / 2 * claimedEggs[caller].field_0) + stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0:
                              if 2 * claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 2 * claimedEggs[caller].field_0:
                                      if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                          if (2 * claimedEggs[caller].field_0 * stor3 / 2 * claimedEggs[caller].field_0) + stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require 2 * claimedEggs[caller].field_0
                      require (marketEggs * stor2 / 2 * claimedEggs[caller].field_0) + stor3 >= stor3
                      require (marketEggs * stor2 / 2 * claimedEggs[caller].field_0) + stor3
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require 2 * claimedEggs[caller].field_0 * stor3 / stor3 == 2 * claimedEggs[caller].field_0
                  require (2 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
                  require 2 * claimedEggs[caller].field_0
                  require ((2 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) / 2 * claimedEggs[caller].field_0) + stor3 >= stor3
              else:
                  if not 2 * claimedEggs[caller].field_0:
                      if not stor2:
                          if stor3:
                      else:
                          if eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address):
                              if not stor2:
                                  if stor3:
                              else:
                                  if marketEggs * stor2 / stor2 == marketEggs:
                                      if stor3:
                                          if not 0 / stor3:
                      revert
                  require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                  if not stor2:
                      if not stor3:
                          if 8 * claimedEggs[caller].field_0:
                              if (0 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0:
                              if 8 * claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 8 * claimedEggs[caller].field_0:
                                      if (8 * claimedEggs[caller].field_0 * stor3 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require eth.balance(this.address) * stor2 / stor2 == eth.balance(this.address)
                  if not stor2:
                      if not stor3:
                          if 8 * claimedEggs[caller].field_0:
                              if (0 / 8 * claimedEggs[caller].field_0) + stor3 >= stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0:
                              if 8 * claimedEggs[caller].field_0 * stor3 >= 0:
                                  if 8 * claimedEggs[caller].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require marketEggs * stor2 / stor2 == marketEggs
                  if not stor3:
                      require marketEggs * stor2 >= marketEggs * stor2
                      require 8 * claimedEggs[caller].field_0
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require 8 * claimedEggs[caller].field_0 * stor3 / stor3 == 8 * claimedEggs[caller].field_0
                  require (8 * claimedEggs[caller].field_0 * stor3) + (marketEggs * stor2) >= marketEggs * stor2
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)

def BuyGold() payable: 
  require initialized
  require call.value >= currentGoldPrice
  require goldOwner != caller
  if call.value <= currentGoldPrice:
      if call.value:
          require currentDevFee * call.value / call.value == currentDevFee
          require currentDevFee * call.value / 100 <= call.value
          require lastHatch[caller] <= block.timestamp
          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[caller]:
              if block.timestamp - lastHatch[caller]:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp - lastHatch[stor16]:
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                  else:
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
                          if goldOwner != caller:
                              require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                          else:
                              if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              else:
                                  require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                                  require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  claimedEggs[caller].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                              require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                  else:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                          if caller == goldOwner:
                              if not 2 * claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                              require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                          else:
                              require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 0
                              claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
          else:
              if EGGS_TO_HATCH_1SHRIMP:
                  require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if not EGGS_TO_HATCH_1SHRIMP:
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                      else:
                          if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                          else:
                              require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                              require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                  else:
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                      else:
                          require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
                          if caller == goldOwner:
                              if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                              require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                          else:
                              require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not block.timestamp - lastHatch[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                          require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                  else:
                      if not claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if EGGS_TO_HATCH_1SHRIMP:
      else:
          require 0 <= call.value
          require lastHatch[caller] <= block.timestamp
          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[caller]:
              if block.timestamp - lastHatch[caller]:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                      else:
                          if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                  else:
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
                          if goldOwner != caller:
                              require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                                      require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                          require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              else:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  if stor10[stor16]:
                          else:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                  else:
                      if not claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - lastHatch[stor16]:
          else:
              if EGGS_TO_HATCH_1SHRIMP:
                  require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                      else:
                          if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not block.timestamp - lastHatch[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                          require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                  else:
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                          require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if EGGS_TO_HATCH_1SHRIMP:
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if stor10[caller]:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                                      if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          else:
                              require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                              require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  if caller == goldOwner:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp - lastHatch[stor16]:
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                      require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = 0
                  claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                  lastHatch[caller] = block.timestamp
                  require lastHatch[stor16] <= block.timestamp
                  if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      if block.timestamp - lastHatch[stor16]:
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                      else:
                          require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if stor10[stor16]:
                  else:
                      if EGGS_TO_HATCH_1SHRIMP:
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                          require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if not stor10[stor16]:
                      else:
                          require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if not stor10[stor16]:
                              if goldOwner == goldOwner:
  else:
      if currentGoldPrice:
          require currentDevFee * currentGoldPrice / currentGoldPrice == currentDevFee
          require currentDevFee * currentGoldPrice / 100 <= currentGoldPrice
          require lastHatch[caller] <= block.timestamp
          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[caller]:
              if block.timestamp - lastHatch[caller]:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp - lastHatch[stor16]:
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                  else:
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
                          if goldOwner != caller:
                              require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                          else:
                              if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              else:
                                  require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                                  require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  claimedEggs[caller].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                              require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                  else:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                          if caller == goldOwner:
                              if not 2 * claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                              require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                          else:
                              require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 0
                              claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
          else:
              if EGGS_TO_HATCH_1SHRIMP:
                  require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if not EGGS_TO_HATCH_1SHRIMP:
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                      else:
                          if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                          else:
                              require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                              require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                  else:
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                      else:
                          require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
                          if caller == goldOwner:
                              if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                              require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                          else:
                              require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not block.timestamp - lastHatch[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                          require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                  else:
                      if not claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if EGGS_TO_HATCH_1SHRIMP:
      else:
          require 0 <= currentGoldPrice
          require lastHatch[caller] <= block.timestamp
          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[caller]:
              if block.timestamp - lastHatch[caller]:
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) / block.timestamp - lastHatch[caller] == hatcheryShrimp[caller]
                  require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                      else:
                          if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                          else:
                              require 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 4 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                  else:
                      if not (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 2
                          if goldOwner != caller:
                              require (2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              if not 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0:
                                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                                  lastHatch[caller] = block.timestamp
                                  require lastHatch[stor16] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 / 2 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0 == 4
                              require (8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 += 8 * (block.timestamp * hatcheryShrimp[caller]) - (lastHatch[caller] * hatcheryShrimp[caller]) + claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if caller == goldOwner:
                          if not claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                                      require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                          require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - lastHatch[stor16]:
                      else:
                          require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 0
                          claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              else:
                                  require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  if stor10[stor16]:
                          else:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                  else:
                      if not claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                          require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - lastHatch[stor16]:
          else:
              if EGGS_TO_HATCH_1SHRIMP:
                  require hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[caller]
                  require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if not stor10[caller]:
                      if goldOwner != caller:
                          require (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0) >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 = (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + (2 * claimedEggs[caller].field_0)
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          else:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                                  require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                              if not stor10[stor16]:
                      else:
                          if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if not EGGS_TO_HATCH_1SHRIMP:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not block.timestamp - lastHatch[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                          require (4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 4 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                  else:
                      if not (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                          if caller == goldOwner:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if not EGGS_TO_HATCH_1SHRIMP:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not block.timestamp - lastHatch[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              lastHatch[caller] = block.timestamp
                              require lastHatch[stor16] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 / 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0 == 4
                          require (8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          claimedEggs[caller].field_0 += 8 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require (2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0) + claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 += 2 * (hatcheryShrimp[caller] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if EGGS_TO_HATCH_1SHRIMP:
              else:
                  require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  if stor10[caller]:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if caller == goldOwner:
                              if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                          else:
                              if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                                  if EGGS_TO_HATCH_1SHRIMP:
                                      if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if block.timestamp - lastHatch[stor16]:
                                  require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 2 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 2
                      if caller == goldOwner:
                          if not 2 * claimedEggs[caller].field_0:
                              require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          else:
                              require 8 * claimedEggs[caller].field_0 / 2 * claimedEggs[caller].field_0 == 4
                              require 10 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                              claimedEggs[caller].field_0 = 10 * claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 0
                      claimedEggs[caller].field_2 = claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  if caller == goldOwner:
                      if not claimedEggs[caller].field_0:
                          require claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                          lastHatch[caller] = block.timestamp
                          require lastHatch[stor16] <= block.timestamp
                          if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                              if EGGS_TO_HATCH_1SHRIMP:
                                  if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp - lastHatch[stor16]:
                              require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 4 * claimedEggs[caller].field_0 / claimedEggs[caller].field_0 == 4
                      require 6 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                      claimedEggs[caller].field_0 = 6 * claimedEggs[caller].field_0
                      lastHatch[caller] = block.timestamp
                      require lastHatch[stor16] <= block.timestamp
                      if EGGS_TO_HATCH_1SHRIMP < block.timestamp - lastHatch[stor16]:
                          if not EGGS_TO_HATCH_1SHRIMP:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not block.timestamp - lastHatch[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require 2 * claimedEggs[caller].field_0 >= claimedEggs[caller].field_0
                  claimedEggs[caller].field_0 = 0
                  claimedEggs[caller].field_1 = claimedEggs[caller].field_0
                  lastHatch[caller] = block.timestamp
                  require lastHatch[stor16] <= block.timestamp
                  if EGGS_TO_HATCH_1SHRIMP >= block.timestamp - lastHatch[stor16]:
                      if block.timestamp - lastHatch[stor16]:
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) / block.timestamp - lastHatch[stor16] == hatcheryShrimp[stor16]
                          require (block.timestamp * hatcheryShrimp[stor16]) - (lastHatch[stor16] * hatcheryShrimp[stor16]) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                      else:
                          require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if stor10[stor16]:
                  else:
                      if EGGS_TO_HATCH_1SHRIMP:
                          require hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP / EGGS_TO_HATCH_1SHRIMP == hatcheryShrimp[stor16]
                          require (hatcheryShrimp[stor16] * EGGS_TO_HATCH_1SHRIMP) + claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if not stor10[stor16]:
                      else:
                          require claimedEggs[stor16].field_0 >= claimedEggs[stor16].field_0
                          if not stor10[stor16]:
                              if goldOwner == goldOwner:
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


