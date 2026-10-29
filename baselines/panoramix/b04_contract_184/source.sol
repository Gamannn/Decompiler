# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  house_edge is uint256 at storage 0
  jackpot is uint256 at storage 1
  lastWinnerAddress is address at storage 2
  last_win_wei is uint256 at storage 3
  totalWins is uint256 at storage 4
  total_wins_count is uint256 at storage 5
  stor6 is uint8 at storage 6
  stor6 is address at storage 6 offset 8
  totalTickets is uint256 at storage 7

def getTotalTickets(): # not payable
  return totalTickets

def house_edge(): # not payable
  return house_edge

def getTotalWinsCount(): # not payable
  return total_wins_count

def total_wins_wei(): # not payable
  return totalWins

def jackpot(): # not payable
  return jackpot

def total_wins_count(): # not payable
  return total_wins_count

def getLastWin(): # not payable
  return last_win_wei

def last_winner(): # not payable
  return lastWinnerAddress

def getTotalWins(): # not payable
  return totalWins

def last_win_wei(): # not payable
  return last_win_wei

def getLastWinner(): # not payable
  return lastWinnerAddress

#
#  Regular functions
#

def stopGame(): # not payable
  if address(stor6.field_8) != caller:
      revert with 0, 'Sender not authorized.'
  uint8(stor6.field_0) = 0

def startGame(): # not payable
  if address(stor6.field_8) != caller:
      revert with 0, 'Sender not authorized.'
  uint8(stor6.field_0) = 1

def transferHouseEdge(uint256 amount) payable: 
  if address(stor6.field_8) != caller:
      revert with 0, 'Sender not authorized.'
  require amount <= house_edge
  require eth.balance(this.address) - amount > 0
  call address(stor6.field_8) with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  house_edge -= amount

def _fallback(?) payable: # default function
  require 1 == bool(uint8(stor6.field_0))
  require ext_code.size(caller) > 0 != 1
  require call.value / 10^15 == 9
  jackpot += 98 * call.value / 100
  house_edge += call.value / 100
  if address(stor6.field_8) != caller:
      totalTickets++
      if not totalTickets + 1 % 999:
          jackpot -= 80 * jackpot / 100
          lastWinnerAddress = caller
          last_win_wei = 0
          total_wins_count++
          totalWins += 80 * jackpot / 100
          call caller with:
             value 80 * jackpot / 100 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      else:
          if not sha3(block.number + totalTickets, block.hash(block.number)) % 3:
              if eth.balance(this.address) - house_edge >= 50 * jackpot / 100:
                  jackpot -= 50 * jackpot / 100
                  lastWinnerAddress = caller
                  last_win_wei = 50 * jackpot / 100
                  total_wins_count++
                  totalWins += 50 * jackpot / 100
                  call caller with:
                     value 50 * jackpot / 100 wei
                       gas 2300 * is_zero(value) wei
              else:
                  jackpot -= (50 * eth.balance(this.address)) - (50 * house_edge) / 100
                  lastWinnerAddress = caller
                  last_win_wei = (50 * eth.balance(this.address)) - (50 * house_edge) / 100
                  total_wins_count++
                  totalWins += (50 * eth.balance(this.address)) - (50 * house_edge) / 100
                  call caller with:
                     value (50 * eth.balance(this.address)) - (50 * house_edge) / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]


