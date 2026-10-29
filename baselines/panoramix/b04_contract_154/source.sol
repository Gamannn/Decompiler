# Palkeoramix decompiler. 

const marketingAddress = 0x2db7088799a5594a152c8dcf05976508e4eaa3e4

def storage:
  userDepositedWei is mapping of uint256 at storage 0
  userWithdrewWei is mapping of uint256 at storage 1
  userReferralsWei is mapping of uint256 at storage 2
  stor3 is mapping of uint256 at storage 3
  totalDepositedWei is uint256 at storage 4
  totalWithdrewWei is uint256 at storage 5

def totalWithdrewWei(): # not payable
  return totalWithdrewWei

def userDepositedWei(address _address): # not payable
  return userDepositedWei[address(_address)]

def totalDepositedWei(): # not payable
  return totalDepositedWei

def userReferralsWei(address _address): # not payable
  return userReferralsWei[address(_address)]

def userWithdrewWei(address _address): # not payable
  return userWithdrewWei[address(_address)]

#
#  Regular functions
#

def userDividendsWei(address _address): # not payable
  if not userDepositedWei[address(_address)]:
      return 0
  require userDepositedWei[address(_address)]
  require 4 * userDepositedWei[address(_address)] / userDepositedWei[address(_address)] == 4
  if not 4 * userDepositedWei[address(_address)] / 100:
      return 0
  require 4 * userDepositedWei[address(_address)] / 100
  require (block.number * 4 * userDepositedWei[address(_address)] / 100) - (stor3[address(_address)] * 4 * userDepositedWei[address(_address)] / 100) / 4 * userDepositedWei[address(_address)] / 100 == block.number - stor3[address(_address)]
  return ((block.number * 4 * userDepositedWei[address(_address)] / 100) - (stor3[address(_address)] * 4 * userDepositedWei[address(_address)] / 100) / 5900)

def _fallback(?) payable: # default function
  if not call.value:
      call 0x2db7088799a5594a152c8dcf05976508e4eaa3e4 with:
           gas 2300 wei
  else:
      require call.value
      require 15 * call.value / call.value == 15
      call 0x2db7088799a5594a152c8dcf05976508e4eaa3e4 with:
         value 15 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if userDepositedWei[caller]:
      if not userDepositedWei[caller]:
          call caller with:
               gas 2300 wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require totalWithdrewWei >= totalWithdrewWei
      else:
          require userDepositedWei[caller]
          require 4 * userDepositedWei[caller] / userDepositedWei[caller] == 4
          if not 4 * userDepositedWei[caller] / 100:
              call caller with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require totalWithdrewWei >= totalWithdrewWei
          else:
              require 4 * userDepositedWei[caller] / 100
              require (block.number * 4 * userDepositedWei[caller] / 100) - (stor3[caller] * 4 * userDepositedWei[caller] / 100) / 4 * userDepositedWei[caller] / 100 == block.number - stor3[caller]
              call caller with:
                 value (block.number * 4 * userDepositedWei[caller] / 100) - (stor3[caller] * 4 * userDepositedWei[caller] / 100) / 5900 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              userWithdrewWei[caller] += (block.number * 4 * userDepositedWei[caller] / 100) - (stor3[caller] * 4 * userDepositedWei[caller] / 100) / 5900
              require totalWithdrewWei + ((block.number * 4 * userDepositedWei[caller] / 100) - (stor3[caller] * 4 * userDepositedWei[caller] / 100) / 5900) >= totalWithdrewWei
              totalWithdrewWei += (block.number * 4 * userDepositedWei[caller] / 100) - (stor3[caller] * 4 * userDepositedWei[caller] / 100) / 5900
  mem[128 len calldata.size] = call.data[0 len calldata.size]
  if not call.value:
      if mem[128 len 20] > 0:
          if mem[128 len 20] != caller:
              call mem[128 len 20] with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
  else:
      require call.value
      require 4 * call.value / call.value == 4
      if mem[128 len 20] > 0:
          if mem[128 len 20] != caller:
              call mem[128 len 20] with:
                 value 4 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              userReferralsWei[mem[128 len 20]] += 4 * call.value / 100
  stor3[caller] = block.number
  userDepositedWei[caller] += call.value
  require totalDepositedWei + call.value >= totalDepositedWei
  totalDepositedWei += call.value


