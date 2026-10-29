# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenAddress is address at storage 1
  walletAddress is address at storage 2
  currentRate is uint256 at storage 3
  limitTokenForSale is uint256 at storage 4

def limitTokenForSale(): # not payable
  return limitTokenForSale

def wallet(): # not payable
  return walletAddress

def owner(): # not payable
  return owner

def currentRate(): # not payable
  return currentRate

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def changeRate(uint256 _rate): # not payable
  require caller == owner
  require _rate > 0
  currentRate = _rate
  log ChangeRate(
        address who=_rate,
        uint256 newrate=caller)

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  owner = newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)

def remainTokens(): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def getEther(uint256 amount): # not payable
  require caller == owner
  require amount <= eth.balance(this.address)
  call walletAddress with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log GetEther(uint256 _e=amount)

def finish(): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log FinishCrowdSale()

def _fallback(?) payable: # default function
  require call.value > 0
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not currentRate:
      require 0 <= ext_call.return_data[0]
  else:
      require currentRate
      require currentRate * call.value / currentRate == call.value
      require currentRate * call.value <= ext_call.return_data[0]
  if not currentRate:
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, 0
  else:
      require currentRate
      require currentRate * call.value / currentRate == call.value
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, currentRate * call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


