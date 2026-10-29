# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  CELLS_TO_MAKE_1_SPERM is uint256 at storage 0
  STARTING_SPERM is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  initialized is uint8 at storage 4
  spermlordAddress is address at storage 4 offset 8
  spermlordReq is uint256 at storage 5
  ballSperm is mapping of struct at storage 6
  claimedCells is mapping of uint256 at storage 7
  lastEvent is mapping of uint256 at storage 8
  referrals is mapping of address at storage 9
  marketCells is uint256 at storage 10

def initialized(): # not payable
  return bool(initialized)

def spermlordReq(): # not payable
  return spermlordReq

def STARTING_SPERM(): # not payable
  return STARTING_SPERM

def lastEvent(address _param1): # not payable
  return lastEvent[_param1]

def ballSperm(address _param1): # not payable
  return ballSperm[_param1].field_0

def referrals(address _param1): # not payable
  return referrals[_param1]

def claimedCells(address _param1): # not payable
  return claimedCells[_param1]

def getSpermlordReq(): # not payable
  return spermlordReq

def getMySperm(): # not payable
  return ballSperm[caller].field_0

def spermlordAddress(): # not payable
  return spermlordAddress

def marketCells(): # not payable
  return marketCells

def CELLS_TO_MAKE_1_SPERM(): # not payable
  return CELLS_TO_MAKE_1_SPERM

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def seedMarket(uint256 eggs) payable: 
  require not marketCells
  initialized = 1
  marketCells = eggs

def devFee(uint256 amount): # not payable
  if not amount:
      return 0
  require amount
  require 4 * amount / amount == 4
  return (4 * amount / 100)

def becomeSpermlord(): # not payable
  require initialized
  require spermlordAddress != caller
  require ballSperm[caller].field_0 >= spermlordReq
  require spermlordReq <= ballSperm[caller].field_0
  ballSperm[caller].field_0 -= spermlordReq
  spermlordReq = ballSperm[caller].field_0
  spermlordAddress = caller

def getFreeSperm() payable: 
  require initialized
  require call.value == 10^15
  call spermlordAddress with:
     value call.value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require not ballSperm[caller].field_0
  lastEvent[caller] = block.timestamp
  ballSperm[caller].field_0 = STARTING_SPERM

def getCellsSinceLastEvent(address adr): # not payable
  require lastEvent[address(adr)] <= block.timestamp
  if CELLS_TO_MAKE_1_SPERM < block.timestamp - lastEvent[address(adr)]:
      if not CELLS_TO_MAKE_1_SPERM:
          return 0
      if CELLS_TO_MAKE_1_SPERM:
          if CELLS_TO_MAKE_1_SPERM * ballSperm[address(adr)].field_0 / CELLS_TO_MAKE_1_SPERM == ballSperm[address(adr)].field_0:
              return (CELLS_TO_MAKE_1_SPERM * ballSperm[address(adr)].field_0)
  else:
      if not block.timestamp - lastEvent[address(adr)]:
          return 0
      if block.timestamp - lastEvent[address(adr)]:
          if (block.timestamp * ballSperm[address(adr)].field_0) - (lastEvent[address(adr)] * ballSperm[address(adr)].field_0) / block.timestamp - lastEvent[address(adr)] == ballSperm[address(adr)].field_0:
              return ((block.timestamp * ballSperm[address(adr)].field_0) - (lastEvent[address(adr)] * ballSperm[address(adr)].field_0))
  revert

def getMyCells(): # not payable
  require lastEvent[caller] <= block.timestamp
  if CELLS_TO_MAKE_1_SPERM < block.timestamp - lastEvent[caller]:
      if not CELLS_TO_MAKE_1_SPERM:
          if claimedCells[caller] >= claimedCells[caller]:
              return claimedCells[caller]
      else:
          if CELLS_TO_MAKE_1_SPERM:
              if CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 / CELLS_TO_MAKE_1_SPERM == ballSperm[caller].field_0:
                  if claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= claimedCells[caller]:
                      return (claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
  else:
      if not block.timestamp - lastEvent[caller]:
          if claimedCells[caller] >= claimedCells[caller]:
              return claimedCells[caller]
      else:
          if block.timestamp - lastEvent[caller]:
              if (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / block.timestamp - lastEvent[caller] == ballSperm[caller].field_0:
                  if claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= claimedCells[caller]:
                      return (claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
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

def calculateCellBuySimple(uint256 eth): # not payable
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
          if stor2 * marketCells / stor2 == marketCells:
              if not stor2:
                  if not stor3:
                      if eth:
                          if stor3 + (0 / eth) >= stor3:
                              if stor3 + (0 / eth):
                                  return (stor2 * marketCells / stor3 + (0 / eth))
                  else:
                      if stor3:
                          if stor3 * eth / stor3 == eth:
                              if stor3 * eth >= 0:
                                  if eth:
                                      if stor3 + (stor3 * eth / eth) >= stor3:
                                          if stor3 + (stor3 * eth / eth):
                                              return (stor2 * marketCells / stor3 + (stor3 * eth / eth))
              else:
                  if stor2:
                      if stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address):
                          if not stor3:
                              if stor2 * eth.balance(this.address) >= stor2 * eth.balance(this.address):
                                  if eth:
                                      if stor3 + (stor2 * eth.balance(this.address) / eth) >= stor3:
                                          if stor3 + (stor2 * eth.balance(this.address) / eth):
                                              return (stor2 * marketCells / stor3 + (stor2 * eth.balance(this.address) / eth))
                          else:
                              if stor3:
                                  if stor3 * eth / stor3 == eth:
                                      if (stor2 * eth.balance(this.address)) + (stor3 * eth) >= stor2 * eth.balance(this.address):
                                          if eth:
                                              if stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth) >= stor3:
                                                  if stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth):
                                                      return (stor2 * marketCells / stor3 + ((stor2 * eth.balance(this.address)) + (stor3 * eth) / eth))
  revert

def calculateCellBuy(uint256 eth, uint256 contractBalance): # not payable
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
          if stor2 * marketCells / stor2 == marketCells:
              if not stor2:
                  if not stor3:
                      if eth:
                          if stor3 + (0 / eth) >= stor3:
                              if stor3 + (0 / eth):
                                  return (stor2 * marketCells / stor3 + (0 / eth))
                  else:
                      if stor3:
                          if stor3 * eth / stor3 == eth:
                              if stor3 * eth >= 0:
                                  if eth:
                                      if stor3 + (stor3 * eth / eth) >= stor3:
                                          if stor3 + (stor3 * eth / eth):
                                              return (stor2 * marketCells / stor3 + (stor3 * eth / eth))
              else:
                  if stor2:
                      if stor2 * contractBalance / stor2 == contractBalance:
                          if not stor3:
                              if stor2 * contractBalance >= stor2 * contractBalance:
                                  if eth:
                                      if stor3 + (stor2 * contractBalance / eth) >= stor3:
                                          if stor3 + (stor2 * contractBalance / eth):
                                              return (stor2 * marketCells / stor3 + (stor2 * contractBalance / eth))
                          else:
                              if stor3:
                                  if stor3 * eth / stor3 == eth:
                                      if (stor2 * contractBalance) + (stor3 * eth) >= stor2 * contractBalance:
                                          if eth:
                                              if stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth) >= stor3:
                                                  if stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth):
                                                      return (stor2 * marketCells / stor3 + ((stor2 * contractBalance) + (stor3 * eth) / eth))
  revert

def calculateCellSell(uint256 cells): # not payable
  if not stor2:
      if not stor3:
          if cells:
              if stor3 + (0 / cells) >= stor3:
                  if stor3 + (0 / cells):
                      return (0 / stor3 + (0 / cells))
      else:
          if stor3:
              if stor3 * cells / stor3 == cells:
                  if stor3 * cells >= 0:
                      if cells:
                          if stor3 + (stor3 * cells / cells) >= stor3:
                              if stor3 + (stor3 * cells / cells):
                                  return (0 / stor3 + (stor3 * cells / cells))
  else:
      if stor2:
          if stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address):
              if not stor2:
                  if not stor3:
                      if cells:
                          if stor3 + (0 / cells) >= stor3:
                              if stor3 + (0 / cells):
                                  return (stor2 * eth.balance(this.address) / stor3 + (0 / cells))
                  else:
                      if stor3:
                          if stor3 * cells / stor3 == cells:
                              if stor3 * cells >= 0:
                                  if cells:
                                      if stor3 + (stor3 * cells / cells) >= stor3:
                                          if stor3 + (stor3 * cells / cells):
                                              return (stor2 * eth.balance(this.address) / stor3 + (stor3 * cells / cells))
              else:
                  if stor2:
                      if stor2 * marketCells / stor2 == marketCells:
                          if not stor3:
                              if stor2 * marketCells >= stor2 * marketCells:
                                  if cells:
                                      if stor3 + (stor2 * marketCells / cells) >= stor3:
                                          if stor3 + (stor2 * marketCells / cells):
                                              return (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / cells))
                          else:
                              if stor3:
                                  if stor3 * cells / stor3 == cells:
                                      if (stor2 * marketCells) + (stor3 * cells) >= stor2 * marketCells:
                                          if cells:
                                              if stor3 + ((stor2 * marketCells) + (stor3 * cells) / cells) >= stor3:
                                                  if stor3 + ((stor2 * marketCells) + (stor3 * cells) / cells):
                                                      return (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * cells) / cells))
  revert

def makeSperm(address ref): # not payable
  require initialized
  if not referrals[caller]:
      if referrals[caller] != caller:
          referrals[caller] = ref
  require lastEvent[caller] <= block.timestamp
  if CELLS_TO_MAKE_1_SPERM < block.timestamp - lastEvent[caller]:
      if not CELLS_TO_MAKE_1_SPERM:
          require claimedCells[caller] >= claimedCells[caller]
          require CELLS_TO_MAKE_1_SPERM
          require ballSperm[caller].field_0 + (claimedCells[caller] / CELLS_TO_MAKE_1_SPERM) >= ballSperm[caller].field_0
          ballSperm[caller].field_0 += claimedCells[caller] / CELLS_TO_MAKE_1_SPERM
          claimedCells[caller] = 0
          lastEvent[caller] = block.timestamp
          require claimedCells[stor9[caller]] + (claimedCells[caller] / 5) >= claimedCells[stor9[caller]]
          claimedCells[stor9[caller]] += claimedCells[caller] / 5
          require marketCells + (claimedCells[caller] / 10) >= marketCells
          marketCells += claimedCells[caller] / 10
      else:
          require CELLS_TO_MAKE_1_SPERM
          require CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 / CELLS_TO_MAKE_1_SPERM == ballSperm[caller].field_0
          require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= claimedCells[caller]
          require CELLS_TO_MAKE_1_SPERM
          require ballSperm[caller].field_0 + (claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / CELLS_TO_MAKE_1_SPERM) >= ballSperm[caller].field_0
          ballSperm[caller].field_0 += claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / CELLS_TO_MAKE_1_SPERM
          claimedCells[caller] = 0
          lastEvent[caller] = block.timestamp
          require claimedCells[stor9[caller]] + (claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / 5) >= claimedCells[stor9[caller]]
          claimedCells[stor9[caller]] += claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / 5
          require marketCells + (claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / 10) >= marketCells
          marketCells += claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) / 10
  else:
      if not block.timestamp - lastEvent[caller]:
          require claimedCells[caller] >= claimedCells[caller]
          require CELLS_TO_MAKE_1_SPERM
          require ballSperm[caller].field_0 + (claimedCells[caller] / CELLS_TO_MAKE_1_SPERM) >= ballSperm[caller].field_0
          ballSperm[caller].field_0 += claimedCells[caller] / CELLS_TO_MAKE_1_SPERM
          claimedCells[caller] = 0
          lastEvent[caller] = block.timestamp
          require claimedCells[stor9[caller]] + (claimedCells[caller] / 5) >= claimedCells[stor9[caller]]
          claimedCells[stor9[caller]] += claimedCells[caller] / 5
          require marketCells + (claimedCells[caller] / 10) >= marketCells
          marketCells += claimedCells[caller] / 10
      else:
          require block.timestamp - lastEvent[caller]
          require (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / block.timestamp - lastEvent[caller] == ballSperm[caller].field_0
          require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= claimedCells[caller]
          require CELLS_TO_MAKE_1_SPERM
          require ballSperm[caller].field_0 + (claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / CELLS_TO_MAKE_1_SPERM) >= ballSperm[caller].field_0
          ballSperm[caller].field_0 += claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / CELLS_TO_MAKE_1_SPERM
          claimedCells[caller] = 0
          lastEvent[caller] = block.timestamp
          require claimedCells[stor9[caller]] + (claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / 5) >= claimedCells[stor9[caller]]
          claimedCells[stor9[caller]] += claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / 5
          require marketCells + (claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / 10) >= marketCells
          marketCells += claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / 10

def buyCells() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  if not stor2:
      if not stor3:
          require call.value
          require stor3 + (0 / call.value) >= stor3
          require stor3 + (0 / call.value)
          if not 0 / stor3 + (0 / call.value):
              require 0 <= 0 / stor3 + (0 / call.value)
              require claimedCells[caller] + (0 / stor3 + (0 / call.value)) >= claimedCells[caller]
              claimedCells[caller] += 0 / stor3 + (0 / call.value)
          else:
              require 0 / stor3 + (0 / call.value)
              require 4 * 0 / stor3 + (0 / call.value) / 0 / stor3 + (0 / call.value) == 4
              require 4 * 0 / stor3 + (0 / call.value) / 100 <= 0 / stor3 + (0 / call.value)
              require claimedCells[caller] + (0 / stor3 + (0 / call.value)) - (4 * 0 / stor3 + (0 / call.value) / 100) >= claimedCells[caller]
              claimedCells[caller] = claimedCells[caller] + (0 / stor3 + (0 / call.value)) - (4 * 0 / stor3 + (0 / call.value) / 100)
      else:
          require stor3
          require stor3 * call.value / stor3 == call.value
          require stor3 * call.value >= 0
          require call.value
          require stor3 + (stor3 * call.value / call.value) >= stor3
          require stor3 + (stor3 * call.value / call.value)
          if not 0 / stor3 + (stor3 * call.value / call.value):
              require 0 <= 0 / stor3 + (stor3 * call.value / call.value)
              require claimedCells[caller] + (0 / stor3 + (stor3 * call.value / call.value)) >= claimedCells[caller]
              claimedCells[caller] += 0 / stor3 + (stor3 * call.value / call.value)
          else:
              require 0 / stor3 + (stor3 * call.value / call.value)
              require 4 * 0 / stor3 + (stor3 * call.value / call.value) / 0 / stor3 + (stor3 * call.value / call.value) == 4
              require 4 * 0 / stor3 + (stor3 * call.value / call.value) / 100 <= 0 / stor3 + (stor3 * call.value / call.value)
              require claimedCells[caller] + (0 / stor3 + (stor3 * call.value / call.value)) - (4 * 0 / stor3 + (stor3 * call.value / call.value) / 100) >= claimedCells[caller]
              claimedCells[caller] = claimedCells[caller] + (0 / stor3 + (stor3 * call.value / call.value)) - (4 * 0 / stor3 + (stor3 * call.value / call.value) / 100)
  else:
      require stor2
      require stor2 * marketCells / stor2 == marketCells
      if not stor2:
          if not stor3:
              require call.value
              require stor3 + (0 / call.value) >= stor3
              require stor3 + (0 / call.value)
              if not stor2 * marketCells / stor3 + (0 / call.value):
                  require 0 <= stor2 * marketCells / stor3 + (0 / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + (0 / call.value)) >= claimedCells[caller]
                  claimedCells[caller] += stor2 * marketCells / stor3 + (0 / call.value)
              else:
                  require stor2 * marketCells / stor3 + (0 / call.value)
                  require 4 * stor2 * marketCells / stor3 + (0 / call.value) / stor2 * marketCells / stor3 + (0 / call.value) == 4
                  require 4 * stor2 * marketCells / stor3 + (0 / call.value) / 100 <= stor2 * marketCells / stor3 + (0 / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + (0 / call.value)) - (4 * stor2 * marketCells / stor3 + (0 / call.value) / 100) >= claimedCells[caller]
                  claimedCells[caller] = claimedCells[caller] + (stor2 * marketCells / stor3 + (0 / call.value)) - (4 * stor2 * marketCells / stor3 + (0 / call.value) / 100)
          else:
              require stor3
              require stor3 * call.value / stor3 == call.value
              require stor3 * call.value >= 0
              require call.value
              require stor3 + (stor3 * call.value / call.value) >= stor3
              require stor3 + (stor3 * call.value / call.value)
              if not stor2 * marketCells / stor3 + (stor3 * call.value / call.value):
                  require 0 <= stor2 * marketCells / stor3 + (stor3 * call.value / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + (stor3 * call.value / call.value)) >= claimedCells[caller]
                  claimedCells[caller] += stor2 * marketCells / stor3 + (stor3 * call.value / call.value)
              else:
                  require stor2 * marketCells / stor3 + (stor3 * call.value / call.value)
                  require 4 * stor2 * marketCells / stor3 + (stor3 * call.value / call.value) / stor2 * marketCells / stor3 + (stor3 * call.value / call.value) == 4
                  require 4 * stor2 * marketCells / stor3 + (stor3 * call.value / call.value) / 100 <= stor2 * marketCells / stor3 + (stor3 * call.value / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + (stor3 * call.value / call.value)) - (4 * stor2 * marketCells / stor3 + (stor3 * call.value / call.value) / 100) >= claimedCells[caller]
                  claimedCells[caller] = claimedCells[caller] + (stor2 * marketCells / stor3 + (stor3 * call.value / call.value)) - (4 * stor2 * marketCells / stor3 + (stor3 * call.value / call.value) / 100)
      else:
          require stor2
          require (eth.balance(this.address) * stor2) - (call.value * stor2) / stor2 == eth.balance(this.address) - call.value
          if not stor3:
              require call.value
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) >= stor3
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
              if not stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value):
                  require 0 <= stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) >= claimedCells[caller]
                  claimedCells[caller] += stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
              else:
                  require stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  require 4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) == 4
                  require 4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100 <= stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) - (4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100) >= claimedCells[caller]
                  claimedCells[caller] = claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value)) - (4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) / call.value) / 100)
          else:
              require stor3
              require stor3 * call.value / stor3 == call.value
              require stor3 * call.value >= 0
              require call.value
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) >= stor3
              require stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
              if not stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value):
                  require 0 <= stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) >= claimedCells[caller]
                  claimedCells[caller] += stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
              else:
                  require stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  require 4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) == 4
                  require 4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100 <= stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)
                  require claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) - (4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100) >= claimedCells[caller]
                  claimedCells[caller] = claimedCells[caller] + (stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value)) - (4 * stor2 * marketCells / stor3 + ((eth.balance(this.address) * stor2) - (call.value * stor2) + (stor3 * call.value) / call.value) / 100)
  if not call.value:
      call spermlordAddress with:
           gas 2300 wei
  else:
      require call.value
      require 4 * call.value / call.value == 4
      call spermlordAddress with:
         value 4 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def sellCells(): # not payable
  require initialized
  require lastEvent[caller] <= block.timestamp
  if CELLS_TO_MAKE_1_SPERM < block.timestamp - lastEvent[caller]:
      if not CELLS_TO_MAKE_1_SPERM:
          require claimedCells[caller] >= claimedCells[caller]
          if not stor2:
              if not stor3:
                  require claimedCells[caller]
                  require stor3 + (0 / claimedCells[caller]) >= stor3
                  require stor3 + (0 / claimedCells[caller])
                  if not 0 / stor3 + (0 / claimedCells[caller]):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedCells[caller])
                      call caller with:
                         value 0 / stor3 + (0 / claimedCells[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedCells[caller])
                      require 4 * 0 / stor3 + (0 / claimedCells[caller]) / 0 / stor3 + (0 / claimedCells[caller]) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (0 / claimedCells[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (0 / claimedCells[caller]) / 100 <= 0 / stor3 + (0 / claimedCells[caller])
                      call caller with:
                         value (0 / stor3 + (0 / claimedCells[caller])) - (4 * 0 / stor3 + (0 / claimedCells[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                  require stor3 * claimedCells[caller] >= 0
                  require claimedCells[caller]
                  require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) >= stor3
                  require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                  if not 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      call caller with:
                         value 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      require 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 <= 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      call caller with:
                         value (0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])) - (4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedCells[caller]
                      require stor3 + (0 / claimedCells[caller]) >= stor3
                      require stor3 + (0 / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                      require stor3 * claimedCells[caller] >= 0
                      require claimedCells[caller]
                      require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) >= stor3
                      require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketCells / stor2 == marketCells
                  if not stor3:
                      require stor2 * marketCells >= stor2 * marketCells
                      require claimedCells[caller]
                      require stor3 + (stor2 * marketCells / claimedCells[caller]) >= stor3
                      require stor3 + (stor2 * marketCells / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                      require (stor2 * marketCells) + (stor3 * claimedCells[caller]) >= stor2 * marketCells
                      require claimedCells[caller]
                      require stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) >= stor3
                      require stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require CELLS_TO_MAKE_1_SPERM
          require CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 / CELLS_TO_MAKE_1_SPERM == ballSperm[caller].field_0
          require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= claimedCells[caller]
          if not stor2:
              if not stor3:
                  require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                  require stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                  require stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                  if not 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      call caller with:
                         value 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      require 4 * 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      call caller with:
                         value (0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * 0 / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                  require (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) >= 0
                  require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                  require stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                  require stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                  if not 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      call caller with:
                         value 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      require 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      call caller with:
                         value (0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                      require stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) >= 0
                      require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                      require stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketCells / stor2 == marketCells
                  if not stor3:
                      require stor2 * marketCells >= stor2 * marketCells
                      require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                      require stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require (stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) >= stor2 * marketCells
                      require claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                      require stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) >= stor3
                      require stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (CELLS_TO_MAKE_1_SPERM * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
  else:
      if not block.timestamp - lastEvent[caller]:
          require claimedCells[caller] >= claimedCells[caller]
          if not stor2:
              if not stor3:
                  require claimedCells[caller]
                  require stor3 + (0 / claimedCells[caller]) >= stor3
                  require stor3 + (0 / claimedCells[caller])
                  if not 0 / stor3 + (0 / claimedCells[caller]):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedCells[caller])
                      call caller with:
                         value 0 / stor3 + (0 / claimedCells[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedCells[caller])
                      require 4 * 0 / stor3 + (0 / claimedCells[caller]) / 0 / stor3 + (0 / claimedCells[caller]) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (0 / claimedCells[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (0 / claimedCells[caller]) / 100 <= 0 / stor3 + (0 / claimedCells[caller])
                      call caller with:
                         value (0 / stor3 + (0 / claimedCells[caller])) - (4 * 0 / stor3 + (0 / claimedCells[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                  require stor3 * claimedCells[caller] >= 0
                  require claimedCells[caller]
                  require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) >= stor3
                  require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                  if not 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      call caller with:
                         value 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      require 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] >= marketCells
                      marketCells += claimedCells[caller]
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 <= 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      call caller with:
                         value (0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])) - (4 * 0 / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedCells[caller]
                      require stor3 + (0 / claimedCells[caller]) >= stor3
                      require stor3 + (0 / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                      require stor3 * claimedCells[caller] >= 0
                      require claimedCells[caller]
                      require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) >= stor3
                      require stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor3 * claimedCells[caller] / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketCells / stor2 == marketCells
                  if not stor3:
                      require stor2 * marketCells >= stor2 * marketCells
                      require claimedCells[caller]
                      require stor3 + (stor2 * marketCells / claimedCells[caller]) >= stor3
                      require stor3 + (stor2 * marketCells / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require stor3 * claimedCells[caller] / stor3 == claimedCells[caller]
                      require (stor2 * marketCells) + (stor3 * claimedCells[caller]) >= stor2 * marketCells
                      require claimedCells[caller]
                      require stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) >= stor3
                      require stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] >= marketCells
                          marketCells += claimedCells[caller]
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller])) - (4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (stor3 * claimedCells[caller]) / claimedCells[caller]) / 100) wei
                               gas 2300 * is_zero(value) wei
      else:
          require block.timestamp - lastEvent[caller]
          require (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) / block.timestamp - lastEvent[caller] == ballSperm[caller].field_0
          require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= claimedCells[caller]
          if not stor2:
              if not stor3:
                  require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                  require stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                  require stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                  if not 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      call caller with:
                         value 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      require 4 * 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      call caller with:
                         value (0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * 0 / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require stor3
                  require (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                  require (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) >= 0
                  require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                  require stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                  require stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                  if not 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      call spermlordAddress with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 0 <= 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      call caller with:
                         value 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      require 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                      if not ballSperm[caller].field_0 / 3:
                          ballSperm[caller].field_0 = 0
                      else:
                          require ballSperm[caller].field_0 / 3
                          require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                          ballSperm[caller].field_0 = 0
                          ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                      claimedCells[caller] = 0
                      lastEvent[caller] = block.timestamp
                      require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                      marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      call spermlordAddress with:
                         value 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      require 4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      call caller with:
                         value (0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * 0 / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                           gas 2300 * is_zero(value) wei
          else:
              require stor2
              require stor2 * eth.balance(this.address) / stor2 == eth.balance(this.address)
              if not stor2:
                  if not stor3:
                      require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                      require stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + (0 / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) >= 0
                      require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                      require stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + ((claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
              else:
                  require stor2
                  require stor2 * marketCells / stor2 == marketCells
                  if not stor3:
                      require stor2 * marketCells >= stor2 * marketCells
                      require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                      require stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + (stor2 * marketCells / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require stor3
                      require (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / stor3 == claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require (stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) >= stor2 * marketCells
                      require claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                      require stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) >= stor3
                      require stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                      if not stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)):
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 0 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) == 4
                          if not ballSperm[caller].field_0 / 3:
                              ballSperm[caller].field_0 = 0
                          else:
                              require ballSperm[caller].field_0 / 3
                              require 2 * ballSperm[caller].field_0 / 3 / ballSperm[caller].field_0 / 3 == 2
                              ballSperm[caller].field_0 = 0
                              ballSperm[caller].field_1 = uint255(ballSperm[caller].field_0 / 3)
                          claimedCells[caller] = 0
                          lastEvent[caller] = block.timestamp
                          require marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0) >= marketCells
                          marketCells = marketCells + claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)
                          call spermlordAddress with:
                             value 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          require 4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100 <= stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))
                          call caller with:
                             value (stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0))) - (4 * stor2 * eth.balance(this.address) / stor3 + ((stor2 * marketCells) + (claimedCells[caller] * stor3) + (block.timestamp * ballSperm[caller].field_0 * stor3) - (lastEvent[caller] * ballSperm[caller].field_0 * stor3) / claimedCells[caller] + (block.timestamp * ballSperm[caller].field_0) - (lastEvent[caller] * ballSperm[caller].field_0)) / 100) wei
                               gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


