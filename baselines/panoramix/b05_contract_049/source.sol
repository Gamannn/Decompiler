# Palkeoramix decompiler. 

def storage:
  stor0 is mapping of uint256 at storage 0
  playerCount is mapping of uint256 at storage 1
  currentGame is mapping of uint256 at storage 2
  currentPlayersRequired is mapping of uint256 at storage 3
  stor4 is mapping of uint256 at storage 4
  stor5 is mapping of uint256 at storage 5
  stor6 is mapping of address at storage 6
  currentBet is uint256 at storage 7
  contractAddress is address at storage 8
  owner is address at storage 9
  lastWinnerAddress is address at storage 10

def currentPlayersRequired(address _param1): # not payable
  return currentPlayersRequired[_param1]

def playerCount(address _param1): # not payable
  return playerCount[_param1]

def currentGame(address _param1): # not payable
  return currentGame[_param1]

def owner(): # not payable
  return owner

def currentBet(): # not payable
  return currentBet

def contractAddress(): # not payable
  return contractAddress

def lastWinner(): # not payable
  return lastWinnerAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def changeBet(uint256 _newBet): # not payable
  require not playerCount[stor8]
  require owner == caller
  currentBet = _newBet

def transferOwnership(address newOwner): # not payable
  require owner == caller
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def canBet(): # not payable
  if stor4[caller] >= currentGame[stor8]:
      return 0, playerCount[stor8], lastWinnerAddress
  return 1, playerCount[stor8], lastWinnerAddress

def placeBet(uint256 _target) payable: 
  require stor4[caller] < currentGame[stor8]
  require playerCount[stor8] < 100
  require call.value == currentBet
  require _target > 0
  require _target
  stor5[caller] = 0
  playerCount[stor8]++
  stor4[caller] = currentGame[stor8]
  require block.timestamp
  stor0[stor8] += sha3(block.timestamp + _target) / block.timestamp
  stor5[caller] = playerCount[stor8]
  stor6[stor1[stor8]] = caller
  if currentPlayersRequired[stor8] == playerCount[stor8]:
      currentGame[stor8]++
      call stor6[(sha3(stor0[stor8] + block.timestamp) % 100) + 1] with:
         value 99 * currentBet wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call owner with:
         value currentBet wei
           gas 2300 * is_zero(value) wei
      lastWinnerAddress = stor6[(sha3(stor0[stor8] + block.timestamp) % 100) + 1]
      stor0[stor8] = 0
      playerCount[stor8] = 0


