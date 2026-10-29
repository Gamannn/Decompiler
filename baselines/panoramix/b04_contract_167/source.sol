# Palkeoramix decompiler. 
#
#  I failed with these: 
#  - play()
#  All the rest is below.
#

const ethBalance = eth.balance(this.address)
const winnersPot = (eth.balance(this.address) / 2)

def storage:
  stor0 is address at storage 0
  currentBetLimit is uint256 at storage 1
  currentDifficulty is uint256 at storage 2
  stor4 is address at storage 4
  stor5 is mapping of uint256 at storage 5
  stor6 is mapping of uint256 at storage 6
  stor7 is uint8 at storage 7
  stor8 is uint256 at storage 8

def currentDifficulty(): # not payable
  return currentDifficulty

def currentBetLimit(): # not payable
  return currentBetLimit

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def OpenToThePublic(): # not payable
  require caller == stor4
  stor7 = 1

def hasPlayerWagered(address player): # not payable
  if stor6[address(player)] <= 0:
      return 0
  return 1

def AdjustBetAmounts(uint256 amount): # not payable
  require caller == stor4
  currentBetLimit = amount
  log BetLimitChanged(uint256 currentBetLimit=currentBetLimit)

def AdjustDifficulty(uint256 amount): # not payable
  require caller == stor4
  currentDifficulty = amount
  log DifficultyChanged(uint256 currentDifficulty=currentDifficulty)

def wager() payable: 
  require stor7
  require caller == tx.origin
  require call.value == currentBetLimit
  stor5[caller] = block.number
  stor6[caller] = call.value
  log Wager(
        uint256 amount=call.value,
        address depositer=caller)

def donate() payable: 
  require stor7
  call stor0 with:
     funct Mask(32, 224, sha3('donate()')) >> 224
     value call.value wei
       gas gas_remaining wei
  stor8 += call.value
  log Donate(
        uint256 amount=call.value,
        address paidTo=stor0,
        address donator=caller)

def transferAnyERC20Token(address _tokenAddress, address _to, uint256 _amount): # not payable
  require caller == stor4
  require ext_code.size(_tokenAddress)
  call _tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_to), _amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])


