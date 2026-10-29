# Palkeoramix decompiler. 

def storage:
  beneficiaryAddress is address at storage 0
  tokenBalance is uint256 at storage 1
  amountRaised is uint256 at storage 2
  deadline is uint256 at storage 3
  stor4 is uint256 at storage 4
  stor6 is uint256 at storage 6
  tokenRewardAddress is address at storage 7
  balanceOf is mapping of uint256 at storage 8

def deadline(): # not payable
  return deadline

def beneficiary(): # not payable
  return beneficiaryAddress

def tokenReward(): # not payable
  return tokenRewardAddress

def balanceOf(address account): # not payable
  return balanceOf[account]

def amountRaised(): # not payable
  return amountRaised

def tokenBalance(): # not payable
  return tokenBalance

#
#  Regular functions
#

def safeWithdrawal(): # not payable
  if block.timestamp >= deadline:
      call beneficiaryAddress with:
         value amountRaised wei
           gas 2300 * is_zero(value) wei
      if ext_call.success:
          log FundTransfer(
                address backer=beneficiaryAddress,
                uint256 amount=amountRaised,
                bool isContribution=0)
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.balanceOf(address account) with:
               gas gas_remaining - 710 wei
              args this.address
          require ext_call.success
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args beneficiaryAddress, ext_call.return_data[0]
          require ext_call.success
          tokenBalance = 0

def _fallback(?) payable: # default function
  if block.timestamp <= deadline:
      balanceOf[caller] += call.value
      amountRaised += call.value
      require stor4
      if block.timestamp > stor6 + (168 * 24 * 3600):
          require 3 * 10^18 / stor4
          require call.value / 3 * 10^18 / stor4 <= tokenBalance
          tokenBalance -= call.value / 3 * 10^18 / stor4
          require tokenBalance >= 0
          require 3 * 10^18 / stor4
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args caller, 10^18 * call.value / 3 * 10^18 / stor4
      else:
          require 2 * 10^18 / stor4
          require call.value / 2 * 10^18 / stor4 <= tokenBalance
          tokenBalance -= call.value / 2 * 10^18 / stor4
          require tokenBalance >= 0
          require 2 * 10^18 / stor4
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args caller, 10^18 * call.value / 2 * 10^18 / stor4
      require ext_call.success
      log FundTransfer(
            address backer=caller,
            uint256 amount=call.value,
            bool isContribution=1)


