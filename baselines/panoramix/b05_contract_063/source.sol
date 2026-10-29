# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  amountRaised is uint256 at storage 1
  amountRaisedPhase is uint256 at storage 2
  price is uint256 at storage 3
  tokenRewardAddress is address at storage 4
  balanceOf is mapping of uint256 at storage 5

def tokenReward(): # not payable
  return tokenRewardAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def amountRaised(): # not payable
  return amountRaised

def owner(): # not payable
  return owner

def price(): # not payable
  return price

def amountRaisedPhase(): # not payable
  return amountRaisedPhase

#
#  Regular functions
#

def destroy(): # not payable
  require owner == caller
  selfdestruct(owner)

def destroyAndSend(address _recipient): # not payable
  require owner == caller
  selfdestruct(_recipient)

def safeWithdrawal(): # not payable
  require owner == caller
  amountRaisedPhase = 0
  log FundTransfer(
        address backer=owner,
        uint256 amount=amountRaisedPhase,
        bool isContribution=0)
  call owner with:
     value amountRaisedPhase wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def _fallback(?) payable: # default function
  require call.value + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += call.value
  require call.value + amountRaised >= amountRaised
  amountRaised += call.value
  require call.value + amountRaisedPhase >= amountRaisedPhase
  amountRaisedPhase += call.value
  if call.value:
      require call.value
      require 10000 * call.value / call.value == 10000
  require price
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, 10000 * call.value / price
  require ext_call.success
  log FundTransfer(
        address backer=caller,
        uint256 amount=call.value,
        bool isContribution=1)


