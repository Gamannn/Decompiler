# Palkeoramix decompiler. 

def storage:
  balance is mapping of uint256 at storage 0
  time is mapping of uint256 at storage 1
  percentWithdraw is mapping of uint256 at storage 2
  stepTime is uint256 at storage 3
  countOfInvestors is uint256 at storage 4
  ownerAddress is address at storage 5
  stor6 is uint256 at storage 6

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
      return 250
  if eth.balance(this.address) < 2500 * 10^18:
      return 300
  if eth.balance(this.address) >= 5000 * 10^18:
      return 375
  return 350

def payoutAmount(): # not payable
  if eth.balance(this.address) < 1000 * 10^18:
      if not balance[caller]:
          if time[caller] <= block.timestamp:
              if stepTime:
                  return 0
      else:
          if 250 * balance[caller] / balance[caller] == 250:
              if time[caller] <= block.timestamp:
                  if stepTime:
                      if not 250 * balance[caller] / 100000:
                          return 0
                      if block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 / 250 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime:
                          return (block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000)
  else:
      if eth.balance(this.address) < 2500 * 10^18:
          if not balance[caller]:
              if time[caller] <= block.timestamp:
                  if stepTime:
                      return 0
          else:
              if 300 * balance[caller] / balance[caller] == 300:
                  if time[caller] <= block.timestamp:
                      if stepTime:
                          if not 300 * balance[caller] / 100000:
                              return 0
                          if block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 / 300 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime:
                              return (block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000)
      else:
          if eth.balance(this.address) >= 5000 * 10^18:
              if not balance[caller]:
                  if time[caller] <= block.timestamp:
                      if stepTime:
                          return 0
              else:
                  if 375 * balance[caller] / balance[caller] == 375:
                      if time[caller] <= block.timestamp:
                          if stepTime:
                              if not 375 * balance[caller] / 100000:
                                  return 0
                              if block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 / 375 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime:
                                  return (block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000)
          else:
              if not balance[caller]:
                  if time[caller] <= block.timestamp:
                      if stepTime:
                          return 0
              else:
                  if 350 * balance[caller] / balance[caller] == 350:
                      if time[caller] <= block.timestamp:
                          if stepTime:
                              if not 350 * balance[caller] / 100000:
                                  return 0
                              if block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 / 350 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime:
                                  return (block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000)
  revert

def _fallback(?) payable: # default function
  if call.value <= 0:
      if 0 >= balance[caller]:
          revert with 0, 'Address not found'
      require stepTime + time[caller] >= time[caller]
      if block.timestamp < stepTime + time[caller]:
          revert with 0, 'Too fast payout request'
      if not balance[caller]:
          if 0 <= percentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              if eth.balance(this.address) < 1000 * 10^18:
                  if not balance[caller]:
                      require time[caller] <= block.timestamp
                      require stepTime
                      time[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=0)
                  else:
                      require 250 * balance[caller] / balance[caller] == 250
                      require time[caller] <= block.timestamp
                      require stepTime
                      if not 250 * balance[caller] / 100000:
                          time[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=0)
                      else:
                          require block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 / 250 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                          time[caller] = block.timestamp
                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000
                          call caller with:
                             value block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000)
              else:
                  if eth.balance(this.address) < 2500 * 10^18:
                      if not balance[caller]:
                          require time[caller] <= block.timestamp
                          require stepTime
                          time[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=0)
                      else:
                          require 300 * balance[caller] / balance[caller] == 300
                          require time[caller] <= block.timestamp
                          require stepTime
                          if not 300 * balance[caller] / 100000:
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 / 300 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                              time[caller] = block.timestamp
                              percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000
                              call caller with:
                                 value block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000)
                  else:
                      if eth.balance(this.address) >= 5000 * 10^18:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 375 * balance[caller] / balance[caller] == 375
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 375 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 / 375 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000)
                      else:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 350 * balance[caller] / balance[caller] == 350
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 350 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 / 350 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000)
      else:
          require 2 * balance[caller] / balance[caller] == 2
          if 2 * balance[caller] <= percentWithdraw[caller]:
              balance[caller] = 0
              time[caller] = 0
              percentWithdraw[caller] = 0
          else:
              if eth.balance(this.address) < 1000 * 10^18:
                  if not balance[caller]:
                      require time[caller] <= block.timestamp
                      require stepTime
                      time[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=0)
                  else:
                      require 250 * balance[caller] / balance[caller] == 250
                      require time[caller] <= block.timestamp
                      require stepTime
                      if not 250 * balance[caller] / 100000:
                          time[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=0)
                      else:
                          require block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 / 250 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                          time[caller] = block.timestamp
                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000
                          call caller with:
                             value block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000)
              else:
                  if eth.balance(this.address) < 2500 * 10^18:
                      if not balance[caller]:
                          require time[caller] <= block.timestamp
                          require stepTime
                          time[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=0)
                      else:
                          require 300 * balance[caller] / balance[caller] == 300
                          require time[caller] <= block.timestamp
                          require stepTime
                          if not 300 * balance[caller] / 100000:
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 / 300 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                              time[caller] = block.timestamp
                              percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000
                              call caller with:
                                 value block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000)
                  else:
                      if eth.balance(this.address) >= 5000 * 10^18:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 375 * balance[caller] / balance[caller] == 375
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 375 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 / 375 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000)
                      else:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 350 * balance[caller] / balance[caller] == 350
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 350 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 / 350 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000)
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
                  if 0 <= percentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      if eth.balance(this.address) < 1000 * 10^18:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 250 * balance[caller] / balance[caller] == 250
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 250 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 / 250 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000)
                      else:
                          if eth.balance(this.address) < 2500 * 10^18:
                              if not balance[caller]:
                                  require time[caller] <= block.timestamp
                                  require stepTime
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require 300 * balance[caller] / balance[caller] == 300
                                  require time[caller] <= block.timestamp
                                  require stepTime
                                  if not 300 * balance[caller] / 100000:
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 / 300 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                      time[caller] = block.timestamp
                                      percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000
                                      call caller with:
                                         value block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000)
                          else:
                              if eth.balance(this.address) >= 5000 * 10^18:
                                  if not balance[caller]:
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require 375 * balance[caller] / balance[caller] == 375
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      if not 375 * balance[caller] / 100000:
                                          time[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=0)
                                      else:
                                          require block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 / 375 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                          time[caller] = block.timestamp
                                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000
                                          call caller with:
                                             value block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000)
                              else:
                                  if not balance[caller]:
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require 350 * balance[caller] / balance[caller] == 350
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      if not 350 * balance[caller] / 100000:
                                          time[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=0)
                                      else:
                                          require block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 / 350 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                          time[caller] = block.timestamp
                                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000
                                          call caller with:
                                             value block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000)
              else:
                  require 2 * balance[caller] / balance[caller] == 2
                  if 2 * balance[caller] <= percentWithdraw[caller]:
                      balance[caller] = 0
                      time[caller] = 0
                      percentWithdraw[caller] = 0
                  else:
                      if eth.balance(this.address) < 1000 * 10^18:
                          if not balance[caller]:
                              require time[caller] <= block.timestamp
                              require stepTime
                              time[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=caller,
                                    uint256 amount=0)
                          else:
                              require 250 * balance[caller] / balance[caller] == 250
                              require time[caller] <= block.timestamp
                              require stepTime
                              if not 250 * balance[caller] / 100000:
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 / 250 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                  time[caller] = block.timestamp
                                  percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000
                                  call caller with:
                                     value block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=block.timestamp - time[caller] / stepTime * 250 * balance[caller] / 100000)
                      else:
                          if eth.balance(this.address) < 2500 * 10^18:
                              if not balance[caller]:
                                  require time[caller] <= block.timestamp
                                  require stepTime
                                  time[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=caller,
                                        uint256 amount=0)
                              else:
                                  require 300 * balance[caller] / balance[caller] == 300
                                  require time[caller] <= block.timestamp
                                  require stepTime
                                  if not 300 * balance[caller] / 100000:
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 / 300 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                      time[caller] = block.timestamp
                                      percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000
                                      call caller with:
                                         value block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=block.timestamp - time[caller] / stepTime * 300 * balance[caller] / 100000)
                          else:
                              if eth.balance(this.address) >= 5000 * 10^18:
                                  if not balance[caller]:
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require 375 * balance[caller] / balance[caller] == 375
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      if not 375 * balance[caller] / 100000:
                                          time[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=0)
                                      else:
                                          require block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 / 375 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                          time[caller] = block.timestamp
                                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000
                                          call caller with:
                                             value block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=block.timestamp - time[caller] / stepTime * 375 * balance[caller] / 100000)
                              else:
                                  if not balance[caller]:
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      time[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      log Withdraw(
                                            address user=caller,
                                            uint256 amount=0)
                                  else:
                                      require 350 * balance[caller] / balance[caller] == 350
                                      require time[caller] <= block.timestamp
                                      require stepTime
                                      if not 350 * balance[caller] / 100000:
                                          time[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=0)
                                      else:
                                          require block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 / 350 * balance[caller] / 100000 == block.timestamp - time[caller] / stepTime
                                          time[caller] = block.timestamp
                                          percentWithdraw[caller] += block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000
                                          call caller with:
                                             value block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          log Withdraw(
                                                address user=caller,
                                                uint256 amount=block.timestamp - time[caller] / stepTime * 350 * balance[caller] / 100000)
      require call.value + balance[caller] >= balance[caller]
      balance[caller] += call.value
      time[caller] = block.timestamp
      if not call.value:
          call ownerAddress with:
               gas 2300 wei
      else:
          require stor6 * call.value / call.value == stor6
          call ownerAddress with:
             value stor6 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log Invest(
            address investor=caller,
            uint256 amount=call.value)


