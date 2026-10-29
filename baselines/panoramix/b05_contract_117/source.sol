# Palkeoramix decompiler. 

def storage:
  beneficiaryAddress is address at storage 0
  fundingGoal is uint256 at storage 1
  amountRaised is uint256 at storage 2
  deadline is uint256 at storage 3
  priceT1 is uint256 at storage 4
  priceT2 is uint256 at storage 5
  priceT3 is uint256 at storage 6
  priceT4 is uint256 at storage 7
  startDate is uint256 at storage 8
  tokenRewardAddress is address at storage 9
  balanceOf is mapping of uint256 at storage 10
  stor11 is uint8 at storage 11
  stor11 is uint8 at storage 11 offset 8
  stor11 is uint256 at storage 11 offset 8

def startDate(): # not payable
  return startDate

def deadline(): # not payable
  return deadline

def beneficiary(): # not payable
  return beneficiaryAddress

def priceT2(): # not payable
  return priceT2

def tokenReward(): # not payable
  return tokenRewardAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def fundingGoal(): # not payable
  return fundingGoal

def amountRaised(): # not payable
  return amountRaised

def priceT1(): # not payable
  return priceT1

def priceT4(): # not payable
  return priceT4

def priceT3(): # not payable
  return priceT3

#
#  Regular functions
#

def checkGoalReached(): # not payable
  if block.timestamp >= deadline:
      if amountRaised >= fundingGoal:
          uint8(stor11.field_0) = 1
          log GoalReached(
                address recipient=beneficiaryAddress,
                uint256 totalAmountRaised=amountRaised)
      Mask(248, 0, stor11.field_8) = 1

def _fallback(?) payable: # default function
  require not uint8(stor11.field_8)
  balanceOf[caller] += call.value
  amountRaised += call.value
  if startDate + (168 * 24 * 3600) <= block.timestamp:
      require priceT4
      require ext_code.size(tokenRewardAddress)
      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, 10^18 * call.value / priceT4
  else:
      if startDate + (336 * 24 * 3600) <= block.timestamp:
          require priceT3
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, 10^18 * call.value / priceT3
      else:
          if startDate + (2160 * 24 * 3600) > block.timestamp:
              require priceT1
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, 10^18 * call.value / priceT1
          else:
              require priceT2
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, 10^18 * call.value / priceT2
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log FundTransfer(
        address backer=caller,
        uint256 amount=call.value,
        bool isContribution=1)

def safeWithdrawal(): # not payable
  if block.timestamp >= deadline:
      if uint8(stor11.field_0):
          if beneficiaryAddress == caller:
              call beneficiaryAddress with:
                 value amountRaised wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  uint8(stor11.field_0) = 0
              else:
                  log FundTransfer(
                        address backer=beneficiaryAddress,
                        uint256 amount=amountRaised,
                        bool isContribution=0)
      else:
          balanceOf[caller] = 0
          if balanceOf[caller] <= 0:
              if uint8(stor11.field_0):
                  if beneficiaryAddress == caller:
                      call beneficiaryAddress with:
                         value amountRaised wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          uint8(stor11.field_0) = 0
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
              if uint8(stor11.field_0):
                  if beneficiaryAddress == caller:
                      call beneficiaryAddress with:
                         value amountRaised wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          uint8(stor11.field_0) = 0
                      else:
                          log FundTransfer(
                                address backer=beneficiaryAddress,
                                uint256 amount=amountRaised,
                                bool isContribution=0)


