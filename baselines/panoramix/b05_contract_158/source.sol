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
  if eth.balance(this.address) < 1000 * 10^18:
      return 60
  if eth.balance(this.address) < 2500 * 10^18:
      return 72
  if eth.balance(this.address) >= 5000 * 10^18:
      return 90
  return 84

def payoutAmount(): # not payable
  if eth.balance(this.address) < 1000 * 10^18:
      if time[caller] <= block.timestamp:
          if stepTime:
              if not balance[caller]:
                  if percentWithdraw[caller] <= 0:
                      return -percentWithdraw[caller]
              else:
                  if balance[caller]:
                      if 60 * balance[caller] / balance[caller] == 60:
                          if not 60 * balance[caller] / 1000:
                              if percentWithdraw[caller] <= 0:
                                  return -percentWithdraw[caller]
                          else:
                              if 60 * balance[caller] / 1000:
                                  if 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 60 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime:
                                      if percentWithdraw[caller] <= 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24:
                                          return ((60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
  else:
      if eth.balance(this.address) < 2500 * 10^18:
          if time[caller] <= block.timestamp:
              if stepTime:
                  if not balance[caller]:
                      if percentWithdraw[caller] <= 0:
                          return -percentWithdraw[caller]
                  else:
                      if balance[caller]:
                          if 72 * balance[caller] / balance[caller] == 72:
                              if not 72 * balance[caller] / 1000:
                                  if percentWithdraw[caller] <= 0:
                                      return -percentWithdraw[caller]
                              else:
                                  if 72 * balance[caller] / 1000:
                                      if 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 72 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime:
                                          if percentWithdraw[caller] <= 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24:
                                              return ((72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
      else:
          if eth.balance(this.address) >= 5000 * 10^18:
              if time[caller] <= block.timestamp:
                  if stepTime:
                      if not balance[caller]:
                          if percentWithdraw[caller] <= 0:
                              return -percentWithdraw[caller]
                      else:
                          if balance[caller]:
                              if 90 * balance[caller] / balance[caller] == 90:
                                  if not 90 * balance[caller] / 1000:
                                      if percentWithdraw[caller] <= 0:
                                          return -percentWithdraw[caller]
                                  else:
                                      if 90 * balance[caller] / 1000:
                                          if 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 90 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime:
                                              if percentWithdraw[caller] <= 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24:
                                                  return ((90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
          else:
              if time[caller] <= block.timestamp:
                  if stepTime:
                      if not balance[caller]:
                          if percentWithdraw[caller] <= 0:
                              return -percentWithdraw[caller]
                      else:
                          if balance[caller]:
                              if 84 * balance[caller] / balance[caller] == 84:
                                  if not 84 * balance[caller] / 1000:
                                      if percentWithdraw[caller] <= 0:
                                          return -percentWithdraw[caller]
                                  else:
                                      if 84 * balance[caller] / 1000:
                                          if 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 84 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime:
                                              if percentWithdraw[caller] <= 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24:
                                                  return ((84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
  revert

def _fallback(?) payable: # default function
  if call.value <= 0:
      if balance[caller] <= 0:
          revert with 0, 'Address not found'
      require time[caller] + stepTime >= time[caller]
      if block.timestamp < time[caller] + stepTime:
          revert with 0, 'Too fast payout request'
      if not balance[caller]:
          if 0 <= allPercentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              require time[caller] <= block.timestamp
              require stepTime
              if eth.balance(this.address) < 1000 * 10^18:
                  if not balance[caller]:
                      require percentWithdraw[caller] <= 0
                      require 0 >= percentWithdraw[caller]
                      percentWithdraw[caller] = 0
                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                      require balance[caller]
                      require 60 * balance[caller] / balance[caller] == 60
                      if not 60 * balance[caller] / 1000:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                          require 60 * balance[caller] / 1000
                          require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 60 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                          require percentWithdraw[caller] <= 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                          require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                          require allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                          call caller with:
                             value (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
              else:
                  if eth.balance(this.address) < 2500 * 10^18:
                      if not balance[caller]:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                          require balance[caller]
                          require 72 * balance[caller] / balance[caller] == 72
                          if not 72 * balance[caller] / 1000:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require 72 * balance[caller] / 1000
                              require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 72 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                              require percentWithdraw[caller] <= 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                              require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                              require allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                              allPercentWithdraw[caller] = allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                              call caller with:
                                 value (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=(72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                  else:
                      if eth.balance(this.address) >= 5000 * 10^18:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 90 * balance[caller] / balance[caller] == 90
                              if not 90 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 90 * balance[caller] / 1000
                                  require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 90 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                      else:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 84 * balance[caller] / balance[caller] == 84
                              if not 84 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 84 * balance[caller] / 1000
                                  require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 84 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
      else:
          require balance[caller]
          require 2 * balance[caller] / balance[caller] == 2
          if 2 * balance[caller] <= allPercentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              require time[caller] <= block.timestamp
              require stepTime
              if eth.balance(this.address) < 1000 * 10^18:
                  if not balance[caller]:
                      require percentWithdraw[caller] <= 0
                      require 0 >= percentWithdraw[caller]
                      percentWithdraw[caller] = 0
                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                      require balance[caller]
                      require 60 * balance[caller] / balance[caller] == 60
                      if not 60 * balance[caller] / 1000:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                          require 60 * balance[caller] / 1000
                          require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 60 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                          require percentWithdraw[caller] <= 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                          require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                          require allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                          call caller with:
                             value (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
              else:
                  if eth.balance(this.address) < 2500 * 10^18:
                      if not balance[caller]:
                          require percentWithdraw[caller] <= 0
                          require 0 >= percentWithdraw[caller]
                          percentWithdraw[caller] = 0
                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                          require balance[caller]
                          require 72 * balance[caller] / balance[caller] == 72
                          if not 72 * balance[caller] / 1000:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require 72 * balance[caller] / 1000
                              require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 72 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                              require percentWithdraw[caller] <= 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                              require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                              require allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                              allPercentWithdraw[caller] = allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                              call caller with:
                                 value (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=(72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                  else:
                      if eth.balance(this.address) >= 5000 * 10^18:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 90 * balance[caller] / balance[caller] == 90
                              if not 90 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 90 * balance[caller] / 1000
                                  require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 90 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                      else:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 84 * balance[caller] / balance[caller] == 84
                              if not 84 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 84 * balance[caller] / 1000
                                  require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 84 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
  else:
      if not balance[caller]:
          countOfInvestors++
      if balance[caller] > 0:
          require time[caller] + stepTime >= time[caller]
          if block.timestamp > time[caller] + stepTime:
              if balance[caller] <= 0:
                  revert with 0, 'Address not found'
              require time[caller] + stepTime >= time[caller]
              if block.timestamp < time[caller] + stepTime:
                  revert with 0, 'Too fast payout request'
              if not balance[caller]:
                  if 0 <= allPercentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      require time[caller] <= block.timestamp
                      require stepTime
                      if eth.balance(this.address) < 1000 * 10^18:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 60 * balance[caller] / balance[caller] == 60
                              if not 60 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 60 * balance[caller] / 1000
                                  require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 60 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                      else:
                          if eth.balance(this.address) < 2500 * 10^18:
                              if not balance[caller]:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require balance[caller]
                                  require 72 * balance[caller] / balance[caller] == 72
                                  if not 72 * balance[caller] / 1000:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require 72 * balance[caller] / 1000
                                      require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 72 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                      require percentWithdraw[caller] <= 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                      require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                      require allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                      allPercentWithdraw[caller] = allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                      call caller with:
                                         value (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=(72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                          else:
                              if eth.balance(this.address) >= 5000 * 10^18:
                                  if not balance[caller]:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require balance[caller]
                                      require 90 * balance[caller] / balance[caller] == 90
                                      if not 90 * balance[caller] / 1000:
                                          require percentWithdraw[caller] <= 0
                                          require 0 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 0
                                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                          require 90 * balance[caller] / 1000
                                          require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 90 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                          require percentWithdraw[caller] <= 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                          call caller with:
                                             value (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=(90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                              else:
                                  if not balance[caller]:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require balance[caller]
                                      require 84 * balance[caller] / balance[caller] == 84
                                      if not 84 * balance[caller] / 1000:
                                          require percentWithdraw[caller] <= 0
                                          require 0 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 0
                                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                          require 84 * balance[caller] / 1000
                                          require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 84 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                          require percentWithdraw[caller] <= 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                          call caller with:
                                             value (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=(84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
              else:
                  require balance[caller]
                  require 2 * balance[caller] / balance[caller] == 2
                  if 2 * balance[caller] <= allPercentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      require time[caller] <= block.timestamp
                      require stepTime
                      if eth.balance(this.address) < 1000 * 10^18:
                          if not balance[caller]:
                              require percentWithdraw[caller] <= 0
                              require 0 >= percentWithdraw[caller]
                              percentWithdraw[caller] = 0
                              require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                              require balance[caller]
                              require 60 * balance[caller] / balance[caller] == 60
                              if not 60 * balance[caller] / 1000:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require 60 * balance[caller] / 1000
                                  require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 60 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                  require percentWithdraw[caller] <= 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                  require allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                  allPercentWithdraw[caller] = allPercentWithdraw[caller] + (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                  call caller with:
                                     value (60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=(60 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                      else:
                          if eth.balance(this.address) < 2500 * 10^18:
                              if not balance[caller]:
                                  require percentWithdraw[caller] <= 0
                                  require 0 >= percentWithdraw[caller]
                                  percentWithdraw[caller] = 0
                                  require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                  require balance[caller]
                                  require 72 * balance[caller] / balance[caller] == 72
                                  if not 72 * balance[caller] / 1000:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require 72 * balance[caller] / 1000
                                      require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 72 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                      require percentWithdraw[caller] <= 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                      require 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                      require allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                      allPercentWithdraw[caller] = allPercentWithdraw[caller] + (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                      call caller with:
                                         value (72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=(72 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                          else:
                              if eth.balance(this.address) >= 5000 * 10^18:
                                  if not balance[caller]:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require balance[caller]
                                      require 90 * balance[caller] / balance[caller] == 90
                                      if not 90 * balance[caller] / 1000:
                                          require percentWithdraw[caller] <= 0
                                          require 0 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 0
                                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                          require 90 * balance[caller] / 1000
                                          require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 90 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                          require percentWithdraw[caller] <= 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                          call caller with:
                                             value (90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=(90 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
                              else:
                                  if not balance[caller]:
                                      require percentWithdraw[caller] <= 0
                                      require 0 >= percentWithdraw[caller]
                                      percentWithdraw[caller] = 0
                                      require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                      require balance[caller]
                                      require 84 * balance[caller] / balance[caller] == 84
                                      if not 84 * balance[caller] / 1000:
                                          require percentWithdraw[caller] <= 0
                                          require 0 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 0
                                          require allPercentWithdraw[caller] - percentWithdraw[caller] >= allPercentWithdraw[caller]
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
                                          require 84 * balance[caller] / 1000
                                          require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 84 * balance[caller] / 1000 == block.timestamp - time[caller] / stepTime
                                          require percentWithdraw[caller] <= 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24 >= percentWithdraw[caller]
                                          percentWithdraw[caller] = 84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24
                                          require allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] >= allPercentWithdraw[caller]
                                          allPercentWithdraw[caller] = allPercentWithdraw[caller] + (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller]
                                          call caller with:
                                             value (84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller] wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=(84 * balance[caller] / 1000 * block.timestamp - time[caller] / stepTime / 24) - percentWithdraw[caller])
              percentWithdraw[caller] = 0
      require balance[caller] + call.value >= balance[caller]
      balance[caller] += call.value
      time[caller] = block.timestamp
      if not call.value:
          call ownerAddress with:
               gas 2300 wei
      else:
          require call.value
          require call.value * stor7 / call.value == stor7
          call ownerAddress with:
             value call.value * stor7 / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log Invest(
            address investor=caller,
            uint256 amount=call.value)


