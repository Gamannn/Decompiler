# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  pendingOwner is address at storage 1
  winners is mapping of address at storage 2
  balances is mapping of uint256 at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  walletAddress is address at storage 7
  jackpotAddress is address at storage 8

def getRoundBalance(uint256 _round): # not payable
  require calldata.size - 4 >= 32
  return balances[_round]

def balances(uint256 arg0): # not payable
  require calldata.size - 4 >= 32
  return balances[arg0]

def wallet(): # not payable
  return walletAddress

def jackpot(): # not payable
  return jackpotAddress

def owner(): # not payable
  return owner

def winners(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  return winners[_param1]

def pendingOwner(): # not payable
  return pendingOwner

#
#  Regular functions
#

def changeRoundTime(uint256 _time): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  stor6 = _time

def getCurrentRound(): # not payable
  require stor5 <= block.timestamp
  require stor6
  return (block.timestamp - stor5 / stor6)

def changeWallet(address _wallet): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  walletAddress = _wallet

def changeStartTime(uint256 _startTime): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  stor5 = _startTime

def changeJackpot(address _jackpot): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  jackpotAddress = _jackpot

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  pendingOwner = newOwner

def getRoundByTime(uint256 _time): # not payable
  require calldata.size - 4 >= 32
  require stor5 <= _time
  require stor6
  return (_time - stor5 / stor6)

def getWinner(uint256 _round): # not payable
  require calldata.size - 4 >= 32
  if not winners[_round]:
      return owner
  return winners[_round]

def claimOwnership(): # not payable
  require caller == pendingOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=pendingOwner)
  owner = pendingOwner
  pendingOwner = 0

def getGain(uint256 _id): # not payable
  require calldata.size - 4 >= 32
  require stor5 <= block.timestamp
  require stor6
  require _id < block.timestamp - stor5 / stor6
  if not winners[_id]:
      require caller == owner
  else:
      require caller == winners[_id]
  balances[_id] = 0
  call caller with:
     value balances[_id] wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def _fallback(?) payable: # default function
  require call.value >= stor4
  require stor5 <= block.timestamp
  require stor6
  if not call.value:
      if not call.value:
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              balances[block.timestamp - stor5 / stor6] += call.value
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      else:
          require 15 * call.value / call.value == 15
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (2 * 15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call walletAddress with:
           gas 2300 wei
  else:
      require 20 * call.value / call.value == 20
      if not call.value:
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      else:
          require 15 * call.value / call.value == 15
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = caller
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (2 * 15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call walletAddress with:
         value 20 * call.value / 100 wei
           gas 2300 * is_zero(value) wei

def setBet(address _player) payable: 
  require calldata.size - 4 >= 32
  require call.value >= stor4
  require stor5 <= block.timestamp
  require stor6
  if not call.value:
      if not call.value:
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              balances[block.timestamp - stor5 / stor6] += call.value
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      else:
          require 15 * call.value / call.value == 15
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (2 * 15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call walletAddress with:
           gas 2300 wei
  else:
      require 20 * call.value / call.value == 20
      if not call.value:
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      else:
          require 15 * call.value / call.value == 15
          if not call.value:
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 0 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                   gas 2300 wei
          else:
              require 15 * call.value / call.value == 15
              winners[block.timestamp - stor5 / stor6] = _player
              require call.value + balances[block.timestamp - stor5 / stor6] >= balances[block.timestamp - stor5 / stor6]
              require 20 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6]
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100)
              require 15 * call.value / 100 <= call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (15 * call.value / 100)
              balances[block.timestamp - stor5 / stor6] = call.value + balances[block.timestamp - stor5 / stor6] - (20 * call.value / 100) - (2 * 15 * call.value / 100)
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              require (15 * call.value / 100) + balances[(block.timestamp - stor5 / stor6) + 1] >= balances[(block.timestamp - stor5 / stor6) + 1]
              require (block.timestamp - stor5 / stor6) + 1 >= block.timestamp - stor5 / stor6
              balances[(block.timestamp - stor5 / stor6) + 1] += 15 * call.value / 100
              call jackpotAddress with:
                 value 15 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call walletAddress with:
         value 20 * call.value / 100 wei
           gas 2300 * is_zero(value) wei


