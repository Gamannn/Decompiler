# Palkeoramix decompiler. 

const getBalances = eth.balance(this.address)

def storage:
  teamAddress is address at storage 0
  players is array of address at storage 1
  sumOfPlayers is uint256 at storage 2
  lowestOffer is uint256 at storage 3
  blockNumber is uint256 at storage 4
  blcokHash is uint256 at storage 5
  numberOfBlcokHash is uint256 at storage 6
  winerIndex is uint256 at storage 7
  winerAddress is address at storage 8

def getLowPrice(): # not payable
  return lowestOffer

def sumOfPlayers(): # not payable
  return sumOfPlayers

def getTeamAddress(): # not payable
  return teamAddress

def winerIndex(): # not payable
  return winerIndex

def teamAddress(): # not payable
  return teamAddress

def getBlockNumber(): # not payable
  return blockNumber

def getSumOfPlayers(): # not payable
  return sumOfPlayers

def blockNumber(): # not payable
  return blockNumber

def getPlayerAddress(uint256 index): # not payable
  require index < players.length
  return players[index]

def numberOfBlcokHash(): # not payable
  return numberOfBlcokHash

def blcokHash(): # not payable
  return blcokHash

def lowestOffer(): # not payable
  return lowestOffer

def winer(): # not payable
  return winerAddress

def players(uint256 _param1): # not payable
  require _param1 < players.length
  return players[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def betYours() payable: 
  require call.value >= lowestOffer
  blcokHash = block.hash(blockNumber)
  numberOfBlcokHash = block.hash(blockNumber)
  require not block.hash(blockNumber)
  players.length++
  players[players.length] = caller
  sumOfPlayers = players.length + 1

def goWiner(): # not payable
  blcokHash = block.hash(blockNumber)
  numberOfBlcokHash = block.hash(blockNumber)
  require block.hash(blockNumber)
  require sumOfPlayers
  winerIndex = numberOfBlcokHash % sumOfPlayers
  require numberOfBlcokHash % sumOfPlayers < players.length
  winerAddress = players[stor6 % stor2]
  call teamAddress with:
     value 10 * eth.balance(this.address) / 100 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  call winerAddress with:
     value eth.balance(this.address) - (10 * eth.balance(this.address) / 100) wei
       gas 2300 * is_zero(value) wei


