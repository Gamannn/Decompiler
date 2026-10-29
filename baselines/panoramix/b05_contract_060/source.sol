# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is array of struct at storage 3
  stor4 is mapping of uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint8 at storage 7
  gameRunCounter is uint256 at storage 8
  stor9 is uint256 at storage 9
  minEntriesRequiredPerGame is uint256 at storage 10
  potSize is uint256 at storage 12
  stor13 is uint8 at storage 13
  stor13 is uint8 at storage 13 offset 8
  stor13 is uint8 at storage 13 offset 16
  stor13 is uint256 at storage 13 offset 16
  minEntryInWei is uint256 at storage 14

def minEntryInWei(): # not payable
  return minEntryInWei

def minEntriesRequiredPerGame(): # not payable
  return minEntriesRequiredPerGame

def potSize(): # not payable
  return potSize

def owner(): # not payable
  return owner

def gameRunCounter(): # not payable
  return gameRunCounter

def getNumberOfBets(): # not payable
  return stor3.length

#
#  Regular functions
#

def _onlyAdmin_Destroy(): # not payable
  require caller == owner
  call owner with:
     value potSize wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  selfdestruct(owner)

def _onlyAdmin_setMinBetAmountInWei(uint256 amount): # not payable
  require caller == owner
  minEntryInWei = amount
  return 1

def _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 entries): # not payable
  require caller == owner
  minEntriesRequiredPerGame = entries
  return 1

def _onlyAdmin_ToggleGame(): # not payable
  require caller == owner
  if uint8(stor13.field_16):
      Mask(240, 0, stor13.field_16) = 0
  else:
      Mask(240, 0, stor13.field_16) = 1
  return bool(uint8(stor13.field_16))

def _onlyAdmin_GetGameInformation(): # not payable
  require caller == owner
  mem[128] = stor3.length
  if not stor3.length:
      log showParticipants(address[] thePersons):
                           32,
                           stor3.length,
      mem[(32 * stor3.length) + 128] = 32
      mem[(32 * stor3.length) + 160] = stor3.length
      mem[(32 * stor3.length) + 192 len floor32(stor3.length)] = mem[128 len floor32(stor3.length)]
      return memory
        from (32 * stor3.length) + 128
         len (96 * stor3.length) + 64
  mem[160] = address(stor3.field_0)
  idx = 160
  s = 0
  while (32 * stor3.length) + 160 > idx + 32:
      mem[idx + 32] = stor3[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  log showParticipants(address[] thePersons=Array(len=stor3.length, data=mem[160 len 32 * stor3.length]))
  if not stor3.length:
      mem[(32 * stor3.length) + 128] = 32
      mem[(32 * stor3.length) + 160] = stor3.length
      mem[(32 * stor3.length) + 192 len floor32(stor3.length)] = mem[128 len floor32(stor3.length)]
      return memory
        from (32 * stor3.length) + 128
         len (96 * stor3.length) + 64
  mem[128] = address(stor3.field_0)
  idx = 128
  s = 0
  while (32 * stor3.length) + 96 > idx:
      mem[idx + 32] = stor3[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  mem[(32 * stor3.length) + 192 len floor32(stor3.length)] = mem[128 len floor32(stor3.length)]
  return Array(len=stor3.length, data=mem[128 len floor32(stor3.length)], mem[(32 * stor3.length) + floor32(stor3.length) + 192 len (32 * stor3.length) - floor32(stor3.length)]), 

def placeBet() payable: 
  if bool(uint8(stor13.field_16)) != 1:
      log betNotPlaced(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
  else:
      log betStarted(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value)
      require call.value >= minEntryInWei
      stor2 = sha3(block.hash(stor1), stor2)
      log betPlaced(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
      stor1 = block.number
      stor3.length++
      stor3[stor3.length].field_0 = caller
      log betAccepted(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
      potSize += call.value
  if bool(uint8(stor13.field_8)) == 1:
      if stor3.length < minEntriesRequiredPerGame:
          log notReadyDrawWinner(bool errorFlag=0)
      else:
          stor1 = block.number
          require stor3.length
          require sha3(block.hash(stor1 - 1), stor2) % stor3.length < stor3.length
          if bool(stor7) != 1:
              log startWinnerDraw(uint256 randomInt, address winner, uint256 blockNumber, uint256 amountWonByThisWinner):
                                  sha3(block.hash(stor1 - 1), stor2) % stor3.length,
                                  stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                                  stor1,
                                  0,
                                  potSize,
              stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize
              if bool(uint8(stor13.field_0)) == 1:
                  stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = 0
                  call stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0 with:
                     value potSize wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize
                      log rollbackWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
                  else:
                      log successWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
                      log amountWonByWinner(
                            address winnerWithdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
          else:
              log startWinnerDraw(uint256 randomInt, address winner, uint256 blockNumber, uint256 amountWonByThisWinner):
                                  sha3(block.hash(stor1 - 1), stor2) % stor3.length,
                                  stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                                  stor1,
                                  0,
                                  potSize * stor6 / 100,
              stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize * stor6 / 100
              call owner with:
                 value potSize * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log amountWonByOwner(
                    address ownerWithdrawer=owner,
                    uint256 amount=potSize * stor5 / 100)
              if bool(uint8(stor13.field_0)) == 1:
                  stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = 0
                  call stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0 with:
                     value potSize * stor6 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize * stor6 / 100
                      log rollbackWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
                  else:
                      log successWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
                      log amountWonByWinner(
                            address winnerWithdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
          stor2 = 0
          stor3.length = 0
          idx = 0
          while stor3.length > idx:
              stor3[idx].field_0 = 0
              idx = idx + 1
              continue 
          potSize = 0
          log successDrawWinner(bool successFlag=1)
          gameRunCounter += stor9
  return 1

def _fallback(?) payable: # default function
  if bool(uint8(stor13.field_16)) != 1:
      log betNotPlaced(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
  else:
      log betStarted(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value)
      require call.value >= minEntryInWei
      stor2 = sha3(block.hash(stor1), stor2)
      log betPlaced(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
      stor1 = block.number
      stor3.length++
      stor3[stor3.length].field_0 = caller
      log betAccepted(
            address thePersonWhoBet=caller,
            uint256 moneyInWei=call.value,
            uint256 blockNumber=block.number)
      potSize += call.value
  if bool(uint8(stor13.field_8)) == 1:
      if stor3.length < minEntriesRequiredPerGame:
          log notReadyDrawWinner(bool errorFlag=0)
      else:
          stor1 = block.number
          require stor3.length
          require sha3(block.hash(stor1 - 1), stor2) % stor3.length < stor3.length
          if bool(stor7) != 1:
              log startWinnerDraw(uint256 randomInt, address winner, uint256 blockNumber, uint256 amountWonByThisWinner):
                                  sha3(block.hash(stor1 - 1), stor2) % stor3.length,
                                  stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                                  stor1,
                                  0,
                                  potSize,
              stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize
              if bool(uint8(stor13.field_0)) == 1:
                  stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = 0
                  call stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0 with:
                     value potSize wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize
                      log rollbackWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
                  else:
                      log successWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
                      log amountWonByWinner(
                            address winnerWithdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize)
          else:
              log startWinnerDraw(uint256 randomInt, address winner, uint256 blockNumber, uint256 amountWonByThisWinner):
                                  sha3(block.hash(stor1 - 1), stor2) % stor3.length,
                                  stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                                  stor1,
                                  0,
                                  potSize * stor6 / 100,
              stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize * stor6 / 100
              call owner with:
                 value potSize * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log amountWonByOwner(
                    address ownerWithdrawer=owner,
                    uint256 amount=potSize * stor5 / 100)
              if bool(uint8(stor13.field_0)) == 1:
                  stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = 0
                  call stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0 with:
                     value potSize * stor6 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      stor4[stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0] = potSize * stor6 / 100
                      log rollbackWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
                  else:
                      log successWithDraw(
                            address withdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
                      log amountWonByWinner(
                            address winnerWithdrawer=stor3[('map', ('blockhash', ('add', -1, ('stor', ('name', 'stor1', 1)))), ('stor', ('name', 'stor2', 2))) % stor3.length].field_0,
                            uint256 amount=potSize * stor6 / 100)
          stor2 = 0
          stor3.length = 0
          idx = 0
          while stor3.length > idx:
              stor3[idx].field_0 = 0
              idx = idx + 1
              continue 
          potSize = 0
          log successDrawWinner(bool successFlag=1)
          gameRunCounter += stor9


