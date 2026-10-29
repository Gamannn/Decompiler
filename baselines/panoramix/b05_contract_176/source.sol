# Palkeoramix decompiler. 

def storage:
  balance is mapping of uint256 at storage 0
  time is mapping of uint256 at storage 1
  percentWithdraw is mapping of uint256 at storage 2
  allPercentWithdraw is mapping of uint256 at storage 3
  stepTime is uint256 at storage 4
  countOfInvestors is uint256 at storage 5
  ownerAddress is address at storage 6
  stor7 is uint256 at storage 7

def allPercentWithdraw(address _param1): # not payable
  return allPercentWithdraw[_param1]

def percentWithdraw(address _param1): # not payable
  return percentWithdraw[_param1]

def time(address _param1): # not payable
  return time[_param1]

def ownerAddress(): # not payable
  return ownerAddress

def balance(address _param1): # not payable
  return balance[_param1]

def countOfInvestors(): # not payable
  return countOfInvestors

def stepTime(): # not payable
  return stepTime

#
#  Regular functions
#

def percentRate(): # not payable
  if eth.balance(this.address) < 0:
      return 0
  return 24

def payoutAmount(): # not payable
  if eth.balance(this.address) < 0:
      if time[caller] <= block.timestamp:
          if stepTime:
              if not balance[caller]:
                  if percentWithdraw[caller] <= 0:
                      return -percentWithdraw[caller]
              else:
                  if not 0 / balance[caller]:
                      if percentWithdraw[caller] <= 0:
                          return -percentWithdraw[caller]
  else:
      if time[caller] <= block.timestamp:
          if stepTime:
              if not balance[caller]:
                  if percentWithdraw[caller] <= 0:
                      return -percentWithdraw[caller]
              else:
                  if 24 * balance[caller] / balance[caller] == 24:
                      if not 24 * balance[caller] / 1000:
                          if percentWithdraw[caller] <= 0:
                              return -percentWithdraw[caller]
                      else:
                          if block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime:
                              if percentWithdraw[caller] <= block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24:
                                  return ((block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller])
  revert

def _fallback(?) payable: # default function
  if call.value <= 0:
      if 0 >= balance[caller]:
          revert with 0, 'Address not found'
      require stepTime + time[caller] >= time[caller]
      if block.timestamp < stepTime + time[caller]:
          revert with 0, 'Too fast payout request'
      if not balance[caller]:
          if 0 <= allPercentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              require time[caller] <= block.timestamp
              require stepTime
              if eth.balance(this.address) < 0:
                  if balance[caller]:
                      require not 0 / balance[caller]
                  require percentWithdraw[caller] <= 0
                  require 0 >= percentWithdraw[caller]
                  percentWithdraw[caller] = 0
                  require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                  allPercentWithdraw[caller] -= percentWithdraw[caller]
                  call caller with:
                     value -percentWithdraw[caller] wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log Withdraw(
                        address user=caller,
                        uint256 amount=-percentWithdraw[caller])
              else:
                  if not balance[caller]:
                      require percentWithdraw[caller] <= 0
                      require 0 >= percentWithdraw[caller]
                      percentWithdraw[caller] = 0
                      require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                      allPercentWithdraw[caller] -= percentWithdraw[caller]
                      call caller with:
                         value -percentWithdraw[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-percentWithdraw[caller])
                  else:
                      require 24 * balance[caller] / balance[caller] == 24
                      if not 24 * balance[caller] / 1000:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] -= percentWithdraw[caller]
                          call caller with:
                             value -percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-percentWithdraw[caller])
                      else:
                          require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                          require percentWithdraw[caller] <= block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                          require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 >= percentWithdraw[caller]
                          percentWithdraw[caller] = block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                          require (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] = (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller]
                          call caller with:
                             value (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller])
      else:
          require 2 * balance[caller] / balance[caller] == 2
          if 2 * balance[caller] <= allPercentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              require time[caller] <= block.timestamp
              require stepTime
              if eth.balance(this.address) < 0:
                  if balance[caller]:
                      require not 0 / balance[caller]
                  require percentWithdraw[caller] <= 0
                  require 0 >= percentWithdraw[caller]
                  percentWithdraw[caller] = 0
                  require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                  allPercentWithdraw[caller] -= percentWithdraw[caller]
                  call caller with:
                     value -percentWithdraw[caller] wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log Withdraw(
                        address user=caller,
                        uint256 amount=-percentWithdraw[caller])
              else:
                  if not balance[caller]:
                      require percentWithdraw[caller] <= 0
                      require 0 >= percentWithdraw[caller]
                      percentWithdraw[caller] = 0
                      require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                      allPercentWithdraw[caller] -= percentWithdraw[caller]
                      call caller with:
                         value -percentWithdraw[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-percentWithdraw[caller])
                  else:
                      require 24 * balance[caller] / balance[caller] == 24
                      if not 24 * balance[caller] / 1000:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] -= percentWithdraw[caller]
                          call caller with:
                             value -percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-percentWithdraw[caller])
                      else:
                          require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                          require percentWithdraw[caller] <= block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                          require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 >= percentWithdraw[caller]
                          percentWithdraw[caller] = block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                          require (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] = (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller]
                          call caller with:
                             value (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller])
  else:
      if not balance[caller]:
          countOfInvestors++
      if balance[caller] > 0:
          require stepTime + time[caller] >= time[caller]
          if block.timestamp > stepTime + time[caller]:
              if 0 >= balance[caller]:
                  revert with 0, 'Address not found'
              require stepTime + time[caller] >= time[caller]
              if block.timestamp < stepTime + time[caller]:
                  revert with 0, 'Too fast payout request'
              if not balance[caller]:
                  if 0 <= allPercentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      require time[caller] <= block.timestamp
                      require stepTime
                      if eth.balance(this.address) < 0:
                          if balance[caller]:
                              require not 0 / balance[caller]
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] -= percentWithdraw[caller]
                          call caller with:
                             value -percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-percentWithdraw[caller])
                      else:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                              allPercentWithdraw[caller] -= percentWithdraw[caller]
                              call caller with:
                                 value -percentWithdraw[caller] wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=-percentWithdraw[caller])
                          else:
                              require 24 * balance[caller] / balance[caller] == 24
                              if not 24 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] -= percentWithdraw[caller]
                                  call caller with:
                                     value -percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=-percentWithdraw[caller])
                              else:
                                  require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                                  require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                                  require (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller]
                                  call caller with:
                                     value (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller])
              else:
                  require 2 * balance[caller] / balance[caller] == 2
                  if 2 * balance[caller] <= allPercentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      require time[caller] <= block.timestamp
                      require stepTime
                      if eth.balance(this.address) < 0:
                          if balance[caller]:
                              require not 0 / balance[caller]
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] -= percentWithdraw[caller]
                          call caller with:
                             value -percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-percentWithdraw[caller])
                      else:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                              allPercentWithdraw[caller] -= percentWithdraw[caller]
                              call caller with:
                                 value -percentWithdraw[caller] wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=-percentWithdraw[caller])
                          else:
                              require 24 * balance[caller] / balance[caller] == 24
                              if not 24 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require -percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] -= percentWithdraw[caller]
                                  call caller with:
                                     value -percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=-percentWithdraw[caller])
                              else:
                                  require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                                  require block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24
                                  require (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] + allPercentWithdraw[caller]
                                  call caller with:
                                     value (block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(block.timestamp - time[caller] / stepTime * 24 * balance[caller] / 1000 / 24) - percentWithdraw[caller])
              percentWithdraw[caller] = 0
      require call.value + balance[caller] >= balance[caller]
      balance[caller] += call.value
      time[caller] = block.timestamp
      if not call.value:
          call ownerAddress with:
               gas 2300 wei
      else:
          require stor7 * call.value / call.value == stor7
          call ownerAddress with:
             value stor7 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log Invest(
            address investor=caller,
            uint256 amount=call.value)


