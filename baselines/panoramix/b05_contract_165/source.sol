# Palkeoramix decompiler. 

def storage:
  userDeposit is mapping of uint256 at storage 0
  userTime is mapping of uint256 at storage 1
  percentWithdrawn is mapping of uint256 at storage 2
  percentWithdrawnPure is mapping of uint256 at storage 3
  countOfInvestors is uint256 at storage 4
  countOfCharity is uint256 at storage 5

def percentWithdrawnPure(address _param1): # not payable
  return percentWithdrawnPure[_param1]

def countOfCharity(): # not payable
  return countOfCharity

def userTime(address _param1): # not payable
  return userTime[_param1]

def percentWithdrawn(address _param1): # not payable
  return percentWithdrawn[_param1]

def userDeposit(address _param1): # not payable
  return userDeposit[_param1]

def countOfInvestors(): # not payable
  return countOfInvestors

#
#  Regular functions
#

def percentRate(): # not payable
  if eth.balance(this.address) < 1000 * 10^18:
      return 270
  if eth.balance(this.address) < 2500 * 10^18:
      return 320
  if eth.balance(this.address) >= 5000 * 10^18:
      return 400
  return 380

def holderAdvPercent(address addr): # not payable
  if block.timestamp - userTime[address(addr)] < 24 * 3600:
      return 10000
  if block.timestamp - userTime[address(addr)] < 72 * 24 * 3600:
      return 9000
  if block.timestamp - userTime[address(addr)] < 168 * 24 * 3600:
      return 8000
  if block.timestamp - userTime[address(addr)] < 336 * 24 * 3600:
      return 7000
  if block.timestamp - userTime[address(addr)] < 504 * 24 * 3600:
      return 6000
  if block.timestamp - userTime[address(addr)] >= 672 * 24 * 3600:
      return 4000
  return 5000

def payoutAmount(address addr): # not payable
  if eth.balance(this.address) < 1000 * 10^18:
      if not userDeposit[address(addr)]:
          if userTime[address(addr)] <= block.timestamp:
              if not 270 * userDeposit[address(addr)] / 100000:
                  return (block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000)
              if 270 * userDeposit[address(addr)] / 100000:
                  if block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000 / 270 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                      return (block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000)
      else:
          if userDeposit[address(addr)]:
              if 270 * userDeposit[address(addr)] / userDeposit[address(addr)] == 270:
                  if userTime[address(addr)] <= block.timestamp:
                      if not 270 * userDeposit[address(addr)] / 100000:
                          return (block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000)
                      if 270 * userDeposit[address(addr)] / 100000:
                          if block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000 / 270 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                              return (block.timestamp - userTime[address(addr)] / 3600 * 270 * userDeposit[address(addr)] / 100000)
  else:
      if eth.balance(this.address) < 2500 * 10^18:
          if not userDeposit[address(addr)]:
              if userTime[address(addr)] <= block.timestamp:
                  if not 320 * userDeposit[address(addr)] / 100000:
                      return (block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000)
                  if 320 * userDeposit[address(addr)] / 100000:
                      if block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000 / 320 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                          return (block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000)
          else:
              if userDeposit[address(addr)]:
                  if 320 * userDeposit[address(addr)] / userDeposit[address(addr)] == 320:
                      if userTime[address(addr)] <= block.timestamp:
                          if not 320 * userDeposit[address(addr)] / 100000:
                              return (block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000)
                          if 320 * userDeposit[address(addr)] / 100000:
                              if block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000 / 320 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                                  return (block.timestamp - userTime[address(addr)] / 3600 * 320 * userDeposit[address(addr)] / 100000)
      else:
          if eth.balance(this.address) >= 5000 * 10^18:
              if not userDeposit[address(addr)]:
                  if userTime[address(addr)] <= block.timestamp:
                      if not 400 * userDeposit[address(addr)] / 100000:
                          return (block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000)
                      if 400 * userDeposit[address(addr)] / 100000:
                          if block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000 / 400 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                              return (block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000)
              else:
                  if userDeposit[address(addr)]:
                      if 400 * userDeposit[address(addr)] / userDeposit[address(addr)] == 400:
                          if userTime[address(addr)] <= block.timestamp:
                              if not 400 * userDeposit[address(addr)] / 100000:
                                  return (block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000)
                              if 400 * userDeposit[address(addr)] / 100000:
                                  if block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000 / 400 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                                      return (block.timestamp - userTime[address(addr)] / 3600 * 400 * userDeposit[address(addr)] / 100000)
          else:
              if not userDeposit[address(addr)]:
                  if userTime[address(addr)] <= block.timestamp:
                      if not 380 * userDeposit[address(addr)] / 100000:
                          return (block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000)
                      if 380 * userDeposit[address(addr)] / 100000:
                          if block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000 / 380 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                              return (block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000)
              else:
                  if userDeposit[address(addr)]:
                      if 380 * userDeposit[address(addr)] / userDeposit[address(addr)] == 380:
                          if userTime[address(addr)] <= block.timestamp:
                              if not 380 * userDeposit[address(addr)] / 100000:
                                  return (block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000)
                              if 380 * userDeposit[address(addr)] / 100000:
                                  if block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000 / 380 * userDeposit[address(addr)] / 100000 == block.timestamp - userTime[address(addr)] / 3600:
                                      return (block.timestamp - userTime[address(addr)] / 3600 * 380 * userDeposit[address(addr)] / 100000)
  revert

def _fallback(?) payable: # default function
  if call.value != 112 * 10^10:
      if call.value > 0:
          if userDeposit[caller]:
              if userDeposit[caller] <= 0:
                  userDeposit[caller] += call.value
                  userTime[caller] = block.timestamp
                  stop
              if userTime[caller] + 3600 >= userTime[caller]:
                  if block.timestamp < userTime[caller] + 3600:
                      userDeposit[caller] += call.value
                      userTime[caller] = block.timestamp
                      stop
                  if 0 >= userDeposit[caller]:
                      revert with 0, 'Deposit not found'
                  if userTime[caller] + 3600 >= userTime[caller]:
                      if block.timestamp < userTime[caller] + 3600:
                          revert with 0, 'Too fast payout request'
                      if not userDeposit[caller]:
                          if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
                              userDeposit[caller] = 0
                              userTime[caller] = 0
                              percentWithdrawn[caller] = 0
                              percentWithdrawnPure[caller] = 0
                              userDeposit[caller] += call.value
                              userTime[caller] = block.timestamp
                              stop
                          if eth.balance(this.address) >= 1000 * 10^18:
                              if eth.balance(this.address) >= 2500 * 10^18:
                                  if eth.balance(this.address) >= 5000 * 10^18:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 400 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                                      if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                          else:
                                              require 400 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                      else:
                                          require userDeposit[caller]
                                          require 400 * userDeposit[caller] / userDeposit[caller] == 400
                                          require userTime[caller] <= block.timestamp
                                          if not 400 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                          else:
                                              require 400 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  else:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 380 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                                      if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                          else:
                                              require 380 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                      else:
                                          require userDeposit[caller]
                                          require 380 * userDeposit[caller] / userDeposit[caller] == 380
                                          require userTime[caller] <= block.timestamp
                                          if not 380 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                          else:
                                              require 380 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              else:
                                  if not userDeposit[caller]:
                                      require userTime[caller] <= block.timestamp
                                      if not 320 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      else:
                                          require 320 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                  else:
                                      require userDeposit[caller]
                                      require 320 * userDeposit[caller] / userDeposit[caller] == 320
                                      require userTime[caller] <= block.timestamp
                                      if not 320 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                      else:
                                          require 320 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if not userDeposit[caller]:
                                  require userTime[caller] <= block.timestamp
                                  if not 270 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] < 24 * 3600:
                                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                      else:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                                      if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                                  else:
                                      require 270 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                              else:
                                  require userDeposit[caller]
                                  require 270 * userDeposit[caller] / userDeposit[caller] == 270
                                  require userTime[caller] <= block.timestamp
                                  if not 270 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                  else:
                                      require 270 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if userDeposit[caller]:
                          if 2 * userDeposit[caller] / userDeposit[caller] == 2:
                              if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
                                  userDeposit[caller] = 0
                                  userTime[caller] = 0
                                  percentWithdrawn[caller] = 0
                                  percentWithdrawnPure[caller] = 0
                                  userDeposit[caller] += call.value
                                  userTime[caller] = block.timestamp
                                  stop
                              if eth.balance(this.address) < 1000 * 10^18:
                                  if not userDeposit[caller]:
                                      require userTime[caller] <= block.timestamp
                                      if not 270 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      else:
                                          require 270 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                  else:
                                      require userDeposit[caller]
                                      require 270 * userDeposit[caller] / userDeposit[caller] == 270
                                      require userTime[caller] <= block.timestamp
                                      if not 270 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                      else:
                                          require 270 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) < 2500 * 10^18:
                                  if not userDeposit[caller]:
                                      require userTime[caller] <= block.timestamp
                                      if not 320 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                      else:
                                          require 320 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if userDeposit[caller]:
                                      if 320 * userDeposit[caller] / userDeposit[caller] == 320:
                                          if userTime[caller] <= block.timestamp:
                                              if not 320 * userDeposit[caller] / 100000:
                                                  percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if 320 * userDeposit[caller] / 100000:
                                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 5000 * 10^18:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 400 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                          else:
                                              require 400 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if userDeposit[caller]:
                                          if 400 * userDeposit[caller] / userDeposit[caller] == 400:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 400 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 400 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 380 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                          else:
                                              require 380 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if userDeposit[caller]:
                                          if 380 * userDeposit[caller] / userDeposit[caller] == 380:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 380 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 380 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          else:
              countOfInvestors++
              if userDeposit[caller] <= 0:
                  userDeposit[caller] += call.value
                  userTime[caller] = block.timestamp
                  stop
              if userTime[caller] + 3600 >= userTime[caller]:
                  if block.timestamp < userTime[caller] + 3600:
                      userDeposit[caller] += call.value
                      userTime[caller] = block.timestamp
                      stop
                  if 0 >= userDeposit[caller]:
                      revert with 0, 'Deposit not found'
                  if userTime[caller] + 3600 >= userTime[caller]:
                      if block.timestamp < userTime[caller] + 3600:
                          revert with 0, 'Too fast payout request'
                      if not userDeposit[caller]:
                          if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
                              userDeposit[caller] = 0
                              userTime[caller] = 0
                              percentWithdrawn[caller] = 0
                              percentWithdrawnPure[caller] = 0
                              userDeposit[caller] += call.value
                              userTime[caller] = block.timestamp
                              stop
                          if eth.balance(this.address) >= 1000 * 10^18:
                              if eth.balance(this.address) >= 2500 * 10^18:
                                  if eth.balance(this.address) >= 5000 * 10^18:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 400 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                          else:
                                              require 400 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if userDeposit[caller]:
                                          if 400 * userDeposit[caller] / userDeposit[caller] == 400:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 400 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 400 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 380 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                          else:
                                              require 380 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if userDeposit[caller]:
                                          if 380 * userDeposit[caller] / userDeposit[caller] == 380:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 380 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 380 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if not userDeposit[caller]:
                                  require userTime[caller] <= block.timestamp
                                  if not 320 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                  else:
                                      require 320 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                              else:
                                  require userDeposit[caller]
                                  require 320 * userDeposit[caller] / userDeposit[caller] == 320
                                  require userTime[caller] <= block.timestamp
                                  if not 320 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                  else:
                                      require 320 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if not userDeposit[caller]:
                                  require userTime[caller] <= block.timestamp
                                  if not 270 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                  else:
                                      require 270 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                              else:
                                  require userDeposit[caller]
                                  require 270 * userDeposit[caller] / userDeposit[caller] == 270
                                  require userTime[caller] <= block.timestamp
                                  if not 270 * userDeposit[caller] / 100000:
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      if block.timestamp - userTime[caller] >= 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                  else:
                                      require 270 * userDeposit[caller] / 100000
                                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if userDeposit[caller]:
                          if 2 * userDeposit[caller] / userDeposit[caller] == 2:
                              if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
                                  userDeposit[caller] = 0
                                  userTime[caller] = 0
                                  percentWithdrawn[caller] = 0
                                  percentWithdrawnPure[caller] = 0
                                  userDeposit[caller] += call.value
                                  userTime[caller] = block.timestamp
                                  stop
                              if eth.balance(this.address) < 1000 * 10^18:
                                  if not userDeposit[caller]:
                                      require userTime[caller] <= block.timestamp
                                      if not 270 * userDeposit[caller] / 100000:
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                          if block.timestamp - userTime[caller] >= 24 * 3600:
                                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                      else:
                                          require 270 * userDeposit[caller] / 100000
                                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if userDeposit[caller]:
                                      if 270 * userDeposit[caller] / userDeposit[caller] == 270:
                                          if userTime[caller] <= block.timestamp:
                                              if not 270 * userDeposit[caller] / 100000:
                                                  percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if 270 * userDeposit[caller] / 100000:
                                                  if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 2500 * 10^18:
                                      if not userDeposit[caller]:
                                          require userTime[caller] <= block.timestamp
                                          if not 320 * userDeposit[caller] / 100000:
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                          else:
                                              require 320 * userDeposit[caller] / 100000
                                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if userDeposit[caller]:
                                          if 320 * userDeposit[caller] / userDeposit[caller] == 320:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 320 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 320 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 5000 * 10^18:
                                          if not userDeposit[caller]:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 400 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 400 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if userDeposit[caller]:
                                                  if 400 * userDeposit[caller] / userDeposit[caller] == 400:
                                                      if userTime[caller] <= block.timestamp:
                                                          if not 400 * userDeposit[caller] / 100000:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if 400 * userDeposit[caller] / 100000:
                                                              if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not userDeposit[caller]:
                                              if userTime[caller] <= block.timestamp:
                                                  if not 380 * userDeposit[caller] / 100000:
                                                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if 380 * userDeposit[caller] / 100000:
                                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if userDeposit[caller]:
                                                  if 380 * userDeposit[caller] / userDeposit[caller] == 380:
                                                      if userTime[caller] <= block.timestamp:
                                                          if not 380 * userDeposit[caller] / 100000:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if 380 * userDeposit[caller] / 100000:
                                                              if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          revert
      if 0 >= userDeposit[caller]:
          revert with 0, 'Deposit not found'
      require userTime[caller] + 3600 >= userTime[caller]
      if block.timestamp < userTime[caller] + 3600:
          revert with 0, 'Too fast payout request'
      if not userDeposit[caller]:
          if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
              userDeposit[caller] = 0
              userTime[caller] = 0
              percentWithdrawn[caller] = 0
              percentWithdrawnPure[caller] = 0
              stop
          if eth.balance(this.address) < 1000 * 10^18:
              if not userDeposit[caller]:
                  require userTime[caller] <= block.timestamp
                  if not 270 * userDeposit[caller] / 100000:
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                          else:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                      else:
                          if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                  require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 25 * 3600
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              percentWithdrawnPure[caller] += 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                          else:
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                      percentWithdrawnPure[caller] += 91000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                                      userTime[caller] = block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                  require 91000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 91000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                  require 92000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 92000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                                  require 93000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 93000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 672 * 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                  else:
                      require 270 * userDeposit[caller] / 100000
                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 25 * 3600
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 91000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 91000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
              else:
                  require userDeposit[caller]
                  require 270 * userDeposit[caller] / userDeposit[caller] == 270
                  require userTime[caller] <= block.timestamp
                  if not 270 * userDeposit[caller] / 100000:
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 25 * 3600
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 91000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 91000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                  else:
                      require 270 * userDeposit[caller] / 100000
                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                          else:
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
          else:
              if eth.balance(this.address) < 2500 * 10^18:
                  if not userDeposit[caller]:
                      require userTime[caller] <= block.timestamp
                      if not 320 * userDeposit[caller] / 100000:
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                          else:
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      percentWithdrawnPure[caller] += 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 100000
                                      userTime[caller] = block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 25 * 3600
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  require 91000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 91000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  require 92000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 92000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                      else:
                          require 320 * userDeposit[caller] / 100000
                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 89000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 89000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 25 * 3600
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                  else:
                      require userDeposit[caller]
                      require 320 * userDeposit[caller] / userDeposit[caller] == 320
                      require userTime[caller] <= block.timestamp
                      if not 320 * userDeposit[caller] / 100000:
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 89000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 89000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 25 * 3600
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                      else:
                          require 320 * userDeposit[caller] / 100000
                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
              else:
                  if eth.balance(this.address) >= 5000 * 10^18:
                      if not userDeposit[caller]:
                          require userTime[caller] <= block.timestamp
                          if not 400 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 100000
                                      userTime[caller] = block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 25 * 3600
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 91000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 91000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                          else:
                              require 400 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                      else:
                          require userDeposit[caller]
                          require 400 * userDeposit[caller] / userDeposit[caller] == 400
                          require userTime[caller] <= block.timestamp
                          if not 400 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                          else:
                              require 400 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                  else:
                      if not userDeposit[caller]:
                          require userTime[caller] <= block.timestamp
                          if not 380 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 100000
                                      userTime[caller] = block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 25 * 3600
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 91000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 91000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                          else:
                              require 380 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                      else:
                          require userDeposit[caller]
                          require 380 * userDeposit[caller] / userDeposit[caller] == 380
                          require userTime[caller] <= block.timestamp
                          if not 380 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                          else:
                              require 380 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
      else:
          require userDeposit[caller]
          require 2 * userDeposit[caller] / userDeposit[caller] == 2
          if 2 * userDeposit[caller] <= percentWithdrawnPure[caller]:
              userDeposit[caller] = 0
              userTime[caller] = 0
              percentWithdrawn[caller] = 0
              percentWithdrawnPure[caller] = 0
              stop
          if eth.balance(this.address) < 1000 * 10^18:
              if not userDeposit[caller]:
                  require userTime[caller] <= block.timestamp
                  if not 270 * userDeposit[caller] / 100000:
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              percentWithdrawnPure[caller] += 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 100000
                              userTime[caller] = block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 25 * 3600
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 91000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 91000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                  else:
                      require 270 * userDeposit[caller] / 100000
                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                          else:
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
              else:
                  require userDeposit[caller]
                  require 270 * userDeposit[caller] / userDeposit[caller] == 270
                  require userTime[caller] <= block.timestamp
                  if not 270 * userDeposit[caller] / 100000:
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          require 89000 * block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 == 89000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      else:
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                          else:
                              if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                  else:
                      require 270 * userDeposit[caller] / 100000
                      require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000 / 270 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                      percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                      if block.timestamp - userTime[caller] < 24 * 3600:
                          if not block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                          if block.timestamp - userTime[caller] / 3600 * 270 * userDeposit[caller] / 100000:
                      else:
                          if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                              if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                  if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
          else:
              if eth.balance(this.address) >= 2500 * 10^18:
                  if eth.balance(this.address) >= 5000 * 10^18:
                      if not userDeposit[caller]:
                          require userTime[caller] <= block.timestamp
                          if not 400 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                          else:
                              require 400 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                      else:
                          require userDeposit[caller]
                          require 400 * userDeposit[caller] / userDeposit[caller] == 400
                          require userTime[caller] <= block.timestamp
                          if not 400 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                          else:
                              require 400 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000 / 400 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 400 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                  else:
                      if not userDeposit[caller]:
                          require userTime[caller] <= block.timestamp
                          if not 380 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  require 89000 * block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 == 89000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              else:
                                  if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                      if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  else:
                                      if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                          else:
                              require 380 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                      else:
                          require userDeposit[caller]
                          require 380 * userDeposit[caller] / userDeposit[caller] == 380
                          require userTime[caller] <= block.timestamp
                          if not 380 * userDeposit[caller] / 100000:
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] < 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                          else:
                              require 380 * userDeposit[caller] / 100000
                              require block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000 / 380 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                              percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 380 * userDeposit[caller] / 100000
                              if block.timestamp - userTime[caller] >= 24 * 3600:
                                  if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
              else:
                  if not userDeposit[caller]:
                      require userTime[caller] <= block.timestamp
                      if not 320 * userDeposit[caller] / 100000:
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 89000 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 89000
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                              if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                              require 25 * 3600 * block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 == 25 * 3600
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                      else:
                          require 320 * userDeposit[caller] / 100000
                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                  else:
                      require userDeposit[caller]
                      require 320 * userDeposit[caller] / userDeposit[caller] == 320
                      require userTime[caller] <= block.timestamp
                      if not 320 * userDeposit[caller] / 100000:
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          else:
                              if block.timestamp - userTime[caller] < 72 * 24 * 3600:
                                  if not block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp - userTime[caller] < 168 * 24 * 3600:
                                  if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                              else:
                                  if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
                      else:
                          require 320 * userDeposit[caller] / 100000
                          require block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000 / 320 * userDeposit[caller] / 100000 == block.timestamp - userTime[caller] / 3600
                          percentWithdrawn[caller] += block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000
                          if block.timestamp - userTime[caller] < 24 * 3600:
                              if block.timestamp - userTime[caller] / 3600 * 320 * userDeposit[caller] / 100000:
                          else:
                              if block.timestamp - userTime[caller] >= 72 * 24 * 3600:
                                  if block.timestamp - userTime[caller] >= 168 * 24 * 3600:
                                      if block.timestamp - userTime[caller] >= 336 * 24 * 3600:
                                          if block.timestamp - userTime[caller] >= 504 * 24 * 3600:
      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
  if 0 >= userDeposit[caller]:
      revert with 0, 'Deposit not found'
  require percentWithdrawn[caller] <= userDeposit[caller]
  percentWithdrawn[caller] = userDeposit[caller] - percentWithdrawn[caller] + percentWithdrawn[caller]
  if block.timestamp - userTime[caller] < 24 * 3600:
      if userDeposit[caller] - percentWithdrawn[caller]:
          require userDeposit[caller] - percentWithdrawn[caller]
          require (89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 89000
      percentWithdrawnPure[caller] += (89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / 100000
      userTime[caller] = block.timestamp
      if userDeposit[caller] - percentWithdrawn[caller]:
          require userDeposit[caller] - percentWithdrawn[caller]
          require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
      countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
      require (89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
      require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / 100000)
      call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
         value userDeposit[caller] - percentWithdrawn[caller] - ((89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
         value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
           gas 2300 * is_zero(value) wei
      call caller with:
         value (89000 * userDeposit[caller]) - (89000 * percentWithdrawn[caller]) / 100000 wei
           gas 2300 * is_zero(value) wei
  else:
      if block.timestamp - userTime[caller] < 72 * 24 * 3600:
          if userDeposit[caller] - percentWithdrawn[caller]:
              require userDeposit[caller] - percentWithdrawn[caller]
              require (25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 25 * 3600
          percentWithdrawnPure[caller] += (25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / 100000
          userTime[caller] = block.timestamp
          if userDeposit[caller] - percentWithdrawn[caller]:
              require userDeposit[caller] - percentWithdrawn[caller]
              require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
          countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
          require (25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
          require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / 100000)
          call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
             value userDeposit[caller] - percentWithdrawn[caller] - ((25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
             value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
               gas 2300 * is_zero(value) wei
          call caller with:
             value (25 * 3600 * userDeposit[caller]) - (25 * 3600 * percentWithdrawn[caller]) / 100000 wei
               gas 2300 * is_zero(value) wei
      else:
          if block.timestamp - userTime[caller] < 168 * 24 * 3600:
              if userDeposit[caller] - percentWithdrawn[caller]:
                  require userDeposit[caller] - percentWithdrawn[caller]
                  require (91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 91000
              percentWithdrawnPure[caller] += (91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / 100000
              userTime[caller] = block.timestamp
              if userDeposit[caller] - percentWithdrawn[caller]:
                  require userDeposit[caller] - percentWithdrawn[caller]
                  require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
              countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
              require (91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
              require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / 100000)
              call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
                 value userDeposit[caller] - percentWithdrawn[caller] - ((91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
                 value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
                   gas 2300 * is_zero(value) wei
              call caller with:
                 value (91000 * userDeposit[caller]) - (91000 * percentWithdrawn[caller]) / 100000 wei
                   gas 2300 * is_zero(value) wei
          else:
              if block.timestamp - userTime[caller] < 336 * 24 * 3600:
                  if userDeposit[caller] - percentWithdrawn[caller]:
                      require userDeposit[caller] - percentWithdrawn[caller]
                      require (92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 92000
                  percentWithdrawnPure[caller] += (92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / 100000
                  userTime[caller] = block.timestamp
                  if userDeposit[caller] - percentWithdrawn[caller]:
                      require userDeposit[caller] - percentWithdrawn[caller]
                      require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
                  countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
                  require (92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
                  require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / 100000)
                  call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
                     value userDeposit[caller] - percentWithdrawn[caller] - ((92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
                     value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
                       gas 2300 * is_zero(value) wei
                  call caller with:
                     value (92000 * userDeposit[caller]) - (92000 * percentWithdrawn[caller]) / 100000 wei
                       gas 2300 * is_zero(value) wei
              else:
                  if block.timestamp - userTime[caller] < 504 * 24 * 3600:
                      if userDeposit[caller] - percentWithdrawn[caller]:
                          require userDeposit[caller] - percentWithdrawn[caller]
                          require (93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 93000
                      percentWithdrawnPure[caller] += (93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / 100000
                      userTime[caller] = block.timestamp
                      if userDeposit[caller] - percentWithdrawn[caller]:
                          require userDeposit[caller] - percentWithdrawn[caller]
                          require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
                      countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
                      require (93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
                      require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / 100000)
                      call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
                         value userDeposit[caller] - percentWithdrawn[caller] - ((93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
                         value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
                           gas 2300 * is_zero(value) wei
                      call caller with:
                         value (93000 * userDeposit[caller]) - (93000 * percentWithdrawn[caller]) / 100000 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      if block.timestamp - userTime[caller] >= 672 * 24 * 3600:
                          if userDeposit[caller] - percentWithdrawn[caller]:
                              require userDeposit[caller] - percentWithdrawn[caller]
                              require (95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 95000
                          percentWithdrawnPure[caller] += (95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / 100000
                          userTime[caller] = block.timestamp
                          if userDeposit[caller] - percentWithdrawn[caller]:
                              require userDeposit[caller] - percentWithdrawn[caller]
                              require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
                          countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
                          require (95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
                          require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / 100000)
                          call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
                             value userDeposit[caller] - percentWithdrawn[caller] - ((95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
                             value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
                               gas 2300 * is_zero(value) wei
                          call caller with:
                             value (95000 * userDeposit[caller]) - (95000 * percentWithdrawn[caller]) / 100000 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          if userDeposit[caller] - percentWithdrawn[caller]:
                              require userDeposit[caller] - percentWithdrawn[caller]
                              require (94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 94000
                          percentWithdrawnPure[caller] += (94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / 100000
                          userTime[caller] = block.timestamp
                          if userDeposit[caller] - percentWithdrawn[caller]:
                              require userDeposit[caller] - percentWithdrawn[caller]
                              require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / userDeposit[caller] - percentWithdrawn[caller] == 1000
                          countOfCharity += (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000
                          require (94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller]
                          require (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 <= userDeposit[caller] - percentWithdrawn[caller] - ((94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / 100000)
                          call 0xe6ad1c76ec266348cb8e8ad2b1c95f372ad66c0e with:
                             value userDeposit[caller] - percentWithdrawn[caller] - ((94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / 100000) - ((1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          call 0xc43cf609440b53e25cdffb4422efded78475c76b with:
                             value (1000 * userDeposit[caller]) - (1000 * percentWithdrawn[caller]) / 100000 wei
                               gas 2300 * is_zero(value) wei
                          call caller with:
                             value (94000 * userDeposit[caller]) - (94000 * percentWithdrawn[caller]) / 100000 wei
                               gas 2300 * is_zero(value) wei
  userDeposit[caller] = 0
  userTime[caller] = 0
  percentWithdrawn[caller] = 0
  percentWithdrawnPure[caller] = 0


