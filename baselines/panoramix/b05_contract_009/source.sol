# Palkeoramix decompiler. 

const getContractBalance = eth.balance(this.address)

def storage:
  managerAddress is address at storage 0
  players is array of struct at storage 1
  winnerAddress is address at storage 2

def manager(): # not payable
  return managerAddress

def winner(): # not payable
  return winnerAddress

def players(uint256 _param1): # not payable
  require _param1 < players.length
  return players[_param1].field_0

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def enter() payable: 
  require call.value > 10^16
  players.length++
  players[players.length].field_0 = caller

def getPlayers(): # not payable
  if not players.length:
      mem[(32 * players.length) + 128] = 32
      mem[(32 * players.length) + 160] = players.length
      mem[(32 * players.length) + 192 len floor32(players.length)] = mem[128 len floor32(players.length)]
      return memory
        from (32 * players.length) + 128
         len (96 * players.length) + 64
  mem[128] = address(players.field_0)
  idx = 128
  s = 0
  while (32 * players.length) + 96 > idx:
      mem[idx + 32] = players[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  mem[(32 * players.length) + 192 len floor32(players.length)] = mem[128 len floor32(players.length)]
  return Array(len=players.length, data=mem[128 len floor32(players.length)], mem[(32 * players.length) + floor32(players.length) + 192 len (32 * players.length) - floor32(players.length)]), 

def pickWinner(): # not payable
  require managerAddress == caller
  require players.length
  mem[160] = address(players.field_0)
  idx = 160
  s = 0
  while (32 * players.length) + 160 > idx + 32:
      mem[idx + 32] = players[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  require players.length
  require sha3(block.difficulty, block.timestamp, mem[160 len 32 * players.length]) % players.length < players.length
  winnerAddress = players[sha3(block.difficulty, block.timestamp, mem[160 len 32 * players.length]) % players.length].field_0
  call players[sha3(block.difficulty, block.timestamp, mem[160 len 32 * players.length]) % players.length].field_0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Transfer(
        address to=eth.balance(this.address),
        uint256 value=winnerAddress)
  players.length = 0
  idx = 0
  while players.length > idx:
      players[idx].field_0 = 0
      idx = idx + 1
      continue 
  if not players.length:
      mem[(32 * players.length) + 160] = 32
      mem[(32 * players.length) + 192] = players.length
      mem[(32 * players.length) + 224 len floor32(players.length)] = mem[160 len floor32(players.length)]
      return memory
        from (32 * players.length) + 160
         len (96 * players.length) + 64
  mem[160] = address(players.field_0)
  idx = 160
  s = 0
  while (32 * players.length) + 128 > idx:
      mem[idx + 32] = players[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  mem[(32 * players.length) + 224 len floor32(players.length)] = mem[160 len floor32(players.length)]
  return Array(len=players.length, data=mem[160 len floor32(players.length)], mem[(32 * players.length) + floor32(players.length) + 224 len (32 * players.length) - floor32(players.length)]), 


