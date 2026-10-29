# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokensPerETH is uint256 at storage 1
  tokenRewardAddress is address at storage 2

def tokenReward(): # not payable
  return tokenRewardAddress

def owner(): # not payable
  return owner

def TokensPerETH(): # not payable
  return tokensPerETH

#
#  Regular functions
#

def destroy(): # not payable
  require owner == caller
  selfdestruct(owner)

def changeEtherPrice(uint256 newEtherPrice): # not payable
  require owner == caller
  tokensPerETH = 150 * newEtherPrice / 125

def transferOwnership(address newOwner): # not payable
  require owner == caller
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def withdrawTokens(address _tokenAddy, uint256 _amount): # not payable
  require owner == caller
  require ext_code.size(_tokenAddy)
  call _tokenAddy.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, _amount
  require ext_call.success

def withdraw(uint256 amount): # not payable
  require owner == caller
  call owner with:
     value 10^16 * amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log FundTransfer(
        address backer=owner,
        uint256 amount=10^16 * amount,
        bool isContribution=0)

def _fallback(?) payable: # default function
  require call.value
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, call.value * tokensPerETH
  require ext_call.success
  log FundTransfer(
        address backer=caller,
        uint256 amount=call.value,
        bool isContribution=1)


