# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenAddress is address at storage 1
  state is array of uint256 at storage 2
  startsAt is uint256 at storage 3
  endsAt is uint256 at storage 4
  tokenPerETH is uint256 at storage 5
  MAX_GOAL_EBC is uint256 at storage 6
  finalized is uint8 at storage 7
  tokensSold is uint256 at storage 8
  weiRaised is uint256 at storage 9
  investorCount is uint256 at storage 10
  investedAmountOf is mapping of uint256 at storage 11
  tokenAmountOf is mapping of uint256 at storage 12

def endsAt(): # not payable
  return endsAt

def investedAmountOf(address _param1): # not payable
  return investedAmountOf[_param1]

def TokenPerETH(): # not payable
  return tokenPerETH

def weiRaised(): # not payable
  return weiRaised

def MAX_GOAL_EBC(): # not payable
  return MAX_GOAL_EBC

def tokensSold(): # not payable
  return tokensSold

def owner(): # not payable
  return owner

def tokenAmountOf(address _param1): # not payable
  return tokenAmountOf[_param1]

def startsAt(): # not payable
  return startsAt

def finalized(): # not payable
  return bool(finalized)

def state(): # not payable
  return state[0 len state.length]

def investorCount(): # not payable
  return investorCount

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def kill(): # not payable
  require caller == owner
  selfdestruct(owner)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def setEndsAt(uint256 time): # not payable
  require caller == owner
  require not finalized
  require time >= block.timestamp
  endsAt = time
  log EndsAtChanged(uint256 newEndsAt=endsAt)

def setRate(uint256 _rate): # not payable
  require caller == owner
  require not finalized
  require _rate > 0
  log RateChanged(
        uint256 oldValue=tokenPerETH,
        uint256 newValue=_rate)
  tokenPerETH = _rate

def finalize(address receiver): # not payable
  require caller == owner
  require endsAt < block.timestamp
  finalized = 1
  require ext_code.size(tokenAddress)
  call tokenAddress.releaseTokenTransfer() with:
       gas gas_remaining wei
  require ext_call.success
  call receiver with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei

def buy() payable: 
  require not finalized
  require startsAt <= block.timestamp
  require endsAt > block.timestamp
  require tokensSold <= MAX_GOAL_EBC
  if not investedAmountOf[caller]:
      investorCount++
  investedAmountOf[caller] += call.value
  tokenAmountOf[caller] += call.value * tokenPerETH
  tokensSold += call.value * tokenPerETH
  weiRaised += call.value
  log Invested(
        address investor=caller,
        uint256 weiAmount=call.value,
        uint256 tokenAmount=call.value * tokenPerETH)
  require ext_code.size(tokenAddress)
  call tokenAddress.mintToken(address target, uint256 mintedAmount) with:
       gas gas_remaining wei
      args caller, call.value * tokenPerETH
  require ext_call.success

def _fallback(?) payable: # default function
  require not finalized
  require startsAt <= block.timestamp
  require endsAt > block.timestamp
  require tokensSold <= MAX_GOAL_EBC
  if not investedAmountOf[caller]:
      investorCount++
  investedAmountOf[caller] += call.value
  tokenAmountOf[caller] += call.value * tokenPerETH
  tokensSold += call.value * tokenPerETH
  weiRaised += call.value
  log Invested(
        address investor=caller,
        uint256 weiAmount=call.value,
        uint256 tokenAmount=call.value * tokenPerETH)
  require ext_code.size(tokenAddress)
  call tokenAddress.mintToken(address target, uint256 mintedAmount) with:
       gas gas_remaining wei
      args caller, call.value * tokenPerETH
  require ext_call.success


