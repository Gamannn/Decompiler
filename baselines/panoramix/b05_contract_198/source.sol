# Palkeoramix decompiler. 

const getCurrentBlockNumber = block.number

def storage:
  stor0 is address at storage 0
  stor2 is address at storage 2
  stor3 is address at storage 3
  stor4 is address at storage 4
  stor5 is uint256 at storage 5
  stor6 is address at storage 6
  stor7 is address at storage 7
  costToKick is uint256 at storage 8
  numberOfBlocksPerKick is uint256 at storage 9
  targetBlockNumber is uint256 at storage 10
  gameIsSundown is uint8 at storage 11
  sundownGraceTargetBlock is uint256 at storage 12
  gameIndex is uint256 at storage 13
  stor14 is uint256 at storage 14
  checkShares is mapping of uint256 at storage 15

def getTargetBlockNumber(): # not payable
  return targetBlockNumber

def getGameIndex(): # not payable
  return gameIndex

def getSundownGraceTargetBlock(): # not payable
  return sundownGraceTargetBlock

def checkShares(address shareHolder): # not payable
  return checkShares[address(shareHolder)]

def getCostToKick(): # not payable
  return costToKick

def gameIsSundown(): # not payable
  return bool(gameIsSundown)

def getNumberOfBlocksPerKick(): # not payable
  return numberOfBlocksPerKick

#
#  Regular functions
#

def isGameActive(): # not payable
  return targetBlockNumber >= block.number

def getLastKicker(): # not payable
  if targetBlockNumber < block.number:
      return 0
  return stor4

def getCurrentValue(): # not payable
  if targetBlockNumber < block.number:
      return 0
  return stor14

def changeOwner(address _newOwner): # not payable
  require caller == stor2
  stor2 = _newOwner

def changeHouseAddress(address newHouse): # not payable
  require caller == stor2
  stor0 = newHouse

def changeAirDroper(address _airDroper): # not payable
  require caller == stor2
  stor3 = _airDroper

def hasWinner(): # not payable
  if stor14 <= 0:
      return (stor14 > 0)
  return (targetBlockNumber < block.number)

def getBlocksLeftInCurrentKick(): # not payable
  if targetBlockNumber >= block.number:
      return (targetBlockNumber - block.number)
  else:
      return 0

def sunrise(): # not payable
  require caller == stor2
  require targetBlockNumber < block.number
  gameIsSundown = 0
  sundownGraceTargetBlock = 0

def sundown(): # not payable
  require caller == stor2
  require targetBlockNumber < block.number
  gameIsSundown = 1
  sundownGraceTargetBlock = block.number + 100000

def changeGameParameters(uint256 _costToKickTheCoin, uint256 _numberOfBlocksPerKick): # not payable
  require caller == stor2
  require targetBlockNumber < block.number
  costToKick = _costToKickTheCoin
  numberOfBlocksPerKick = _numberOfBlocksPerKick

def clear(): # not payable
  if gameIsSundown:
      if sundownGraceTargetBlock:
          if sundownGraceTargetBlock < block.number:
              call stor0 with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success

def airDrop(address _beneficiary) payable: 
  require caller == stor3
  call _beneficiary with:
     value 1 wei
       gas 0 wei
  require ext_call.success
  if call.value > 1:
      call caller with:
         value call.value - 1 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success

def pullShares(address shareHolder): # not payable
  if checkShares[address(shareHolder)]:
      checkShares[address(shareHolder)] = 0
      call shareHolder with:
         value checkShares[address(shareHolder)] wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Withdraw(
            address user=address(shareHolder),
            uint256 amount=checkShares[address(shareHolder)])

def withdrawShares(): # not payable
  if stor14 > 0:
      if targetBlockNumber < block.number:
          stor14 = 0
          checkShares[stor4] += stor14
          if stor14 > 0:
              log Winner(
                    uint256 curGameIndex=gameIndex,
                    address winner=stor4,
                    uint256 curVal=stor14)
          gameIndex++
          targetBlockNumber = 0
          stor14 = 0
          stor5 = 0
          stor6 = 0
          stor7 = 0
          stor4 = 0
  if checkShares[caller]:
      checkShares[caller] = 0
      call caller with:
         value checkShares[caller] wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log Withdraw(
            address user=caller,
            uint256 amount=checkShares[caller])

def kickTheCoin() payable: 
  require not gameIsSundown
  require call.value == costToKick
  if stor14 <= 0:
      stor5++
      if stor5 == 1:
          stor14 = call.value
          stor6 = caller
          log FirstKicker(
                uint256 curGameIndex=gameIndex,
                address kicker=caller,
                uint256 curVal=stor14)
      else:
          if stor5 == 2:
              stor14 += call.value
              stor7 = caller
              log SecondKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              stor14 += 950 * call.value / 1000
              checkShares[stor0] += 10 * call.value / 1000
              checkShares[stor6] += 25 * call.value / 1000
              checkShares[stor7] += 15 * call.value / 1000
  else:
      if targetBlockNumber >= block.number:
          stor5++
          if stor5 == 1:
              stor14 = call.value
              stor6 = caller
              log FirstKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              if stor5 == 2:
                  stor14 += call.value
                  stor7 = caller
                  log SecondKicker(
                        uint256 curGameIndex=gameIndex,
                        address kicker=caller,
                        uint256 curVal=stor14)
              else:
                  stor14 += 950 * call.value / 1000
                  checkShares[stor0] += 10 * call.value / 1000
                  checkShares[stor6] += 25 * call.value / 1000
                  checkShares[stor7] += 15 * call.value / 1000
      else:
          stor14 = 0
          checkShares[stor4] += stor14
          if stor14 > 0:
              log Winner(
                    uint256 curGameIndex=gameIndex,
                    address winner=stor4,
                    uint256 curVal=stor14)
          gameIndex++
          targetBlockNumber = 0
          stor14 = 0
          stor5 = 0
          stor6 = 0
          stor7 = 0
          stor4 = 0
          stor5++
          if stor5 == 1:
              stor14 = call.value
              stor6 = caller
              log FirstKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              if stor5 == 2:
                  stor14 += call.value
                  stor7 = caller
                  log SecondKicker(
                        uint256 curGameIndex=gameIndex,
                        address kicker=caller,
                        uint256 curVal=stor14)
              else:
                  stor14 += 950 * call.value / 1000
                  checkShares[stor0] += 10 * call.value / 1000
                  checkShares[stor6] += 25 * call.value / 1000
                  checkShares[stor7] += 15 * call.value / 1000
  stor4 = caller
  targetBlockNumber = block.number + numberOfBlocksPerKick
  log LatestKicker(
        uint256 curGameIndex=gameIndex,
        address kicker=caller,
        uint256 curVal=stor14,
        uint256 targetBlockNum=targetBlockNumber)

def _fallback(?) payable: # default function
  require not gameIsSundown
  require call.value == costToKick
  if stor14 <= 0:
      stor5++
      if stor5 == 1:
          stor14 = call.value
          stor6 = caller
          log FirstKicker(
                uint256 curGameIndex=gameIndex,
                address kicker=caller,
                uint256 curVal=stor14)
      else:
          if stor5 == 2:
              stor14 += call.value
              stor7 = caller
              log SecondKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              stor14 += 950 * call.value / 1000
              checkShares[stor0] += 10 * call.value / 1000
              checkShares[stor6] += 25 * call.value / 1000
              checkShares[stor7] += 15 * call.value / 1000
  else:
      if targetBlockNumber >= block.number:
          stor5++
          if stor5 == 1:
              stor14 = call.value
              stor6 = caller
              log FirstKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              if stor5 == 2:
                  stor14 += call.value
                  stor7 = caller
                  log SecondKicker(
                        uint256 curGameIndex=gameIndex,
                        address kicker=caller,
                        uint256 curVal=stor14)
              else:
                  stor14 += 950 * call.value / 1000
                  checkShares[stor0] += 10 * call.value / 1000
                  checkShares[stor6] += 25 * call.value / 1000
                  checkShares[stor7] += 15 * call.value / 1000
      else:
          stor14 = 0
          checkShares[stor4] += stor14
          if stor14 > 0:
              log Winner(
                    uint256 curGameIndex=gameIndex,
                    address winner=stor4,
                    uint256 curVal=stor14)
          gameIndex++
          targetBlockNumber = 0
          stor14 = 0
          stor5 = 0
          stor6 = 0
          stor7 = 0
          stor4 = 0
          stor5++
          if stor5 == 1:
              stor14 = call.value
              stor6 = caller
              log FirstKicker(
                    uint256 curGameIndex=gameIndex,
                    address kicker=caller,
                    uint256 curVal=stor14)
          else:
              if stor5 == 2:
                  stor14 += call.value
                  stor7 = caller
                  log SecondKicker(
                        uint256 curGameIndex=gameIndex,
                        address kicker=caller,
                        uint256 curVal=stor14)
              else:
                  stor14 += 950 * call.value / 1000
                  checkShares[stor0] += 10 * call.value / 1000
                  checkShares[stor6] += 25 * call.value / 1000
                  checkShares[stor7] += 15 * call.value / 1000
  stor4 = caller
  targetBlockNumber = block.number + numberOfBlocksPerKick
  log LatestKicker(
        uint256 curGameIndex=gameIndex,
        address kicker=caller,
        uint256 curVal=stor14,
        uint256 targetBlockNum=targetBlockNumber)


