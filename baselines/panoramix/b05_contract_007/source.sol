# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)
const GRAPE_SECS_TO_GROW_VINE = (24 * 3600)
const LAND_ADDRESS = 0x2c1e693ccc537c8c98c73fac0262cd7e18a3ad60
const VINE_CAPACITY_PER_LAND = 1000
const STARTING_VINES = 300

def storage:
  initialized is uint8 at storage 0
  ceoAddress is address at storage 0 offset 8
  ceoWalletAddress is address at storage 1
  vineyardVines is mapping of uint256 at storage 2
  purchasedGrapes is mapping of uint256 at storage 3
  lastHarvest is mapping of uint256 at storage 4
  referrals is mapping of address at storage 5
  stor6 is bool at storage 6
  stor6 is uint256 at storage 6
  stor6 is uint256 at storage 6 offset 1
  marketGrapes is uint256 at storage 6
  myLandMultiplier is mapping of uint256 at storage 7
  totalVineCapacity is mapping of uint256 at storage 8
  myWine is mapping of uint256 at storage 9
  wineProductionRate is mapping of uint256 at storage 10
  grapesToBuildWinery is uint256 at storage 11
  grapesToProduceBottle is uint256 at storage 12
  stor13 is address at storage 13

def ceoAddress(): # not payable
  return ceoAddress

def purchasedGrapes(address _param1): # not payable
  return purchasedGrapes[_param1]

def initialized(): # not payable
  return bool(initialized)

def totalVineCapacity(address _param1): # not payable
  return totalVineCapacity[_param1]

def ceoWallet(): # not payable
  return ceoWalletAddress

def getMyLandMultiplier(): # not payable
  return myLandMultiplier[caller]

def lastHarvest(address _farmer): # not payable
  return lastHarvest[_farmer]

def vineyardVines(address _param1): # not payable
  return vineyardVines[_param1]

def grapesToProduceBottle(): # not payable
  return grapesToProduceBottle

def grapesToBuildWinery(): # not payable
  return grapesToBuildWinery

def getWineProductionRate(): # not payable
  return wineProductionRate[caller]

def referrals(address _param1): # not payable
  return referrals[_param1]

def getGrapesToBuildWinery(): # not payable
  return grapesToBuildWinery

def getMyWine(): # not payable
  return myWine[caller]

def marketGrapes(): # not payable
  return marketGrapes

def landMultiplier(address _param1): # not payable
  return myLandMultiplier[_param1]

def getMyVines(): # not payable
  return vineyardVines[caller]

def wineProductionRate(address _param1): # not payable
  return wineProductionRate[_param1]

def wineInCellar(address _param1): # not payable
  return myWine[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def seedMarket(uint256 eggs) payable: 
  require not marketGrapes
  initialized = 1
  marketGrapes = eggs

def transferWalletOwnership(address newOwner): # not payable
  require ceoAddress == caller
  require newOwner
  ceoWalletAddress = newOwner

def devFee(uint256 amount): # not payable
  if not amount:
      return 0
  require 3 * amount / amount == 3
  return (3 * amount / 100)

def getFreeVines(): # not payable
  require initialized
  require not vineyardVines[caller]
  lastHarvest[caller] = block.timestamp
  vineyardVines[caller] = 300
  wineProductionRate[caller] = 1
  myLandMultiplier[caller] = 1
  totalVineCapacity[caller] = 1000

def addFreeVineyard(address adr): # not payable
  require initialized
  require ceoAddress == caller
  require not vineyardVines[address(adr)]
  lastHarvest[address(adr)] = block.timestamp
  vineyardVines[address(adr)] = 300
  wineProductionRate[address(adr)] = 1
  myLandMultiplier[address(adr)] = 1
  totalVineCapacity[address(adr)] = 1000

def getMyGrapes(): # not payable
  require lastHarvest[caller] <= block.timestamp
  require 1 <= myLandMultiplier[caller]
  require (myLandMultiplier[caller] - 1 / 5) + 1 >= 1
  if not vineyardVines[caller]:
      if not block.timestamp - lastHarvest[caller]:
          if purchasedGrapes[caller] >= purchasedGrapes[caller]:
              return purchasedGrapes[caller]
      else:
          if not 0 / block.timestamp - lastHarvest[caller]:
              if purchasedGrapes[caller] >= purchasedGrapes[caller]:
                  return purchasedGrapes[caller]
  else:
      if vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / vineyardVines[caller] == (myLandMultiplier[caller] - 1 / 5) + 1:
          if not block.timestamp - lastHarvest[caller]:
              if purchasedGrapes[caller] >= purchasedGrapes[caller]:
                  return purchasedGrapes[caller]
          else:
              if (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / block.timestamp - lastHarvest[caller] == vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]):
                  if (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= purchasedGrapes[caller]:
                      return ((block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller])
  revert

def getGrapesSinceLastHarvest(address adr): # not payable
  require lastHarvest[address(adr)] <= block.timestamp
  require 1 <= myLandMultiplier[address(adr)]
  require (myLandMultiplier[address(adr)] - 1 / 5) + 1 >= 1
  if not vineyardVines[address(adr)]:
      if not block.timestamp - lastHarvest[address(adr)]:
          return 0
      if not 0 / block.timestamp - lastHarvest[address(adr)]:
          return 0
  else:
      if vineyardVines[address(adr)] + (myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]) / vineyardVines[address(adr)] == (myLandMultiplier[address(adr)] - 1 / 5) + 1:
          if not block.timestamp - lastHarvest[address(adr)]:
              return 0
          if (block.timestamp * vineyardVines[address(adr)]) - (lastHarvest[address(adr)] * vineyardVines[address(adr)]) + (block.timestamp * myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]) - (lastHarvest[address(adr)] * myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]) / block.timestamp - lastHarvest[address(adr)] == vineyardVines[address(adr)] + (myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]):
              return ((block.timestamp * vineyardVines[address(adr)]) - (lastHarvest[address(adr)] * vineyardVines[address(adr)]) + (block.timestamp * myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]) - (lastHarvest[address(adr)] * myLandMultiplier[address(adr)] - 1 / 5 * vineyardVines[address(adr)]))
  revert

def setLandProductionMultiplier(address adr): # not payable
  require ext_code.size(stor13)
  call stor13.addressToNumVillages(address ) with:
       gas gas_remaining - 710 wei
      args adr
  require ext_call.success
  require ext_code.size(stor13)
  call stor13.addressToNumTowns(address ) with:
       gas gas_remaining - 710 wei
      args adr
  require ext_call.success
  if not ext_call.return_data[0]:
      require ext_code.size(stor13)
      call stor13.addressToNumCities(address ) with:
           gas gas_remaining - 710 wei
          args adr
      require ext_call.success
      if not ext_call.return_data[0]:
          require ext_call.return_data[0] >= ext_call.return_data[0]
          require ext_call.return_data[0] + 1 >= 1
          myLandMultiplier[address(adr)] = ext_call.return_data[0] + 1
          if not ext_call.return_data[0] + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (1000 * ext_call.return_data[0]) + 1000 / ext_call.return_data[0] + 1 == 1000
              totalVineCapacity[address(adr)] = (1000 * ext_call.return_data[0]) + 1000
      else:
          require 9 * ext_call.return_data[0] / ext_call.return_data[0] == 9
          require 9 * ext_call.return_data[0] >= 0
          require 10 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (10 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (10 * ext_call.return_data[0]) + 1
          if not (10 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (10000 * ext_call.return_data[0]) + 1000 / (10 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (10000 * ext_call.return_data[0]) + 1000
  else:
      require 3 * ext_call.return_data[0] / ext_call.return_data[0] == 3
      require ext_code.size(stor13)
      call stor13.addressToNumCities(address ) with:
           gas gas_remaining - 710 wei
          args adr
      require ext_call.success
      if not ext_call.return_data[0]:
          require 3 * ext_call.return_data[0] >= 3 * ext_call.return_data[0]
          require 4 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (4 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (4 * ext_call.return_data[0]) + 1
          if not (4 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (4000 * ext_call.return_data[0]) + 1000 / (4 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (4000 * ext_call.return_data[0]) + 1000
      else:
          require 9 * ext_call.return_data[0] / ext_call.return_data[0] == 9
          require 12 * ext_call.return_data[0] >= 3 * ext_call.return_data[0]
          require 13 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (13 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (13 * ext_call.return_data[0]) + 1
          if not (13 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (13000 * ext_call.return_data[0]) + 1000 / (13 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (13000 * ext_call.return_data[0]) + 1000

def setLandProductionMultiplierCCUser(bytes32 user, address adr): # not payable
  require ceoAddress == caller
  require ext_code.size(stor13)
  call stor13.userToNumVillages(bytes32 ) with:
       gas gas_remaining - 710 wei
      args user
  require ext_call.success
  require ext_code.size(stor13)
  call stor13.userToNumTowns(bytes32 ) with:
       gas gas_remaining - 710 wei
      args user
  require ext_call.success
  if not ext_call.return_data[0]:
      require ext_code.size(stor13)
      call stor13.userToNumCities(bytes32 ) with:
           gas gas_remaining - 710 wei
          args user
      require ext_call.success
      if not ext_call.return_data[0]:
          require ext_call.return_data[0] >= ext_call.return_data[0]
          require ext_call.return_data[0] + 1 >= 1
          myLandMultiplier[address(adr)] = ext_call.return_data[0] + 1
          if not ext_call.return_data[0] + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (1000 * ext_call.return_data[0]) + 1000 / ext_call.return_data[0] + 1 == 1000
              totalVineCapacity[address(adr)] = (1000 * ext_call.return_data[0]) + 1000
      else:
          require 9 * ext_call.return_data[0] / ext_call.return_data[0] == 9
          require 9 * ext_call.return_data[0] >= 0
          require 10 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (10 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (10 * ext_call.return_data[0]) + 1
          if not (10 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (10000 * ext_call.return_data[0]) + 1000 / (10 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (10000 * ext_call.return_data[0]) + 1000
  else:
      require 3 * ext_call.return_data[0] / ext_call.return_data[0] == 3
      require ext_code.size(stor13)
      call stor13.userToNumCities(bytes32 ) with:
           gas gas_remaining - 710 wei
          args user
      require ext_call.success
      if not ext_call.return_data[0]:
          require 3 * ext_call.return_data[0] >= 3 * ext_call.return_data[0]
          require 4 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (4 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (4 * ext_call.return_data[0]) + 1
          if not (4 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (4000 * ext_call.return_data[0]) + 1000 / (4 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (4000 * ext_call.return_data[0]) + 1000
      else:
          require 9 * ext_call.return_data[0] / ext_call.return_data[0] == 9
          require 12 * ext_call.return_data[0] >= 3 * ext_call.return_data[0]
          require 13 * ext_call.return_data[0] >= ext_call.return_data[0]
          require (13 * ext_call.return_data[0]) + 1 >= 1
          myLandMultiplier[address(adr)] = (13 * ext_call.return_data[0]) + 1
          if not (13 * ext_call.return_data[0]) + 1:
              totalVineCapacity[address(adr)] = 0
          else:
              require (13000 * ext_call.return_data[0]) + 1000 / (13 * ext_call.return_data[0]) + 1 == 1000
              totalVineCapacity[address(adr)] = (13000 * ext_call.return_data[0]) + 1000

def calculateTrade(uint256 rt, uint256 rs, uint256 bs): # not payable
  if not bs:
      if not rs:
          if not rt:
              if rt:
                  if (0 / rt) + 5000 >= 0 / rt:
                      if (0 / rt) + 5000:
                          return (0 / (0 / rt) + 5000)
          else:
              if 5000 * rt / rt == 5000:
                  if 5000 * rt >= 0:
                      if rt:
                          if (5000 * rt / rt) + 5000 >= 5000 * rt / rt:
                              if (5000 * rt / rt) + 5000:
                                  return (0 / (5000 * rt / rt) + 5000)
      else:
          if 10000 * rs / rs == 10000:
              if not rt:
                  if 10000 * rs >= 10000 * rs:
                      if rt:
                          if (10000 * rs / rt) + 5000 >= 10000 * rs / rt:
                              if (10000 * rs / rt) + 5000:
                                  return (0 / (10000 * rs / rt) + 5000)
              else:
                  if 5000 * rt / rt == 5000:
                      if (5000 * rt) + (10000 * rs) >= 10000 * rs:
                          if rt:
                              if ((5000 * rt) + (10000 * rs) / rt) + 5000 >= (5000 * rt) + (10000 * rs) / rt:
                                  if ((5000 * rt) + (10000 * rs) / rt) + 5000:
                                      return (0 / ((5000 * rt) + (10000 * rs) / rt) + 5000)
  else:
      if 10000 * bs / bs == 10000:
          if not rs:
              if not rt:
                  if rt:
                      if (0 / rt) + 5000 >= 0 / rt:
                          if (0 / rt) + 5000:
                              return (10000 * bs / (0 / rt) + 5000)
              else:
                  if 5000 * rt / rt == 5000:
                      if 5000 * rt >= 0:
                          if rt:
                              if (5000 * rt / rt) + 5000 >= 5000 * rt / rt:
                                  if (5000 * rt / rt) + 5000:
                                      return (10000 * bs / (5000 * rt / rt) + 5000)
          else:
              if 10000 * rs / rs == 10000:
                  if not rt:
                      if 10000 * rs >= 10000 * rs:
                          if rt:
                              if (10000 * rs / rt) + 5000 >= 10000 * rs / rt:
                                  if (10000 * rs / rt) + 5000:
                                      return (10000 * bs / (10000 * rs / rt) + 5000)
                  else:
                      if 5000 * rt / rt == 5000:
                          if (5000 * rt) + (10000 * rs) >= 10000 * rs:
                              if rt:
                                  if ((5000 * rt) + (10000 * rs) / rt) + 5000 >= (5000 * rt) + (10000 * rs) / rt:
                                      if ((5000 * rt) + (10000 * rs) / rt) + 5000:
                                          return (10000 * bs / ((5000 * rt) + (10000 * rs) / rt) + 5000)
  revert

def calculateGrapeBuy(uint256 eth, uint256 contractBalance): # not payable
  if not marketGrapes:
      if not contractBalance:
          if not eth:
              if eth:
                  if (0 / eth) + 5000 >= 0 / eth:
                      if (0 / eth) + 5000:
                          return (0 / (0 / eth) + 5000)
          else:
              if 5000 * eth / eth == 5000:
                  if 5000 * eth >= 0:
                      if eth:
                          if (5000 * eth / eth) + 5000 >= 5000 * eth / eth:
                              if (5000 * eth / eth) + 5000:
                                  return (0 / (5000 * eth / eth) + 5000)
      else:
          if 10000 * contractBalance / contractBalance == 10000:
              if not eth:
                  if 10000 * contractBalance >= 10000 * contractBalance:
                      if eth:
                          if (10000 * contractBalance / eth) + 5000 >= 10000 * contractBalance / eth:
                              if (10000 * contractBalance / eth) + 5000:
                                  return (0 / (10000 * contractBalance / eth) + 5000)
              else:
                  if 5000 * eth / eth == 5000:
                      if (5000 * eth) + (10000 * contractBalance) >= 10000 * contractBalance:
                          if eth:
                              if ((5000 * eth) + (10000 * contractBalance) / eth) + 5000 >= (5000 * eth) + (10000 * contractBalance) / eth:
                                  if ((5000 * eth) + (10000 * contractBalance) / eth) + 5000:
                                      return (0 / ((5000 * eth) + (10000 * contractBalance) / eth) + 5000)
  else:
      if 10000 * marketGrapes / marketGrapes == 10000:
          if not contractBalance:
              if not eth:
                  if eth:
                      if (0 / eth) + 5000 >= 0 / eth:
                          if (0 / eth) + 5000:
                              return (10000 * marketGrapes / (0 / eth) + 5000)
              else:
                  if 5000 * eth / eth == 5000:
                      if 5000 * eth >= 0:
                          if eth:
                              if (5000 * eth / eth) + 5000 >= 5000 * eth / eth:
                                  if (5000 * eth / eth) + 5000:
                                      return (10000 * marketGrapes / (5000 * eth / eth) + 5000)
          else:
              if 10000 * contractBalance / contractBalance == 10000:
                  if not eth:
                      if 10000 * contractBalance >= 10000 * contractBalance:
                          if eth:
                              if (10000 * contractBalance / eth) + 5000 >= 10000 * contractBalance / eth:
                                  if (10000 * contractBalance / eth) + 5000:
                                      return (10000 * marketGrapes / (10000 * contractBalance / eth) + 5000)
                  else:
                      if 5000 * eth / eth == 5000:
                          if (5000 * eth) + (10000 * contractBalance) >= 10000 * contractBalance:
                              if eth:
                                  if ((5000 * eth) + (10000 * contractBalance) / eth) + 5000 >= (5000 * eth) + (10000 * contractBalance) / eth:
                                      if ((5000 * eth) + (10000 * contractBalance) / eth) + 5000:
                                          return (10000 * marketGrapes / ((5000 * eth) + (10000 * contractBalance) / eth) + 5000)
  revert

def calculateGrapeBuySimple(uint256 eth): # not payable
  if not marketGrapes:
      if not eth.balance(this.address):
          if not eth:
              if eth:
                  if (0 / eth) + 5000 >= 0 / eth:
                      if (0 / eth) + 5000:
                          return (0 / (0 / eth) + 5000)
          else:
              if 5000 * eth / eth == 5000:
                  if 5000 * eth >= 0:
                      if eth:
                          if (5000 * eth / eth) + 5000 >= 5000 * eth / eth:
                              if (5000 * eth / eth) + 5000:
                                  return (0 / (5000 * eth / eth) + 5000)
      else:
          if 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000:
              if not eth:
                  if 10000 * eth.balance(this.address) >= 10000 * eth.balance(this.address):
                      if eth:
                          if (10000 * eth.balance(this.address) / eth) + 5000 >= 10000 * eth.balance(this.address) / eth:
                              if (10000 * eth.balance(this.address) / eth) + 5000:
                                  return (0 / (10000 * eth.balance(this.address) / eth) + 5000)
              else:
                  if 5000 * eth / eth == 5000:
                      if (5000 * eth) + (10000 * eth.balance(this.address)) >= 10000 * eth.balance(this.address):
                          if eth:
                              if ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000 >= (5000 * eth) + (10000 * eth.balance(this.address)) / eth:
                                  if ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000:
                                      return (0 / ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000)
  else:
      if 10000 * marketGrapes / marketGrapes == 10000:
          if not eth.balance(this.address):
              if not eth:
                  if eth:
                      if (0 / eth) + 5000 >= 0 / eth:
                          if (0 / eth) + 5000:
                              return (10000 * marketGrapes / (0 / eth) + 5000)
              else:
                  if 5000 * eth / eth == 5000:
                      if 5000 * eth >= 0:
                          if eth:
                              if (5000 * eth / eth) + 5000 >= 5000 * eth / eth:
                                  if (5000 * eth / eth) + 5000:
                                      return (10000 * marketGrapes / (5000 * eth / eth) + 5000)
          else:
              if 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000:
                  if not eth:
                      if 10000 * eth.balance(this.address) >= 10000 * eth.balance(this.address):
                          if eth:
                              if (10000 * eth.balance(this.address) / eth) + 5000 >= 10000 * eth.balance(this.address) / eth:
                                  if (10000 * eth.balance(this.address) / eth) + 5000:
                                      return (10000 * marketGrapes / (10000 * eth.balance(this.address) / eth) + 5000)
                  else:
                      if 5000 * eth / eth == 5000:
                          if (5000 * eth) + (10000 * eth.balance(this.address)) >= 10000 * eth.balance(this.address):
                              if eth:
                                  if ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000 >= (5000 * eth) + (10000 * eth.balance(this.address)) / eth:
                                      if ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000:
                                          return (10000 * marketGrapes / ((5000 * eth) + (10000 * eth.balance(this.address)) / eth) + 5000)
  revert

def calculateGrapeSell(uint256 grapes): # not payable
  if not eth.balance(this.address):
      if not marketGrapes:
          if not grapes:
              if grapes:
                  if (0 / grapes) + 5000 >= 0 / grapes:
                      if (0 / grapes) + 5000:
                          return (0 / (0 / grapes) + 5000)
          else:
              if 5000 * grapes / grapes == 5000:
                  if 5000 * grapes >= 0:
                      if grapes:
                          if (5000 * grapes / grapes) + 5000 >= 5000 * grapes / grapes:
                              if (5000 * grapes / grapes) + 5000:
                                  return (0 / (5000 * grapes / grapes) + 5000)
      else:
          if 10000 * marketGrapes / marketGrapes == 10000:
              if not grapes:
                  if 10000 * marketGrapes >= 10000 * marketGrapes:
                      if grapes:
                          if (10000 * marketGrapes / grapes) + 5000 >= 10000 * marketGrapes / grapes:
                              if (10000 * marketGrapes / grapes) + 5000:
                                  return (0 / (10000 * marketGrapes / grapes) + 5000)
              else:
                  if 5000 * grapes / grapes == 5000:
                      if (5000 * grapes) + (10000 * marketGrapes) >= 10000 * marketGrapes:
                          if grapes:
                              if ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000 >= (5000 * grapes) + (10000 * marketGrapes) / grapes:
                                  if ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000:
                                      return (0 / ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000)
  else:
      if 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000:
          if not marketGrapes:
              if not grapes:
                  if grapes:
                      if (0 / grapes) + 5000 >= 0 / grapes:
                          if (0 / grapes) + 5000:
                              return (10000 * eth.balance(this.address) / (0 / grapes) + 5000)
              else:
                  if 5000 * grapes / grapes == 5000:
                      if 5000 * grapes >= 0:
                          if grapes:
                              if (5000 * grapes / grapes) + 5000 >= 5000 * grapes / grapes:
                                  if (5000 * grapes / grapes) + 5000:
                                      return (10000 * eth.balance(this.address) / (5000 * grapes / grapes) + 5000)
          else:
              if 10000 * marketGrapes / marketGrapes == 10000:
                  if not grapes:
                      if 10000 * marketGrapes >= 10000 * marketGrapes:
                          if grapes:
                              if (10000 * marketGrapes / grapes) + 5000 >= 10000 * marketGrapes / grapes:
                                  if (10000 * marketGrapes / grapes) + 5000:
                                      return (10000 * eth.balance(this.address) / (10000 * marketGrapes / grapes) + 5000)
                  else:
                      if 5000 * grapes / grapes == 5000:
                          if (5000 * grapes) + (10000 * marketGrapes) >= 10000 * marketGrapes:
                              if grapes:
                                  if ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000 >= (5000 * grapes) + (10000 * marketGrapes) / grapes:
                                      if ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000:
                                          return (10000 * eth.balance(this.address) / ((5000 * grapes) + (10000 * marketGrapes) / grapes) + 5000)
  revert

def buildWinery(): # not payable
  require initialized
  require wineProductionRate[caller] <= myLandMultiplier[caller]
  require lastHarvest[caller] <= block.timestamp
  require 1 <= myLandMultiplier[caller]
  require (myLandMultiplier[caller] - 1 / 5) + 1 >= 1
  if not vineyardVines[caller]:
      if block.timestamp - lastHarvest[caller]:
          require not 0 / block.timestamp - lastHarvest[caller]
      require purchasedGrapes[caller] >= purchasedGrapes[caller]
      require purchasedGrapes[caller] >= grapesToBuildWinery
      require grapesToBuildWinery <= purchasedGrapes[caller]
      purchasedGrapes[caller] -= grapesToBuildWinery
  else:
      require vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / vineyardVines[caller] == (myLandMultiplier[caller] - 1 / 5) + 1
      if not block.timestamp - lastHarvest[caller]:
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          require purchasedGrapes[caller] >= grapesToBuildWinery
          require grapesToBuildWinery <= purchasedGrapes[caller]
          purchasedGrapes[caller] -= grapesToBuildWinery
      else:
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / block.timestamp - lastHarvest[caller] == vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= purchasedGrapes[caller]
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= grapesToBuildWinery
          require grapesToBuildWinery <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - grapesToBuildWinery
  lastHarvest[caller] = block.timestamp
  wineProductionRate[caller]++
  require grapesToBuildWinery + (6 * 10^6 * 24 * 3600) >= grapesToBuildWinery
  grapesToBuildWinery += 6 * 10^6 * 24 * 3600
  require 1000 <= vineyardVines[caller]
  vineyardVines[caller] -= 1000

def harvest(address _gauge): # not payable
  require initialized
  if not referrals[caller]:
      if referrals[caller] != caller:
          referrals[caller] = _gauge
  require lastHarvest[caller] <= block.timestamp
  require 1 <= myLandMultiplier[caller]
  require (myLandMultiplier[caller] - 1 / 5) + 1 >= 1
  if not vineyardVines[caller]:
      if block.timestamp - lastHarvest[caller]:
          require not 0 / block.timestamp - lastHarvest[caller]
      require purchasedGrapes[caller] >= purchasedGrapes[caller]
      require (purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] >= vineyardVines[caller]
      vineyardVines[caller] += purchasedGrapes[caller] / 24 * 3600
      if (purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] > totalVineCapacity[caller]:
          vineyardVines[caller] = totalVineCapacity[caller]
      purchasedGrapes[caller] = 0
      lastHarvest[caller] = block.timestamp
      require (purchasedGrapes[caller] / 5) + purchasedGrapes[stor5[caller]] >= purchasedGrapes[stor5[caller]]
      purchasedGrapes[stor5[caller]] += purchasedGrapes[caller] / 5
  else:
      require vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / vineyardVines[caller] == (myLandMultiplier[caller] - 1 / 5) + 1
      if not block.timestamp - lastHarvest[caller]:
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          require (purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] >= vineyardVines[caller]
          vineyardVines[caller] += purchasedGrapes[caller] / 24 * 3600
          if (purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] > totalVineCapacity[caller]:
              vineyardVines[caller] = totalVineCapacity[caller]
          purchasedGrapes[caller] = 0
          lastHarvest[caller] = block.timestamp
          require (purchasedGrapes[caller] / 5) + purchasedGrapes[stor5[caller]] >= purchasedGrapes[stor5[caller]]
          purchasedGrapes[stor5[caller]] += purchasedGrapes[caller] / 5
      else:
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / block.timestamp - lastHarvest[caller] == vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= purchasedGrapes[caller]
          require ((block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] >= vineyardVines[caller]
          vineyardVines[caller] += (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] / 24 * 3600
          if ((block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] / 24 * 3600) + vineyardVines[caller] > totalVineCapacity[caller]:
              vineyardVines[caller] = totalVineCapacity[caller]
          purchasedGrapes[caller] = 0
          lastHarvest[caller] = block.timestamp
          require ((block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] / 5) + purchasedGrapes[stor5[caller]] >= purchasedGrapes[stor5[caller]]
          purchasedGrapes[stor5[caller]] += (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] / 5

def produceWine(): # not payable
  require initialized
  require lastHarvest[caller] <= block.timestamp
  require 1 <= myLandMultiplier[caller]
  require (myLandMultiplier[caller] - 1 / 5) + 1 >= 1
  if not vineyardVines[caller]:
      if block.timestamp - lastHarvest[caller]:
          require not 0 / block.timestamp - lastHarvest[caller]
      require purchasedGrapes[caller] >= purchasedGrapes[caller]
      if not purchasedGrapes[caller]:
          require grapesToProduceBottle
          purchasedGrapes[caller] = 0
          lastHarvest[caller] = block.timestamp
          require 240 * 24 * 3600 * 0 / grapesToProduceBottle / 240 * 24 * 3600 == 0 / grapesToProduceBottle
          require grapesToProduceBottle + (240 * 24 * 3600 * 0 / grapesToProduceBottle) >= 240 * 24 * 3600 * 0 / grapesToProduceBottle
          grapesToProduceBottle += 240 * 24 * 3600 * 0 / grapesToProduceBottle
          require (0 / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
          myWine[caller] += 0 / grapesToProduceBottle
      else:
          require wineProductionRate[caller] * purchasedGrapes[caller] / purchasedGrapes[caller] == wineProductionRate[caller]
          require grapesToProduceBottle
          purchasedGrapes[caller] = 0
          lastHarvest[caller] = block.timestamp
          require 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle / 240 * 24 * 3600 == wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
          require grapesToProduceBottle + (240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle) >= 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
          grapesToProduceBottle += 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
          require (wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
          myWine[caller] += wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
  else:
      require vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / vineyardVines[caller] == (myLandMultiplier[caller] - 1 / 5) + 1
      if not block.timestamp - lastHarvest[caller]:
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          if not purchasedGrapes[caller]:
              require grapesToProduceBottle
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require 240 * 24 * 3600 * 0 / grapesToProduceBottle / 240 * 24 * 3600 == 0 / grapesToProduceBottle
              require grapesToProduceBottle + (240 * 24 * 3600 * 0 / grapesToProduceBottle) >= 240 * 24 * 3600 * 0 / grapesToProduceBottle
              grapesToProduceBottle += 240 * 24 * 3600 * 0 / grapesToProduceBottle
              require (0 / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
              myWine[caller] += 0 / grapesToProduceBottle
          else:
              require wineProductionRate[caller] * purchasedGrapes[caller] / purchasedGrapes[caller] == wineProductionRate[caller]
              require grapesToProduceBottle
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle / 240 * 24 * 3600 == wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
              require grapesToProduceBottle + (240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle) >= 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
              grapesToProduceBottle += 240 * 24 * 3600 * wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
              require (wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
              myWine[caller] += wineProductionRate[caller] * purchasedGrapes[caller] / grapesToProduceBottle
      else:
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / block.timestamp - lastHarvest[caller] == vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= purchasedGrapes[caller]
          if not (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]:
              require grapesToProduceBottle
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require 240 * 24 * 3600 * 0 / grapesToProduceBottle / 240 * 24 * 3600 == 0 / grapesToProduceBottle
              require grapesToProduceBottle + (240 * 24 * 3600 * 0 / grapesToProduceBottle) >= 240 * 24 * 3600 * 0 / grapesToProduceBottle
              grapesToProduceBottle += 240 * 24 * 3600 * 0 / grapesToProduceBottle
              require (0 / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
              myWine[caller] += 0 / grapesToProduceBottle
          else:
              require (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] == wineProductionRate[caller]
              require grapesToProduceBottle
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require 240 * 24 * 3600 * (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle / 240 * 24 * 3600 == (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle
              require grapesToProduceBottle + (240 * 24 * 3600 * (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle) >= 240 * 24 * 3600 * (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle
              grapesToProduceBottle += 240 * 24 * 3600 * (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle
              require ((block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle) + myWine[caller] >= myWine[caller]
              myWine[caller] += (block.timestamp * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * vineyardVines[caller] * wineProductionRate[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller] * wineProductionRate[caller]) + (purchasedGrapes[caller] * wineProductionRate[caller]) / grapesToProduceBottle

def buyGrapes() payable: 
  require initialized
  require call.value <= eth.balance(this.address)
  require call.value <= eth.balance(this.address) - call.value
  if not marketGrapes:
      if not eth.balance(this.address) - call.value:
          if not call.value:
              require call.value
              require (0 / call.value) + 5000 >= 0 / call.value
              require (0 / call.value) + 5000
              if not 0 / (0 / call.value) + 5000:
                  require 0 <= 0 / (0 / call.value) + 5000
                  require 0 / (0 / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 0 / (0 / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (0 / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 0 / (0 / call.value) + 5000
              else:
                  require 3 * 0 / (0 / call.value) + 5000 / 0 / (0 / call.value) + 5000 == 3
                  require 3 * 0 / (0 / call.value) + 5000 / 100 <= 0 / (0 / call.value) + 5000
                  require (0 / (0 / call.value) + 5000) - (3 * 0 / (0 / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (0 / (0 / call.value) + 5000) + (3 * 0 / (0 / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (0 / call.value) + 5000) - (3 * 0 / (0 / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (0 / (0 / call.value) + 5000) - (3 * 0 / (0 / call.value) + 5000 / 100) + purchasedGrapes[caller]
          else:
              require 5000 * call.value / call.value == 5000
              require 5000 * call.value >= 0
              require call.value
              require (5000 * call.value / call.value) + 5000 >= 5000 * call.value / call.value
              require (5000 * call.value / call.value) + 5000
              if not 0 / (5000 * call.value / call.value) + 5000:
                  require 0 <= 0 / (5000 * call.value / call.value) + 5000
                  require 0 / (5000 * call.value / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 0 / (5000 * call.value / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (5000 * call.value / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 0 / (5000 * call.value / call.value) + 5000
              else:
                  require 3 * 0 / (5000 * call.value / call.value) + 5000 / 0 / (5000 * call.value / call.value) + 5000 == 3
                  require 3 * 0 / (5000 * call.value / call.value) + 5000 / 100 <= 0 / (5000 * call.value / call.value) + 5000
                  require (0 / (5000 * call.value / call.value) + 5000) - (3 * 0 / (5000 * call.value / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (0 / (5000 * call.value / call.value) + 5000) + (3 * 0 / (5000 * call.value / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / (5000 * call.value / call.value) + 5000) - (3 * 0 / (5000 * call.value / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (0 / (5000 * call.value / call.value) + 5000) - (3 * 0 / (5000 * call.value / call.value) + 5000 / 100) + purchasedGrapes[caller]
      else:
          require (10000 * eth.balance(this.address)) - (10000 * call.value) / eth.balance(this.address) - call.value == 10000
          if not call.value:
              require call.value
              require ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 >= (10000 * eth.balance(this.address)) - (10000 * call.value) / call.value
              require ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
              if not 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000:
                  require 0 <= 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  require 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
              else:
                  require 3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 == 3
                  require 3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100 <= 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  require (0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) + (3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 0 / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) + purchasedGrapes[caller]
          else:
              require 5000 * call.value / call.value == 5000
              require -5000 * call.value >= -10000 * call.value
              require call.value
              require ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 >= (-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value
              require ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
              if not 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000:
                  require 0 <= 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  require 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
              else:
                  require 3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 == 3
                  require 3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100 <= 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  require (0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) + (3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 0 / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) + purchasedGrapes[caller]
  else:
      require 10000 * marketGrapes / marketGrapes == 10000
      if not eth.balance(this.address) - call.value:
          if not call.value:
              require call.value
              require (0 / call.value) + 5000 >= 0 / call.value
              require (0 / call.value) + 5000
              if not 10000 * marketGrapes / (0 / call.value) + 5000:
                  require 0 <= 10000 * marketGrapes / (0 / call.value) + 5000
                  require 10000 * marketGrapes / (0 / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 10000 * marketGrapes / (0 / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / (0 / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 10000 * marketGrapes / (0 / call.value) + 5000
              else:
                  require 3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 10000 * marketGrapes / (0 / call.value) + 5000 == 3
                  require 3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 100 <= 10000 * marketGrapes / (0 / call.value) + 5000
                  require (10000 * marketGrapes / (0 / call.value) + 5000) - (3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (10000 * marketGrapes / (0 / call.value) + 5000) + (3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / (0 / call.value) + 5000) - (3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (10000 * marketGrapes / (0 / call.value) + 5000) - (3 * 10000 * marketGrapes / (0 / call.value) + 5000 / 100) + purchasedGrapes[caller]
          else:
              require 5000 * call.value / call.value == 5000
              require 5000 * call.value >= 0
              require call.value
              require (5000 * call.value / call.value) + 5000 >= 5000 * call.value / call.value
              require (5000 * call.value / call.value) + 5000
              if not 10000 * marketGrapes / (5000 * call.value / call.value) + 5000:
                  require 0 <= 10000 * marketGrapes / (5000 * call.value / call.value) + 5000
                  require 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 10000 * marketGrapes / (5000 * call.value / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / (5000 * call.value / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 10000 * marketGrapes / (5000 * call.value / call.value) + 5000
              else:
                  require 3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 == 3
                  require 3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 100 <= 10000 * marketGrapes / (5000 * call.value / call.value) + 5000
                  require (10000 * marketGrapes / (5000 * call.value / call.value) + 5000) - (3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (10000 * marketGrapes / (5000 * call.value / call.value) + 5000) + (3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / (5000 * call.value / call.value) + 5000) - (3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (10000 * marketGrapes / (5000 * call.value / call.value) + 5000) - (3 * 10000 * marketGrapes / (5000 * call.value / call.value) + 5000 / 100) + purchasedGrapes[caller]
      else:
          require (10000 * eth.balance(this.address)) - (10000 * call.value) / eth.balance(this.address) - call.value == 10000
          if not call.value:
              require call.value
              require ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 >= (10000 * eth.balance(this.address)) - (10000 * call.value) / call.value
              require ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
              if not 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000:
                  require 0 <= 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  require 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
              else:
                  require 3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 == 3
                  require 3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100 <= 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000
                  require (10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) + (3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((10000 * eth.balance(this.address)) - (10000 * call.value) / call.value) + 5000 / 100) + purchasedGrapes[caller]
          else:
              require 5000 * call.value / call.value == 5000
              require -5000 * call.value >= -10000 * call.value
              require call.value
              require ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 >= (-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value
              require ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
              if not 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000:
                  require 0 <= 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  require 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 <= marketGrapes
                  marketGrapes -= 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] += 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
              else:
                  require 3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 == 3
                  require 3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100 <= 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000
                  require (10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) <= marketGrapes
                  marketGrapes = marketGrapes - (10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) + (3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100)
                  if not call.value:
                      call ceoWalletAddress with:
                           gas 2300 wei
                  else:
                      require 3 * call.value / call.value == 3
                      call ceoWalletAddress with:
                         value 3 * call.value / 100 wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require (10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) + purchasedGrapes[caller] >= purchasedGrapes[caller]
                  purchasedGrapes[caller] = (10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000) - (3 * 10000 * marketGrapes / ((-5000 * call.value) + (10000 * eth.balance(this.address)) / call.value) + 5000 / 100) + purchasedGrapes[caller]

def sellGrapes(): # not payable
  require initialized
  require lastHarvest[caller] <= block.timestamp
  require 1 <= myLandMultiplier[caller]
  require (myLandMultiplier[caller] - 1 / 5) + 1 >= 1
  if vineyardVines[caller]:
      require vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / vineyardVines[caller] == (myLandMultiplier[caller] - 1 / 5) + 1
      if block.timestamp - lastHarvest[caller]:
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) / block.timestamp - lastHarvest[caller] == vineyardVines[caller] + (myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] >= purchasedGrapes[caller]
          if (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] <= marketGrapes:
              if eth.balance(this.address):
                  require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
                  if marketGrapes:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]:
                          require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] == 5000
                          require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          if 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                              require 3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                          else:
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 10000 * marketGrapes >= 10000 * marketGrapes
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              stop
                          require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                          lastHarvest[caller] = block.timestamp
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      if not (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]:
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= 0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] == 5000
                      require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) >= 0
                      require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                      if not 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                          lastHarvest[caller] = block.timestamp
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require 3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                      lastHarvest[caller] = block.timestamp
                      require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  if not marketGrapes:
                      if not (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]:
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= 0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          if not 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                 value 3 * 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 0 / (0 / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] == 5000
                          require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) >= 0
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          if not 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                              lastHarvest[caller] = block.timestamp
                              require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                              call ceoWalletAddress with:
                                 value 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if not (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      require (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      require (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                      if not 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                          lastHarvest[caller] = block.timestamp
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                          lastHarvest[caller] = block.timestamp
                          require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                          call ceoWalletAddress with:
                             value 3 * 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 0 / (10000 * marketGrapes / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] == 5000
                  require (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                  require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                  require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 >= (5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                  require ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                  if not 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000:
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                      lastHarvest[caller] = block.timestamp
                      require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                      call caller with:
                         value 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 == 3
                  purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (block.timestamp * vineyardVines[caller]) + (lastHarvest[caller] * vineyardVines[caller]) - (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller])
                  lastHarvest[caller] = block.timestamp
                  require (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes >= marketGrapes
                  marketGrapes = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] + marketGrapes
                  call ceoWalletAddress with:
                     value 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require 3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100 <= 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000
                  call caller with:
                     value (0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000) - (3 * 0 / ((5000 * block.timestamp * vineyardVines[caller]) - (5000 * lastHarvest[caller] * vineyardVines[caller]) + (5000 * block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (5000 * lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]) + 5000 / 100) wei
                       gas 2300 * is_zero(value) wei
          else:
              if eth.balance(this.address):
                  require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000:
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 == 3
                      require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if marketGrapes:
                          require 5000 * marketGrapes / marketGrapes == 5000
                          require 15000 * marketGrapes >= 10000 * marketGrapes
                          require marketGrapes
                          require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                          require (15000 * marketGrapes / marketGrapes) + 5000
                          if 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000:
                              require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                              require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                              purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                              lastHarvest[caller] = block.timestamp
                              require 2 * marketGrapes >= marketGrapes
                              bool(stor6.field_0) = 0
                              uint255(stor6.field_1) = uint255(stor6.field_0)
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000:
                          require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
              else:
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 0 / (0 / marketGrapes) + 5000:
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value 0 / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 0 / (0 / marketGrapes) + 5000 == 3
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (0 / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 100 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value (0 / (0 / marketGrapes) + 5000) - (3 * 0 / (0 / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if marketGrapes:
                      require 5000 * marketGrapes / marketGrapes == 5000
                      require 15000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000
                      if 0 / (15000 * marketGrapes / marketGrapes) + 5000:
                          require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 0 / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 0 / (15000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 0 / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                          purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 0 / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 0 / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                      require marketGrapes <= (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller]
                      purchasedGrapes[caller] = (block.timestamp * vineyardVines[caller]) - (lastHarvest[caller] * vineyardVines[caller]) + (block.timestamp * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) - (lastHarvest[caller] * myLandMultiplier[caller] - 1 / 5 * vineyardVines[caller]) + purchasedGrapes[caller] - marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                         value 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value (0 / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
              require ext_call.success
      else:
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          if purchasedGrapes[caller] <= marketGrapes:
              if not eth.balance(this.address):
                  if not marketGrapes:
                      if not purchasedGrapes[caller]:
                          require purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000
                          if not 0 / (0 / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (0 / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 0 / (0 / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (0 / purchasedGrapes[caller]) + 5000) - (3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require 5000 * purchasedGrapes[caller] >= 0
                          require purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          if not 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if not purchasedGrapes[caller]:
                          require 10000 * marketGrapes >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                          if not 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                          if not 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
              if not marketGrapes:
                  if not purchasedGrapes[caller]:
                      require purchasedGrapes[caller]
                      require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                      require (0 / purchasedGrapes[caller]) + 5000
                      if not 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000:
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 == 3
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                      require 5000 * purchasedGrapes[caller] >= 0
                      require purchasedGrapes[caller]
                      require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                      require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                      if not 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 10000 * marketGrapes / marketGrapes == 10000
              if not purchasedGrapes[caller]:
                  require 10000 * marketGrapes >= 10000 * marketGrapes
                  require purchasedGrapes[caller]
                  require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                  require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                  if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                      require purchasedGrapes[caller] <= purchasedGrapes[caller]
                      purchasedGrapes[caller] = 0
                      lastHarvest[caller] = block.timestamp
                      require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes += purchasedGrapes[caller]
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                      call caller with:
                         value 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                      require purchasedGrapes[caller] <= purchasedGrapes[caller]
                      purchasedGrapes[caller] = 0
                      lastHarvest[caller] = block.timestamp
                      require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes += purchasedGrapes[caller]
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
              require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
              require purchasedGrapes[caller]
              require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
              require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
              if not 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                  require purchasedGrapes[caller] <= purchasedGrapes[caller]
                  purchasedGrapes[caller] = 0
                  lastHarvest[caller] = block.timestamp
                  require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                  marketGrapes += purchasedGrapes[caller]
                  call ceoWalletAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require 0 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                  call caller with:
                     value 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
              require purchasedGrapes[caller] <= purchasedGrapes[caller]
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
              marketGrapes += purchasedGrapes[caller]
              call ceoWalletAddress with:
                 value 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
              call caller with:
                 value (10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                   gas 2300 * is_zero(value) wei
          else:
              if eth.balance(this.address):
                  require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if marketGrapes:
                      require 5000 * marketGrapes / marketGrapes == 5000
                      require 15000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000
                      if 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000:
                          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 0 / (0 / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value 0 / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 0 / (0 / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (0 / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 100 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value (0 / (0 / marketGrapes) + 5000) - (3 * 0 / (0 / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if not marketGrapes:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 0 / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 0 / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 0 / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value (0 / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 5000 * marketGrapes / marketGrapes == 5000
                  require 15000 * marketGrapes >= 10000 * marketGrapes
                  require marketGrapes
                  require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                  require (15000 * marketGrapes / marketGrapes) + 5000
                  if not 0 / (15000 * marketGrapes / marketGrapes) + 5000:
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 0 / (15000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 0 / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                     value 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                  call caller with:
                     value (0 / (15000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
  else:
      if block.timestamp - lastHarvest[caller]:
          require not 0 / block.timestamp - lastHarvest[caller]
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          if purchasedGrapes[caller] <= marketGrapes:
              if not eth.balance(this.address):
                  if not marketGrapes:
                      if not purchasedGrapes[caller]:
                          require purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000
                          if not 0 / (0 / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (0 / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 0 / (0 / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (0 / purchasedGrapes[caller]) + 5000) - (3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require 5000 * purchasedGrapes[caller] >= 0
                          require purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          if not 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if not purchasedGrapes[caller]:
                          require 10000 * marketGrapes >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                          if not 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                          if not 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
              if not marketGrapes:
                  if not purchasedGrapes[caller]:
                      require purchasedGrapes[caller]
                      require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                      require (0 / purchasedGrapes[caller]) + 5000
                      if not 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000:
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 == 3
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                      require 5000 * purchasedGrapes[caller] >= 0
                      require purchasedGrapes[caller]
                      require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                      require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                      if not 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                          require purchasedGrapes[caller] <= purchasedGrapes[caller]
                          purchasedGrapes[caller] = 0
                          lastHarvest[caller] = block.timestamp
                          require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                          marketGrapes += purchasedGrapes[caller]
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 10000 * marketGrapes / marketGrapes == 10000
              if not purchasedGrapes[caller]:
                  require 10000 * marketGrapes >= 10000 * marketGrapes
                  require purchasedGrapes[caller]
                  require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                  require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                  if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                      require purchasedGrapes[caller] <= purchasedGrapes[caller]
                      purchasedGrapes[caller] = 0
                      lastHarvest[caller] = block.timestamp
                      require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes += purchasedGrapes[caller]
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                      call caller with:
                         value 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                      require purchasedGrapes[caller] <= purchasedGrapes[caller]
                      purchasedGrapes[caller] = 0
                      lastHarvest[caller] = block.timestamp
                      require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                      marketGrapes += purchasedGrapes[caller]
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
              require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
              require purchasedGrapes[caller]
              require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
              require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
              if not 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                  require purchasedGrapes[caller] <= purchasedGrapes[caller]
                  purchasedGrapes[caller] = 0
                  lastHarvest[caller] = block.timestamp
                  require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                  marketGrapes += purchasedGrapes[caller]
                  call ceoWalletAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require 0 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                  call caller with:
                     value 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  stop
              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
              require purchasedGrapes[caller] <= purchasedGrapes[caller]
              purchasedGrapes[caller] = 0
              lastHarvest[caller] = block.timestamp
              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
              marketGrapes += purchasedGrapes[caller]
              call ceoWalletAddress with:
                 value 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
              call caller with:
                 value (10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                   gas 2300 * is_zero(value) wei
          else:
              if eth.balance(this.address):
                  require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                          call caller with:
                             value (10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if marketGrapes:
                      require 5000 * marketGrapes / marketGrapes == 5000
                      require 15000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000
                      if 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000:
                          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          stop
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                         value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value (10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  if not marketGrapes:
                      require marketGrapes
                      require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                      require (0 / marketGrapes) + 5000
                      if not 0 / (0 / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value 0 / (0 / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 0 / (0 / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (0 / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (0 / marketGrapes) + 5000 / 100 <= 0 / (0 / marketGrapes) + 5000
                          call caller with:
                             value (0 / (0 / marketGrapes) + 5000) - (3 * 0 / (0 / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if not marketGrapes:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 0 / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 0 / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 0 / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value (0 / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 5000 * marketGrapes / marketGrapes == 5000
                  require 15000 * marketGrapes >= 10000 * marketGrapes
                  require marketGrapes
                  require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                  require (15000 * marketGrapes / marketGrapes) + 5000
                  if not 0 / (15000 * marketGrapes / marketGrapes) + 5000:
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                      call caller with:
                         value 0 / (15000 * marketGrapes / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      stop
                  require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 0 / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                     value 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                  call caller with:
                     value (0 / (15000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
      else:
          require purchasedGrapes[caller] >= purchasedGrapes[caller]
          if purchasedGrapes[caller] <= marketGrapes:
              if not eth.balance(this.address):
                  if not marketGrapes:
                      if not purchasedGrapes[caller]:
                          require purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000
                          if not 0 / (0 / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (0 / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 0 / (0 / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (0 / purchasedGrapes[caller]) + 5000) - (3 * 0 / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require 5000 * purchasedGrapes[caller] >= 0
                          require purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          if not 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 0 / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if not purchasedGrapes[caller]:
                          require 10000 * marketGrapes >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                          if not 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 0 / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                          if not 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 0 / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
              else:
                  require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
                  if not marketGrapes:
                      if not purchasedGrapes[caller]:
                          require purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000 >= 0 / purchasedGrapes[caller]
                          require (0 / purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require 5000 * purchasedGrapes[caller] >= 0
                          require purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 >= 5000 * purchasedGrapes[caller] / purchasedGrapes[caller]
                          require (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (5000 * purchasedGrapes[caller] / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                  else:
                      require 10000 * marketGrapes / marketGrapes == 10000
                      if not purchasedGrapes[caller]:
                          require 10000 * marketGrapes >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 >= 10000 * marketGrapes / purchasedGrapes[caller]
                          require (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          require 5000 * purchasedGrapes[caller] / purchasedGrapes[caller] == 5000
                          require (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) >= 10000 * marketGrapes
                          require purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 >= (5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]
                          require ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                          if not 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000:
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                   gas 2300 wei
                              require ext_call.success
                              require 0 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 == 3
                              require purchasedGrapes[caller] <= purchasedGrapes[caller]
                              purchasedGrapes[caller] = 0
                              lastHarvest[caller] = block.timestamp
                              require purchasedGrapes[caller] + marketGrapes >= marketGrapes
                              marketGrapes += purchasedGrapes[caller]
                              call ceoWalletAddress with:
                                 value 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              require ext_call.success
                              require 3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100 <= 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000
                              call caller with:
                                 value (10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000) - (3 * 10000 * eth.balance(this.address) / ((5000 * purchasedGrapes[caller]) + (10000 * marketGrapes) / purchasedGrapes[caller]) + 5000 / 100) wei
                                   gas 2300 * is_zero(value) wei
              require ext_call.success
              stop
          if not eth.balance(this.address):
              if not marketGrapes:
                  require marketGrapes
                  require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
                  require (0 / marketGrapes) + 5000
                  if not 0 / (0 / marketGrapes) + 5000:
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                           gas 2300 wei
                      require ext_call.success
                      require 0 <= 0 / (0 / marketGrapes) + 5000
                      call caller with:
                         value 0 / (0 / marketGrapes) + 5000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      require 3 * 0 / (0 / marketGrapes) + 5000 / 0 / (0 / marketGrapes) + 5000 == 3
                      require marketGrapes <= purchasedGrapes[caller]
                      purchasedGrapes[caller] -= marketGrapes
                      lastHarvest[caller] = block.timestamp
                      require 2 * marketGrapes >= marketGrapes
                      bool(stor6.field_0) = 0
                      uint255(stor6.field_1) = uint255(stor6.field_0)
                      call ceoWalletAddress with:
                         value 3 * 0 / (0 / marketGrapes) + 5000 / 100 wei
                           gas 2300 * is_zero(value) wei
                      require ext_call.success
                      require 3 * 0 / (0 / marketGrapes) + 5000 / 100 <= 0 / (0 / marketGrapes) + 5000
                      call caller with:
                         value (0 / (0 / marketGrapes) + 5000) - (3 * 0 / (0 / marketGrapes) + 5000 / 100) wei
                           gas 2300 * is_zero(value) wei
              else:
                  require 10000 * marketGrapes / marketGrapes == 10000
                  if not marketGrapes:
                      require 10000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
                      require (10000 * marketGrapes / marketGrapes) + 5000
                      if not 0 / (10000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 0 / (10000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 0 / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (10000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value (0 / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
                  else:
                      require 5000 * marketGrapes / marketGrapes == 5000
                      require 15000 * marketGrapes >= 10000 * marketGrapes
                      require marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
                      require (15000 * marketGrapes / marketGrapes) + 5000
                      if not 0 / (15000 * marketGrapes / marketGrapes) + 5000:
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                               gas 2300 wei
                          require ext_call.success
                          require 0 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value 0 / (15000 * marketGrapes / marketGrapes) + 5000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 0 / (15000 * marketGrapes / marketGrapes) + 5000 == 3
                          require marketGrapes <= purchasedGrapes[caller]
                          purchasedGrapes[caller] -= marketGrapes
                          lastHarvest[caller] = block.timestamp
                          require 2 * marketGrapes >= marketGrapes
                          bool(stor6.field_0) = 0
                          uint255(stor6.field_1) = uint255(stor6.field_0)
                          call ceoWalletAddress with:
                             value 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                               gas 2300 * is_zero(value) wei
                          require ext_call.success
                          require 3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 0 / (15000 * marketGrapes / marketGrapes) + 5000
                          call caller with:
                             value (0 / (15000 * marketGrapes / marketGrapes) + 5000) - (3 * 0 / (15000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                               gas 2300 * is_zero(value) wei
              require ext_call.success
              stop
          require 10000 * eth.balance(this.address) / eth.balance(this.address) == 10000
          if not marketGrapes:
              require marketGrapes
              require (0 / marketGrapes) + 5000 >= 0 / marketGrapes
              require (0 / marketGrapes) + 5000
              if not 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000:
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require 0 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                  call caller with:
                     value 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 wei
                       gas 2300 * is_zero(value) wei
              else:
                  require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 == 3
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                     value 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require 3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000
                  call caller with:
                     value (10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (0 / marketGrapes) + 5000 / 100) wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              stop
          require 10000 * marketGrapes / marketGrapes == 10000
          if not marketGrapes:
              require 10000 * marketGrapes >= 10000 * marketGrapes
              require marketGrapes
              require (10000 * marketGrapes / marketGrapes) + 5000 >= 10000 * marketGrapes / marketGrapes
              require (10000 * marketGrapes / marketGrapes) + 5000
              if not 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000:
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require 0 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                  call caller with:
                     value 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 wei
                       gas 2300 * is_zero(value) wei
              else:
                  require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 == 3
                  require marketGrapes <= purchasedGrapes[caller]
                  purchasedGrapes[caller] -= marketGrapes
                  lastHarvest[caller] = block.timestamp
                  require 2 * marketGrapes >= marketGrapes
                  bool(stor6.field_0) = 0
                  uint255(stor6.field_1) = uint255(stor6.field_0)
                  call ceoWalletAddress with:
                     value 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success
                  require 3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000
                  call caller with:
                     value (10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (10000 * marketGrapes / marketGrapes) + 5000 / 100) wei
                       gas 2300 * is_zero(value) wei
              require ext_call.success
              stop
          require 5000 * marketGrapes / marketGrapes == 5000
          require 15000 * marketGrapes >= 10000 * marketGrapes
          require marketGrapes
          require (15000 * marketGrapes / marketGrapes) + 5000 >= 15000 * marketGrapes / marketGrapes
          require (15000 * marketGrapes / marketGrapes) + 5000
          if not 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000:
              require marketGrapes <= purchasedGrapes[caller]
              purchasedGrapes[caller] -= marketGrapes
              lastHarvest[caller] = block.timestamp
              require 2 * marketGrapes >= marketGrapes
              bool(stor6.field_0) = 0
              uint255(stor6.field_1) = uint255(stor6.field_0)
              call ceoWalletAddress with:
                   gas 2300 wei
              require ext_call.success
              require 0 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
              call caller with:
                 value 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              stop
          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 == 3
          require marketGrapes <= purchasedGrapes[caller]
          purchasedGrapes[caller] -= marketGrapes
          lastHarvest[caller] = block.timestamp
          require 2 * marketGrapes >= marketGrapes
          bool(stor6.field_0) = 0
          uint255(stor6.field_1) = uint255(stor6.field_0)
          call ceoWalletAddress with:
             value 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          require 3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100 <= 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000
          call caller with:
             value (10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000) - (3 * 10000 * eth.balance(this.address) / (15000 * marketGrapes / marketGrapes) + 5000 / 100) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


