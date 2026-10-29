# Palkeoramix decompiler. 

def storage:
  beneficiaryAddress is address at storage 0
  fundingGoal is uint256 at storage 1
  amountRaised is uint256 at storage 2
  deadline is uint256 at storage 3
  price is uint256 at storage 4
  tokenRewardAddress is address at storage 5
  balanceOf is mapping of uint256 at storage 6
  stor7 is uint8 at storage 7
  stor7 is uint8 at storage 7 offset 8
  stor7 is uint256 at storage 7 offset 8

def deadline(): # not payable
  return deadline

def beneficiary(): # not payable
  return beneficiaryAddress

def tokenReward(): # not payable
  return tokenRewardAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def fundingGoal(): # not payable
  return fundingGoal

def amountRaised(): # not payable
  return amountRaised

def price(): # not payable
  return price

#
#  Regular functions
#

def checkGoalReached(): # not payable
  if block.timestamp >= deadline:
      if amountRaised >= fundingGoal:
          uint8(stor7.field_0) = 1
          log GoalReached(
                address recipient=beneficiaryAddress,
                uint256 totalAmountRaised=amountRaised)
      Mask(248, 0, stor7.field_8) = 1

def _fallback(?) payable: # default function
  require not uint8(stor7.field_8)
  balanceOf[caller] += call.value
  amountRaised += call.value
  require price
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, call.value / price
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log FundTransfer(
        address backer=caller,
        uint256 amount=call.value,
        bool isContribution=1)

def safeWithdrawal(): # not payable
  if block.timestamp >= deadline:
      if uint8(stor7.field_0):
          if beneficiaryAddress == caller:
              call beneficiaryAddress with:
                 value amountRaised wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  uint8(stor7.field_0) = 0
              else:
                  log FundTransfer(
                        address backer=beneficiaryAddress,
                        uint256 amount=amountRaised,
                        bool isContribution=0)
      else:
          balanceOf[caller] = 0
          if balanceOf[caller] <= 0:
              if uint8(stor7.field_0):
                  if beneficiaryAddress == caller:
                      call beneficiaryAddress with:
                         value amountRaised wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          uint8(stor7.field_0) = 0
                      else:
                          log FundTransfer(
                                address backer=beneficiaryAddress,
                                uint256 amount=amountRaised,
                                bool isContribution=0)
          else:
              call caller with:
                 value balanceOf[caller] wei
                   gas 2300 * is_zero(value) wei
              if ext_call.success:
                  log FundTransfer(
                        address backer=caller,
                        uint256 amount=balanceOf[caller],
                        bool isContribution=0)
              if uint8(stor7.field_0):
                  if beneficiaryAddress == caller:
                      call beneficiaryAddress with:
                         value amountRaised wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          uint8(stor7.field_0) = 0
                      else:
                          log FundTransfer(
                                address backer=beneficiaryAddress,
                                uint256 amount=amountRaised,
                                bool isContribution=0)


