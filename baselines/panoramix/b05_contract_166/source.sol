# Palkeoramix decompiler. 

def storage:
  userDeposit is mapping of uint256 at storage 0
  userTime is mapping of uint256 at storage 1
  userWithdraw is mapping of uint256 at storage 2
  projectWalletAddress is address at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  chargingTime is uint256 at storage 6
  percentDay is uint256 at storage 7
  countOfInvestments is uint256 at storage 8
  maxInvest is uint256 at storage 9

def userWithdraw(address _param1): # not payable
  return userWithdraw[_param1]

def maxInvest(): # not payable
  return maxInvest

def chargingTime(): # not payable
  return chargingTime

def percentDay(): # not payable
  return percentDay

def userTime(address _param1): # not payable
  return userTime[_param1]

def projectWallet(): # not payable
  return projectWalletAddress

def countOfInvestments(): # not payable
  return countOfInvestments

def userDeposit(address _param1): # not payable
  return userDeposit[_param1]

#
#  Regular functions
#

def payoutAmount(): # not payable
  if not userDeposit[caller]:
      require userTime[caller] <= block.timestamp
      require chargingTime > 0
      require chargingTime
      return 0
  require percentDay * userDeposit[caller] / userDeposit[caller] == percentDay
  require userTime[caller] <= block.timestamp
  require chargingTime > 0
  require chargingTime
  if not percentDay * userDeposit[caller] / 100000:
      return 0
  require block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 / percentDay * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / chargingTime
  return (block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000)

def _fallback(?) payable: # default function
  if 111 * 10^12 == call.value:
      if 0 >= userDeposit[caller]:
          revert with 0, 'Deposit not found'
      if not userDeposit[caller]:
          require userWithdraw[caller] <= userDeposit[caller]
          require 0 <= userDeposit[caller] - userWithdraw[caller]
          if userDeposit[caller] - userWithdraw[caller] >= userDeposit[caller]:
              revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'You have already repaid your deposit'
          userDeposit[caller] = 0
          userTime[caller] = 0
          userWithdraw[caller] = 0
          call caller with:
             value userDeposit[caller] - userWithdraw[caller] wei
               gas 2300 * is_zero(value) wei
      else:
          require stor5 * userDeposit[caller] / userDeposit[caller] == stor5
          require userWithdraw[caller] <= userDeposit[caller]
          require stor5 * userDeposit[caller] / 100 <= userDeposit[caller] - userWithdraw[caller]
          if userDeposit[caller] - userWithdraw[caller] - (stor5 * userDeposit[caller] / 100) >= userDeposit[caller]:
              revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'You have already repaid your deposit'
          userDeposit[caller] = 0
          userTime[caller] = 0
          userWithdraw[caller] = 0
          call caller with:
             value userDeposit[caller] - userWithdraw[caller] - (stor5 * userDeposit[caller] / 100) wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      if call.value > maxInvest:
          revert with 0, 'Excess max invest'
      if call.value <= 0:
          if 0 >= userDeposit[caller]:
              revert with 0, 'Deposit not found'
          require chargingTime + userTime[caller] >= userTime[caller]
          if block.timestamp < chargingTime + userTime[caller]:
              revert with 0, 'Deposit not found'
          if not userDeposit[caller]:
              if 0 <= userWithdraw[caller]:
                  userDeposit[caller] = 0
                  userTime[caller] = 0
                  userWithdraw[caller] = 0
              else:
                  if not userDeposit[caller]:
                      require userTime[caller] <= block.timestamp
                      require chargingTime > 0
                      require chargingTime
                      userTime[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                  else:
                      require percentDay * userDeposit[caller] / userDeposit[caller] == percentDay
                      require userTime[caller] <= block.timestamp
                      require chargingTime > 0
                      require chargingTime
                      if not percentDay * userDeposit[caller] / 100000:
                          userTime[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                      else:
                          require block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 / percentDay * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / chargingTime
                          userTime[caller] = block.timestamp
                          userWithdraw[caller] += block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000
                          call caller with:
                             value block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 wei
                               gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
          else:
              require stor4 * userDeposit[caller] / userDeposit[caller] == stor4
              if stor4 * userDeposit[caller] / 100 <= userWithdraw[caller]:
                  userDeposit[caller] = 0
                  userTime[caller] = 0
                  userWithdraw[caller] = 0
              else:
                  if not userDeposit[caller]:
                      require userTime[caller] <= block.timestamp
                      require chargingTime > 0
                      require chargingTime
                      userTime[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                  else:
                      require percentDay * userDeposit[caller] / userDeposit[caller] == percentDay
                      require userTime[caller] <= block.timestamp
                      require chargingTime > 0
                      require chargingTime
                      if not percentDay * userDeposit[caller] / 100000:
                          userTime[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                      else:
                          require block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 / percentDay * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / chargingTime
                          userTime[caller] = block.timestamp
                          userWithdraw[caller] += block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000
                          call caller with:
                             value block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 wei
                               gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
      else:
          if not userDeposit[caller]:
              countOfInvestments++
          if userDeposit[caller] > 0:
              require chargingTime + userTime[caller] >= userTime[caller]
              if block.timestamp > chargingTime + userTime[caller]:
                  if 0 >= userDeposit[caller]:
                      revert with 0, 'Deposit not found'
                  require chargingTime + userTime[caller] >= userTime[caller]
                  if block.timestamp < chargingTime + userTime[caller]:
                      revert with 0, 'Deposit not found'
                  if not userDeposit[caller]:
                      if 0 <= userWithdraw[caller]:
                          userDeposit[caller] = 0
                          userTime[caller] = 0
                          userWithdraw[caller] = 0
                      else:
                          if not userDeposit[caller]:
                              require userTime[caller] <= block.timestamp
                              require chargingTime > 0
                              require chargingTime
                              userTime[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                          else:
                              require percentDay * userDeposit[caller] / userDeposit[caller] == percentDay
                              require userTime[caller] <= block.timestamp
                              require chargingTime > 0
                              require chargingTime
                              if not percentDay * userDeposit[caller] / 100000:
                                  userTime[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                              else:
                                  require block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 / percentDay * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / chargingTime
                                  userTime[caller] = block.timestamp
                                  userWithdraw[caller] += block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000
                                  call caller with:
                                     value block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                  else:
                      require stor4 * userDeposit[caller] / userDeposit[caller] == stor4
                      if stor4 * userDeposit[caller] / 100 <= userWithdraw[caller]:
                          userDeposit[caller] = 0
                          userTime[caller] = 0
                          userWithdraw[caller] = 0
                      else:
                          if not userDeposit[caller]:
                              require userTime[caller] <= block.timestamp
                              require chargingTime > 0
                              require chargingTime
                              userTime[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                          else:
                              require percentDay * userDeposit[caller] / userDeposit[caller] == percentDay
                              require userTime[caller] <= block.timestamp
                              require chargingTime > 0
                              require chargingTime
                              if not percentDay * userDeposit[caller] / 100000:
                                  userTime[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                              else:
                                  require block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 / percentDay * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / chargingTime
                                  userTime[caller] = block.timestamp
                                  userWithdraw[caller] += block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000
                                  call caller with:
                                     value block.timestamp - userTime[caller] / chargingTime * percentDay * userDeposit[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
          require call.value + userDeposit[caller] >= userDeposit[caller]
          userDeposit[caller] += call.value
          userTime[caller] = block.timestamp
          if not call.value:
              call projectWalletAddress with:
                   gas 2300 wei
          else:
              require stor5 * call.value / call.value == stor5
              call projectWalletAddress with:
                 value stor5 * call.value / 100 wei
                   gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]


