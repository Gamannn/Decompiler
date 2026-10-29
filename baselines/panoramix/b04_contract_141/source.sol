# Palkeoramix decompiler. 

def storage:
  balances is mapping of uint256 at storage 0
  time is mapping of uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is uint256 at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint256 at storage 7
  allDeposits is uint256 at storage 8
  allPercents is uint256 at storage 9
  allBeneficiaries is uint256 at storage 10
  lastPayment is uint256 at storage 11

def allPercents(): # not payable
  return allPercents

def balances(address _param1): # not payable
  return balances[_param1]

def allDeposits(): # not payable
  return allDeposits

def time(address _param1): # not payable
  return time[_param1]

def lastPayment(): # not payable
  return lastPayment

def allBeneficiaries(): # not payable
  return allBeneficiaries

#
#  Regular functions
#

def authorizationPayment(): # not payable
  if 0 >= balances[caller]:
      return 0
  require stor7 + time[caller] >= time[caller]
  if block.timestamp < stor7 + time[caller]:
      return 0
  return 1

def getPercent(): # not payable
  if stor2:
      require stor2
      require 10^18 * stor2 / stor2 == 10^18
  if stor3:
      require stor3
      require 10^18 * stor3 / stor3 == 10^18
  if stor4:
      require stor4
      require 10^18 * stor4 / stor4 == 10^18
  if stor5:
      require stor5
      require 10^18 * stor5 / stor5 == 10^18
  if stor6:
      require stor6
      require 10^18 * stor6 / stor6 == 10^18
  if eth.balance(this.address) < 10^18 * stor2:
      return 425
  if eth.balance(this.address) < 10^18 * stor3:
      return 450
  if eth.balance(this.address) < 10^18 * stor4:
      return 475
  if eth.balance(this.address) < 10^18 * stor5:
      return 500
  if eth.balance(this.address) >= 10^18 * stor6:
      return 550
  return 525

def _fallback(?) payable: # default function
  require balances[caller] + call.value >= balances[caller]
  if call.value <= 0:
      if 0 >= balances[caller]:
          revert with 0, 'Deposit not found'
      require stor7 + time[caller] >= time[caller]
      if block.timestamp < stor7 + time[caller]:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                      'Too fast payout request. The time of payment has not yet come'
      if not stor2:
          if not stor3:
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 425 * balances[caller] / balances[caller] == 425
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if eth.balance(this.address) >= 10^18 * stor3:
                              if eth.balance(this.address) < 10^18 * stor4:
                          else:
                              if balances[caller]:
                                  require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if stor6:
                          if 10^18 * stor6 / stor6 == 10^18:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if stor5:
                          if 10^18 * stor5 / stor5 == 10^18:
                              if not stor6:
                                  if eth.balance(this.address) >= 10^18 * stor2:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if stor6:
                                      if 10^18 * stor6 / stor6 == 10^18:
                                          if eth.balance(this.address) >= 10^18 * stor2:
                                              if eth.balance(this.address) >= 10^18 * stor3:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor4
              require 10^18 * stor4 / stor4 == 10^18
              if not stor5:
                  if not stor6:
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) < 10^18 * stor3:
                              if balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if balances[caller]:
                          if 425 * balances[caller] / balances[caller] == 425:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if stor6:
                          if 10^18 * stor6 / stor6 == 10^18:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor5
              require 10^18 * stor5 / stor5 == 10^18
              if not stor6:
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) >= 10^18 * stor3:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if not balances[caller]:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require balances[caller]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor6
              require 10^18 * stor6 / stor6 == 10^18
              if eth.balance(this.address) < 10^18 * stor2:
          else:
              require stor3
              require 10^18 * stor3 / stor3 == 10^18
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if stor6:
                              if 10^18 * stor6 / stor6 == 10^18:
                                  if eth.balance(this.address) >= 10^18 * stor2:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor5
                  require 10^18 * stor5 / stor5 == 10^18
                  if not stor6:
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) >= 10^18 * stor3:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require stor6
                  require 10^18 * stor6 / stor6 == 10^18
                  if eth.balance(this.address) < 10^18 * stor2:
              else:
                  require stor4
                  require 10^18 * stor4 / stor4 == 10^18
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) >= 10^18 * stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                  else:
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                      else:
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
      else:
          require stor2
          require 10^18 * stor2 / stor2 == 10^18
          if not stor3:
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if stor6:
                              if 10^18 * stor6 / stor6 == 10^18:
                                  if eth.balance(this.address) >= 10^18 * stor2:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor5
                  require 10^18 * stor5 / stor5 == 10^18
                  if not stor6:
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) >= 10^18 * stor3:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require stor6
                  require 10^18 * stor6 / stor6 == 10^18
                  if eth.balance(this.address) < 10^18 * stor2:
              else:
                  require stor4
                  require 10^18 * stor4 / stor4 == 10^18
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) >= 10^18 * stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                  else:
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                      else:
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
          else:
              require stor3
              require 10^18 * stor3 / stor3 == 10^18
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) >= 10^18 * stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                  else:
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                      else:
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
              else:
                  require stor4
                  require 10^18 * stor4 / stor4 == 10^18
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                      else:
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
                  else:
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if stor6:
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
  else:
      if balances[caller]:
          if not stor2:
              if not stor3:
                  if not stor4:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 450 * balances[caller] / balances[caller] == 450:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor4:
                                          if eth.balance(this.address) >= 10^18 * stor5:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 475 * balances[caller] / balances[caller] == 475:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 425 * balances[caller] / balances[caller] == 425
                          else:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 450 * balances[caller] / balances[caller] == 450
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) >= 10^18 * stor4:
                                  if eth.balance(this.address) < 10^18 * stor5:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if stor5:
                          if 10^18 * stor5 / stor5 == 10^18:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 425 * balances[caller] / balances[caller] == 425
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 450 * balances[caller] / balances[caller] == 450
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if eth.balance(this.address) >= 10^18 * stor4:
                                          if eth.balance(this.address) < 10^18 * stor5:
                                      else:
                                          if balances[caller]:
                                              require balances[caller]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) < 10^18 * stor4:
                                                  if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 450 * balances[caller] / balances[caller] == 450:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if stor4:
                          if 10^18 * stor4 / stor4 == 10^18:
                              if not stor5:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 425 * balances[caller] / balances[caller] == 425
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor3:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 450 * balances[caller] / balances[caller] == 450
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if eth.balance(this.address) >= 10^18 * stor4:
                                              if eth.balance(this.address) < 10^18 * stor5:
                                          else:
                                              if balances[caller]:
                                                  require balances[caller]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor6:
                                      if 10^18 * stor6 / stor6 == 10^18:
                                          if eth.balance(this.address) < 10^18 * stor2:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) >= 10^18 * stor3:
                                                  if eth.balance(this.address) < 10^18 * stor4:
                                                      if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if stor5:
                                      if 10^18 * stor5 / stor5 == 10^18:
                                          if not stor6:
                                              if eth.balance(this.address) < 10^18 * stor2:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 425 * balances[caller] / balances[caller] == 425:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if eth.balance(this.address) >= 10^18 * stor3:
                                                      if eth.balance(this.address) < 10^18 * stor4:
                                                          if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 450 * balances[caller] / balances[caller] == 450:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if stor6:
                                                  if 10^18 * stor6 / stor6 == 10^18:
                                                      if eth.balance(this.address) >= 10^18 * stor2:
                                                          if eth.balance(this.address) >= 10^18 * stor3:
                                                              if eth.balance(this.address) >= 10^18 * stor4:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if not balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      else:
                                                          if not balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if balances[caller]:
                                                              if 425 * balances[caller] / balances[caller] == 425:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor3
              require 10^18 * stor3 / stor3 == 10^18
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 425 * balances[caller] / balances[caller] == 425
                          else:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 450 * balances[caller] / balances[caller] == 450
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) >= 10^18 * stor4:
                                  if eth.balance(this.address) < 10^18 * stor5:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if stor6:
                          if 10^18 * stor6 / stor6 == 10^18:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                          if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if stor5:
                          if 10^18 * stor5 / stor5 == 10^18:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                              if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if stor6:
                                      if 10^18 * stor6 / stor6 == 10^18:
                                          if eth.balance(this.address) >= 10^18 * stor2:
                                              if eth.balance(this.address) >= 10^18 * stor3:
                                                  if eth.balance(this.address) >= 10^18 * stor4:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor4
              require 10^18 * stor4 / stor4 == 10^18
              if not stor5:
                  if not stor6:
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) >= 10^18 * stor3:
                              if eth.balance(this.address) < 10^18 * stor4:
                                  if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if stor6:
                          if 10^18 * stor6 / stor6 == 10^18:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) >= 10^18 * stor4:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor5
              require 10^18 * stor5 / stor5 == 10^18
              if not stor6:
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) >= 10^18 * stor3:
                          if eth.balance(this.address) >= 10^18 * stor4:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if balances[caller]:
                          if 425 * balances[caller] / balances[caller] == 425:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require stor6
              require 10^18 * stor6 / stor6 == 10^18
              if eth.balance(this.address) >= 10^18 * stor2:
                  if eth.balance(this.address) < 10^18 * stor3:
              else:
                  if balances[caller]:
                      require balances[caller]
          else:
              require stor2
              require 10^18 * stor2 / stor2 == 10^18
              if not stor3:
                  if not stor4:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 425 * balances[caller] / balances[caller] == 425
                              else:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 450 * balances[caller] / balances[caller] == 450
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if eth.balance(this.address) >= 10^18 * stor4:
                                      if eth.balance(this.address) < 10^18 * stor5:
                                  else:
                                      if balances[caller]:
                                          require balances[caller]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor6:
                              if 10^18 * stor6 / stor6 == 10^18:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                              if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if stor5:
                              if 10^18 * stor5 / stor5 == 10^18:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) < 10^18 * stor4:
                                                  if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 450 * balances[caller] / balances[caller] == 450:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if stor6:
                                          if 10^18 * stor6 / stor6 == 10^18:
                                              if eth.balance(this.address) >= 10^18 * stor2:
                                                  if eth.balance(this.address) >= 10^18 * stor3:
                                                      if eth.balance(this.address) >= 10^18 * stor4:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 425 * balances[caller] / balances[caller] == 425:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor4
                  require 10^18 * stor4 / stor4 == 10^18
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) < 10^18 * stor4:
                                      if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 450 * balances[caller] / balances[caller] == 450:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if stor6:
                              if 10^18 * stor6 / stor6 == 10^18:
                                  if eth.balance(this.address) >= 10^18 * stor2:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                          if eth.balance(this.address) >= 10^18 * stor4:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor5
                  require 10^18 * stor5 / stor5 == 10^18
                  if not stor6:
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) >= 10^18 * stor3:
                              if eth.balance(this.address) >= 10^18 * stor4:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor6
                  require 10^18 * stor6 / stor6 == 10^18
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) < 10^18 * stor3:
                  else:
                      if balances[caller]:
                          require balances[caller]
              else:
                  require stor3
                  require 10^18 * stor3 / stor3 == 10^18
                  if not stor4:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                          if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) >= 10^18 * stor2:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) >= 10^18 * stor4:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) >= 10^18 * stor4:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) < 10^18 * stor3:
                      else:
                          if balances[caller]:
                              require balances[caller]
                  else:
                      require stor4
                      require 10^18 * stor4 / stor4 == 10^18
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) >= 10^18 * stor4:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) < 10^18 * stor3:
                          else:
                              if balances[caller]:
                                  require balances[caller]
                      else:
                          require stor5
                          require 10^18 * stor5 / stor5 == 10^18
                          if not stor6:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) < 10^18 * stor3:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                          else:
                              require stor6
                              require 10^18 * stor6 / stor6 == 10^18
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if balances[caller]:
      else:
          log NewInvestor(
                address investor=call.value,
                uint256 deposit=caller)
          allBeneficiaries++
          if not stor2:
              if not stor3:
                  if not stor4:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor4:
                                          if eth.balance(this.address) < 10^18 * stor5:
                                              if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 475 * balances[caller] / balances[caller] == 475:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) >= 10^18 * stor4:
                                                  if eth.balance(this.address) >= 10^18 * stor5:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  if time[caller] <= block.timestamp:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) >= 10^18 * stor4:
                                      if eth.balance(this.address) >= 10^18 * stor5:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if eth.balance(this.address) >= 10^18 * stor3:
                          if eth.balance(this.address) < 10^18 * stor4:
                      else:
                          if balances[caller]:
                              require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if stor4:
                      if 10^18 * stor4 / stor4 == 10^18:
                          if not stor5:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                          if eth.balance(this.address) >= 10^18 * stor4:
                                              if eth.balance(this.address) >= 10^18 * stor5:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 450 * balances[caller] / balances[caller] == 450:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              require stor6
                              require 10^18 * stor6 / stor6 == 10^18
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 425 * balances[caller] / balances[caller] == 425
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) < 10^18 * stor4:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor5:
                              if 10^18 * stor5 / stor5 == 10^18:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 425 * balances[caller] / balances[caller] == 425
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if eth.balance(this.address) >= 10^18 * stor3:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                      else:
                                          if balances[caller]:
                                              require balances[caller]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor6:
                                      if 10^18 * stor6 / stor6 == 10^18:
                                          if eth.balance(this.address) >= 10^18 * stor2:
                                              if eth.balance(this.address) < 10^18 * stor3:
                                                  if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if stor3:
                      if 10^18 * stor3 / stor3 == 10^18:
                          if not stor4:
                              if not stor5:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) >= 10^18 * stor4:
                                                  if eth.balance(this.address) >= 10^18 * stor5:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      revert
                                  require stor6
                                  require 10^18 * stor6 / stor6 == 10^18
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 425 * balances[caller] / balances[caller] == 425
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                  else:
                                      if balances[caller]:
                                          require balances[caller]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if stor5:
                                  if 10^18 * stor5 / stor5 == 10^18:
                                      if not stor6:
                                          if eth.balance(this.address) < 10^18 * stor2:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 425 * balances[caller] / balances[caller] == 425
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                              if eth.balance(this.address) < 10^18 * stor4:
                                          else:
                                              if balances[caller]:
                                                  require balances[caller]
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if stor6:
                                          if 10^18 * stor6 / stor6 == 10^18:
                                              if eth.balance(this.address) >= 10^18 * stor2:
                                                  if eth.balance(this.address) < 10^18 * stor3:
                                                      if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor4:
                                  if 10^18 * stor4 / stor4 == 10^18:
                                      if not stor5:
                                          if not stor6:
                                              if eth.balance(this.address) < 10^18 * stor2:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  require balances[caller]
                                                  require 425 * balances[caller] / balances[caller] == 425
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if eth.balance(this.address) >= 10^18 * stor3:
                                                  if eth.balance(this.address) < 10^18 * stor4:
                                              else:
                                                  if balances[caller]:
                                                      require balances[caller]
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if stor6:
                                              if 10^18 * stor6 / stor6 == 10^18:
                                                  if eth.balance(this.address) >= 10^18 * stor2:
                                                      if eth.balance(this.address) < 10^18 * stor3:
                                                          if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 425 * balances[caller] / balances[caller] == 425:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if stor5:
                                              if 10^18 * stor5 / stor5 == 10^18:
                                                  if not stor6:
                                                      if eth.balance(this.address) >= 10^18 * stor2:
                                                          if eth.balance(this.address) < 10^18 * stor3:
                                                              if balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          if 425 * balances[caller] / balances[caller] == 425:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if stor6:
                                                          if 10^18 * stor6 / stor6 == 10^18:
                                                              if eth.balance(this.address) >= 10^18 * stor2:
                                                                  if eth.balance(this.address) >= 10^18 * stor3:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              if not balances[caller]:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              if balances[caller]:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor2
          require 10^18 * stor2 / stor2 == 10^18
          if not stor3:
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  if time[caller] <= block.timestamp:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) >= 10^18 * stor4:
                                      if eth.balance(this.address) >= 10^18 * stor5:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if eth.balance(this.address) >= 10^18 * stor3:
                          if eth.balance(this.address) < 10^18 * stor4:
                      else:
                          if balances[caller]:
                              require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if stor5:
                      if 10^18 * stor5 / stor5 == 10^18:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 425 * balances[caller] / balances[caller] == 425
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) >= 10^18 * stor3:
                                  if eth.balance(this.address) < 10^18 * stor4:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor6:
                              if 10^18 * stor6 / stor6 == 10^18:
                                  if eth.balance(this.address) >= 10^18 * stor2:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if stor4:
                      if 10^18 * stor4 / stor4 == 10^18:
                          if not stor5:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 425 * balances[caller] / balances[caller] == 425
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if eth.balance(this.address) >= 10^18 * stor3:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                  else:
                                      if balances[caller]:
                                          require balances[caller]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) >= 10^18 * stor2:
                                          if eth.balance(this.address) < 10^18 * stor3:
                                              if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor5:
                                  if 10^18 * stor5 / stor5 == 10^18:
                                      if not stor6:
                                          if eth.balance(this.address) >= 10^18 * stor2:
                                              if eth.balance(this.address) < 10^18 * stor3:
                                                  if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if stor6:
                                              if 10^18 * stor6 / stor6 == 10^18:
                                                  if eth.balance(this.address) >= 10^18 * stor2:
                                                      if eth.balance(this.address) >= 10^18 * stor3:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor3
          require 10^18 * stor3 / stor3 == 10^18
          if not stor4:
              if not stor5:
                  if not stor6:
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if eth.balance(this.address) >= 10^18 * stor3:
                          if eth.balance(this.address) < 10^18 * stor4:
                      else:
                          if balances[caller]:
                              require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if stor6:
                      if 10^18 * stor6 / stor6 == 10^18:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if stor5:
                      if 10^18 * stor5 / stor5 == 10^18:
                          if not stor6:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) >= 10^18 * stor2:
                                          if eth.balance(this.address) >= 10^18 * stor3:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor4
          require 10^18 * stor4 / stor4 == 10^18
          if not stor5:
              if not stor6:
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) < 10^18 * stor3:
                          if balances[caller]:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if not balances[caller]:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if balances[caller]:
                      if 425 * balances[caller] / balances[caller] == 425:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if stor6:
                      if 10^18 * stor6 / stor6 == 10^18:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) >= 10^18 * stor3:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if not balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor5
          require 10^18 * stor5 / stor5 == 10^18
          if not stor6:
              if eth.balance(this.address) >= 10^18 * stor2:
                  if eth.balance(this.address) >= 10^18 * stor3:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if not balances[caller]:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require balances[caller]
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          require stor6
          require 10^18 * stor6 / stor6 == 10^18
          if eth.balance(this.address) < 10^18 * stor2:
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)

def getDepositMultiplier(): # not payable
  if not stor2:
      if not stor3:
          if not stor4:
              if not stor5:
                  if not stor6:
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) >= 10^18 * stor3:
                              if eth.balance(this.address) >= 10^18 * stor4:
                                  if eth.balance(this.address) >= 10^18 * stor5:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if eth.balance(this.address) >= 10^18 * stor6:
                                          if balances[caller]:
                                              if 550 * balances[caller] / balances[caller] == 550:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 525 * balances[caller] / balances[caller] == 525:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      revert
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 500 * balances[caller] / balances[caller] == 500
                              else:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      require stor7
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 475 * balances[caller] / balances[caller] == 475
                                  require time[caller] <= block.timestamp
                          else:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  if not 450 * balances[caller] / 10000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 450 * balances[caller] / 10000
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 450 * balances[caller] / balances[caller] == 450
                              require time[caller] <= block.timestamp
                              require stor7
                      else:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              if not 425 * balances[caller] / 10000:
                                  return (block.timestamp - time[caller] / stor7 * 425 * balances[caller] / 10000)
                              require 425 * balances[caller] / 10000
                              require block.timestamp - time[caller] / stor7 * 425 * balances[caller] / 10000 / 425 * balances[caller] / 10000 == block.timestamp - time[caller] / stor7
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          require time[caller] <= block.timestamp
                          require stor7
                          if 425 * balances[caller] / 10000:
                              require 425 * balances[caller] / 10000
                  else:
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) >= 10^18 * stor2:
                          if eth.balance(this.address) < 10^18 * stor3:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 450 * balances[caller] / balances[caller] == 450:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor4:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 475 * balances[caller] / balances[caller] == 475:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor5:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 500 * balances[caller] / balances[caller] == 500:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor6:
                                          if balances[caller]:
                                              require balances[caller]
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 525 * balances[caller] / balances[caller] == 525:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if not balances[caller]:
                          require time[caller] <= block.timestamp
                          require stor7
                          if 425 * balances[caller] / 10000:
                              require 425 * balances[caller] / 10000
                      else:
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          require time[caller] <= block.timestamp
                          require stor7
                          if 425 * balances[caller] / 10000:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor5
              require 10^18 * stor5 / stor5 == 10^18
              if not stor6:
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) < 10^18 * stor3:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) < 10^18 * stor4:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 475 * balances[caller] / balances[caller] == 475:
                                      if time[caller] <= block.timestamp:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor5:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 500 * balances[caller] / balances[caller] == 500:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor6:
                                      if balances[caller]:
                                          require balances[caller]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 525 * balances[caller] / balances[caller] == 525:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                          require 425 * balances[caller] / 10000
                  else:
                      require balances[caller]
                      require 425 * balances[caller] / balances[caller] == 425
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor6
              require 10^18 * stor6 / stor6 == 10^18
              if eth.balance(this.address) < 10^18 * stor2:
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if balances[caller]:
                      if 425 * balances[caller] / balances[caller] == 425:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if eth.balance(this.address) < 10^18 * stor3:
                      if not balances[caller]:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  if time[caller] <= block.timestamp:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if eth.balance(this.address) < 10^18 * stor4:
                          if not balances[caller]:
                              if time[caller] <= block.timestamp:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if balances[caller]:
                                  if 475 * balances[caller] / balances[caller] == 475:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) >= 10^18 * stor5:
                              if eth.balance(this.address) >= 10^18 * stor6:
                                  if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 500 * balances[caller] / balances[caller] == 500:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor4
          require 10^18 * stor4 / stor4 == 10^18
          if not stor5:
              if not stor6:
                  if eth.balance(this.address) >= 10^18 * stor2:
                      if eth.balance(this.address) < 10^18 * stor3:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) < 10^18 * stor4:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 475 * balances[caller] / balances[caller] == 475:
                                      if time[caller] <= block.timestamp:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor5:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 500 * balances[caller] / balances[caller] == 500:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor6:
                                      if balances[caller]:
                                          require balances[caller]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 525 * balances[caller] / balances[caller] == 525:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                          require 425 * balances[caller] / 10000
                  else:
                      require balances[caller]
                      require 425 * balances[caller] / balances[caller] == 425
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor6
              require 10^18 * stor6 / stor6 == 10^18
              if eth.balance(this.address) < 10^18 * stor2:
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if balances[caller]:
                      if 425 * balances[caller] / balances[caller] == 425:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if eth.balance(this.address) < 10^18 * stor3:
                      if not balances[caller]:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  if time[caller] <= block.timestamp:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if eth.balance(this.address) < 10^18 * stor4:
                          if not balances[caller]:
                              if time[caller] <= block.timestamp:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if balances[caller]:
                                  if 475 * balances[caller] / balances[caller] == 475:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) >= 10^18 * stor5:
                              if eth.balance(this.address) >= 10^18 * stor6:
                                  if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 500 * balances[caller] / balances[caller] == 500:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor5
          require 10^18 * stor5 / stor5 == 10^18
          if not stor6:
              if eth.balance(this.address) < 10^18 * stor2:
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      require stor7
                      if 425 * balances[caller] / 10000:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if balances[caller]:
                      if 425 * balances[caller] / balances[caller] == 425:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if eth.balance(this.address) < 10^18 * stor3:
                      if not balances[caller]:
                          if time[caller] <= block.timestamp:
                              if stor7:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if balances[caller]:
                              if 450 * balances[caller] / balances[caller] == 450:
                                  if time[caller] <= block.timestamp:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if eth.balance(this.address) < 10^18 * stor4:
                          if not balances[caller]:
                              if time[caller] <= block.timestamp:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if balances[caller]:
                                  if 475 * balances[caller] / balances[caller] == 475:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) >= 10^18 * stor5:
                              if eth.balance(this.address) >= 10^18 * stor6:
                                  if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 500 * balances[caller] / balances[caller] == 500:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor6
          require 10^18 * stor6 / stor6 == 10^18
          if eth.balance(this.address) < 10^18 * stor2:
              if not balances[caller]:
                  require time[caller] <= block.timestamp
                  require stor7
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require balances[caller]
              require 425 * balances[caller] / balances[caller] == 425
              require time[caller] <= block.timestamp
          else:
              if eth.balance(this.address) < 10^18 * stor3:
                  if not balances[caller]:
                      require time[caller] <= block.timestamp
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require balances[caller]
                  require 450 * balances[caller] / balances[caller] == 450
              else:
                  if eth.balance(this.address) < 10^18 * stor4:
                      if not balances[caller]:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require balances[caller]
                      require 475 * balances[caller] / balances[caller] == 475
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if eth.balance(this.address) >= 10^18 * stor5:
                      if eth.balance(this.address) < 10^18 * stor6:
                  else:
                      if balances[caller]:
                          require balances[caller]
          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
      if stor3:
          if 10^18 * stor3 / stor3 == 10^18:
              if not stor4:
                  if not stor5:
                      if not stor6:
                          if eth.balance(this.address) >= 10^18 * stor2:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      require stor7
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          if time[caller] <= block.timestamp:
                                              if stor7:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor4:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 475 * balances[caller] / balances[caller] == 475:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor5:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 500 * balances[caller] / balances[caller] == 500:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor6:
                                              if balances[caller]:
                                                  require balances[caller]
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 525 * balances[caller] / balances[caller] == 525:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              if 425 * balances[caller] / 10000:
                                  require 425 * balances[caller] / 10000
                          else:
                              require balances[caller]
                              require 425 * balances[caller] / balances[caller] == 425
                              require time[caller] <= block.timestamp
                              require stor7
                              if 425 * balances[caller] / 10000:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              if 425 * balances[caller] / 10000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) < 10^18 * stor3:
                              if not balances[caller]:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor4:
                                  if not balances[caller]:
                                      if time[caller] <= block.timestamp:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if balances[caller]:
                                          if 475 * balances[caller] / balances[caller] == 475:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor5:
                                      if eth.balance(this.address) >= 10^18 * stor6:
                                          if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 500 * balances[caller] / balances[caller] == 500:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor5
                  require 10^18 * stor5 / stor5 == 10^18
                  if not stor6:
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              if 425 * balances[caller] / 10000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if balances[caller]:
                              if 425 * balances[caller] / balances[caller] == 425:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if eth.balance(this.address) < 10^18 * stor3:
                              if not balances[caller]:
                                  if time[caller] <= block.timestamp:
                                      if stor7:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if balances[caller]:
                                      if 450 * balances[caller] / balances[caller] == 450:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor4:
                                  if not balances[caller]:
                                      if time[caller] <= block.timestamp:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if balances[caller]:
                                          if 475 * balances[caller] / balances[caller] == 475:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) >= 10^18 * stor5:
                                      if eth.balance(this.address) >= 10^18 * stor6:
                                          if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 500 * balances[caller] / balances[caller] == 500:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require stor6
                  require 10^18 * stor6 / stor6 == 10^18
                  if eth.balance(this.address) < 10^18 * stor2:
                      if not balances[caller]:
                          require time[caller] <= block.timestamp
                          require stor7
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require balances[caller]
                      require 425 * balances[caller] / balances[caller] == 425
                      require time[caller] <= block.timestamp
                  else:
                      if eth.balance(this.address) < 10^18 * stor3:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 450 * balances[caller] / balances[caller] == 450
                      else:
                          if eth.balance(this.address) < 10^18 * stor4:
                              if not balances[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 475 * balances[caller] / balances[caller] == 475
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if eth.balance(this.address) >= 10^18 * stor5:
                              if eth.balance(this.address) < 10^18 * stor6:
                          else:
                              if balances[caller]:
                                  require balances[caller]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor4:
                  if 10^18 * stor4 / stor4 == 10^18:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      require stor7
                                      if 425 * balances[caller] / 10000:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if balances[caller]:
                                      if 425 * balances[caller] / balances[caller] == 425:
                                          if time[caller] <= block.timestamp:
                                              if stor7:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          if time[caller] <= block.timestamp:
                                              if stor7:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 450 * balances[caller] / balances[caller] == 450:
                                                  if time[caller] <= block.timestamp:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                          if not balances[caller]:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if balances[caller]:
                                                  if 475 * balances[caller] / balances[caller] == 475:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) >= 10^18 * stor5:
                                              if eth.balance(this.address) >= 10^18 * stor6:
                                                  if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 500 * balances[caller] / balances[caller] == 500:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 425 * balances[caller] / balances[caller] == 425
                              require time[caller] <= block.timestamp
                          else:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 450 * balances[caller] / balances[caller] == 450
                              else:
                                  if eth.balance(this.address) < 10^18 * stor4:
                                      if not balances[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 475 * balances[caller] / balances[caller] == 475
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if eth.balance(this.address) >= 10^18 * stor5:
                                      if eth.balance(this.address) < 10^18 * stor6:
                                  else:
                                      if balances[caller]:
                                          require balances[caller]
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if stor5:
                          if 10^18 * stor5 / stor5 == 10^18:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          require stor7
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 425 * balances[caller] / balances[caller] == 425
                                      require time[caller] <= block.timestamp
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 450 * balances[caller] / balances[caller] == 450
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 475 * balances[caller] / balances[caller] == 475
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if eth.balance(this.address) >= 10^18 * stor5:
                                              if eth.balance(this.address) < 10^18 * stor6:
                                          else:
                                              if balances[caller]:
                                                  require balances[caller]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if stor6:
                                  if 10^18 * stor6 / stor6 == 10^18:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  if time[caller] <= block.timestamp:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor3:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) >= 10^18 * stor4:
                                                  if eth.balance(this.address) < 10^18 * stor5:
                                                      if balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 475 * balances[caller] / balances[caller] == 475:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
  else:
      if stor2:
          if 10^18 * stor2 / stor2 == 10^18:
              if not stor3:
                  if not stor4:
                      if not stor5:
                          if not stor6:
                              if eth.balance(this.address) >= 10^18 * stor2:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          require stor7
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              if time[caller] <= block.timestamp:
                                                  if stor7:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 475 * balances[caller] / balances[caller] == 475:
                                                  if time[caller] <= block.timestamp:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor5:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 500 * balances[caller] / balances[caller] == 500:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) >= 10^18 * stor6:
                                                  if balances[caller]:
                                                      require balances[caller]
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 525 * balances[caller] / balances[caller] == 525:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  if 425 * balances[caller] / 10000:
                                      require 425 * balances[caller] / 10000
                              else:
                                  require balances[caller]
                                  require 425 * balances[caller] / balances[caller] == 425
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  if 425 * balances[caller] / 10000:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require stor6
                          require 10^18 * stor6 / stor6 == 10^18
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  if 425 * balances[caller] / 10000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor4:
                                      if not balances[caller]:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 475 * balances[caller] / balances[caller] == 475:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor5:
                                          if eth.balance(this.address) >= 10^18 * stor6:
                                              if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 500 * balances[caller] / balances[caller] == 500:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor5
                      require 10^18 * stor5 / stor5 == 10^18
                      if not stor6:
                          if eth.balance(this.address) < 10^18 * stor2:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  require stor7
                                  if 425 * balances[caller] / 10000:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if balances[caller]:
                                  if 425 * balances[caller] / balances[caller] == 425:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if eth.balance(this.address) < 10^18 * stor3:
                                  if not balances[caller]:
                                      if time[caller] <= block.timestamp:
                                          if stor7:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if balances[caller]:
                                          if 450 * balances[caller] / balances[caller] == 450:
                                              if time[caller] <= block.timestamp:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if eth.balance(this.address) < 10^18 * stor4:
                                      if not balances[caller]:
                                          if time[caller] <= block.timestamp:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if balances[caller]:
                                              if 475 * balances[caller] / balances[caller] == 475:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) >= 10^18 * stor5:
                                          if eth.balance(this.address) >= 10^18 * stor6:
                                              if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 500 * balances[caller] / balances[caller] == 500:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor6
                      require 10^18 * stor6 / stor6 == 10^18
                      if eth.balance(this.address) < 10^18 * stor2:
                          if not balances[caller]:
                              require time[caller] <= block.timestamp
                              require stor7
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require balances[caller]
                          require 425 * balances[caller] / balances[caller] == 425
                          require time[caller] <= block.timestamp
                      else:
                          if eth.balance(this.address) < 10^18 * stor3:
                              if not balances[caller]:
                                  require time[caller] <= block.timestamp
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require balances[caller]
                              require 450 * balances[caller] / balances[caller] == 450
                          else:
                              if eth.balance(this.address) < 10^18 * stor4:
                                  if not balances[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 475 * balances[caller] / balances[caller] == 475
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if eth.balance(this.address) >= 10^18 * stor5:
                                  if eth.balance(this.address) < 10^18 * stor6:
                              else:
                                  if balances[caller]:
                                      require balances[caller]
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if stor4:
                      if 10^18 * stor4 / stor4 == 10^18:
                          if not stor5:
                              if not stor6:
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          require stor7
                                          if 425 * balances[caller] / 10000:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if balances[caller]:
                                          if 425 * balances[caller] / balances[caller] == 425:
                                              if time[caller] <= block.timestamp:
                                                  if stor7:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if not balances[caller]:
                                              if time[caller] <= block.timestamp:
                                                  if stor7:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if balances[caller]:
                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                      if time[caller] <= block.timestamp:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                              if not balances[caller]:
                                                  if time[caller] <= block.timestamp:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if balances[caller]:
                                                      if 475 * balances[caller] / balances[caller] == 475:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) >= 10^18 * stor5:
                                                  if eth.balance(this.address) >= 10^18 * stor6:
                                                      if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 500 * balances[caller] / balances[caller] == 500:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              require stor6
                              require 10^18 * stor6 / stor6 == 10^18
                              if eth.balance(this.address) < 10^18 * stor2:
                                  if not balances[caller]:
                                      require time[caller] <= block.timestamp
                                      require stor7
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require balances[caller]
                                  require 425 * balances[caller] / balances[caller] == 425
                                  require time[caller] <= block.timestamp
                              else:
                                  if eth.balance(this.address) < 10^18 * stor3:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 450 * balances[caller] / balances[caller] == 450
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor4:
                                          if not balances[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 475 * balances[caller] / balances[caller] == 475
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if eth.balance(this.address) >= 10^18 * stor5:
                                          if eth.balance(this.address) < 10^18 * stor6:
                                      else:
                                          if balances[caller]:
                                              require balances[caller]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor5:
                              if 10^18 * stor5 / stor5 == 10^18:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              require stor7
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 425 * balances[caller] / balances[caller] == 425
                                          require time[caller] <= block.timestamp
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor3:
                                              if not balances[caller]:
                                                  require time[caller] <= block.timestamp
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 450 * balances[caller] / balances[caller] == 450
                                          else:
                                              if eth.balance(this.address) < 10^18 * stor4:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  require balances[caller]
                                                  require 475 * balances[caller] / balances[caller] == 475
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if eth.balance(this.address) >= 10^18 * stor5:
                                                  if eth.balance(this.address) < 10^18 * stor6:
                                              else:
                                                  if balances[caller]:
                                                      require balances[caller]
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor6:
                                      if 10^18 * stor6 / stor6 == 10^18:
                                          if eth.balance(this.address) < 10^18 * stor2:
                                              if not balances[caller]:
                                                  require time[caller] <= block.timestamp
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              if balances[caller]:
                                                  if 425 * balances[caller] / balances[caller] == 425:
                                                      if time[caller] <= block.timestamp:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) < 10^18 * stor3:
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 450 * balances[caller] / balances[caller] == 450:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if eth.balance(this.address) >= 10^18 * stor4:
                                                      if eth.balance(this.address) < 10^18 * stor5:
                                                          if balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if not balances[caller]:
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 475 * balances[caller] / balances[caller] == 475:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if stor3:
                      if 10^18 * stor3 / stor3 == 10^18:
                          if not stor4:
                              if not stor5:
                                  if not stor6:
                                      if eth.balance(this.address) < 10^18 * stor2:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              require stor7
                                              if 425 * balances[caller] / 10000:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if balances[caller]:
                                              if 425 * balances[caller] / balances[caller] == 425:
                                                  if time[caller] <= block.timestamp:
                                                      if stor7:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor3:
                                              if not balances[caller]:
                                                  if time[caller] <= block.timestamp:
                                                      if stor7:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if balances[caller]:
                                                      if 450 * balances[caller] / balances[caller] == 450:
                                                          if time[caller] <= block.timestamp:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          else:
                                              if eth.balance(this.address) < 10^18 * stor4:
                                                  if not balances[caller]:
                                                      if time[caller] <= block.timestamp:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if balances[caller]:
                                                          if 475 * balances[caller] / balances[caller] == 475:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if eth.balance(this.address) >= 10^18 * stor5:
                                                      if eth.balance(this.address) >= 10^18 * stor6:
                                                          if balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          if 500 * balances[caller] / balances[caller] == 500:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      revert
                                  require stor6
                                  require 10^18 * stor6 / stor6 == 10^18
                                  if eth.balance(this.address) < 10^18 * stor2:
                                      if not balances[caller]:
                                          require time[caller] <= block.timestamp
                                          require stor7
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      require balances[caller]
                                      require 425 * balances[caller] / balances[caller] == 425
                                      require time[caller] <= block.timestamp
                                  else:
                                      if eth.balance(this.address) < 10^18 * stor3:
                                          if not balances[caller]:
                                              require time[caller] <= block.timestamp
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          require balances[caller]
                                          require 450 * balances[caller] / balances[caller] == 450
                                      else:
                                          if eth.balance(this.address) < 10^18 * stor4:
                                              if not balances[caller]:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 475 * balances[caller] / balances[caller] == 475
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if eth.balance(this.address) >= 10^18 * stor5:
                                              if eth.balance(this.address) < 10^18 * stor6:
                                          else:
                                              if balances[caller]:
                                                  require balances[caller]
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if stor5:
                                  if 10^18 * stor5 / stor5 == 10^18:
                                      if not stor6:
                                          if eth.balance(this.address) < 10^18 * stor2:
                                              if not balances[caller]:
                                                  require time[caller] <= block.timestamp
                                                  require stor7
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              require balances[caller]
                                              require 425 * balances[caller] / balances[caller] == 425
                                              require time[caller] <= block.timestamp
                                          else:
                                              if eth.balance(this.address) < 10^18 * stor3:
                                                  if not balances[caller]:
                                                      require time[caller] <= block.timestamp
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  require balances[caller]
                                                  require 450 * balances[caller] / balances[caller] == 450
                                              else:
                                                  if eth.balance(this.address) < 10^18 * stor4:
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      require balances[caller]
                                                      require 475 * balances[caller] / balances[caller] == 475
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if eth.balance(this.address) >= 10^18 * stor5:
                                                      if eth.balance(this.address) < 10^18 * stor6:
                                                  else:
                                                      if balances[caller]:
                                                          require balances[caller]
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      if stor6:
                                          if 10^18 * stor6 / stor6 == 10^18:
                                              if eth.balance(this.address) < 10^18 * stor2:
                                                  if not balances[caller]:
                                                      require time[caller] <= block.timestamp
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  if balances[caller]:
                                                      if 425 * balances[caller] / balances[caller] == 425:
                                                          if time[caller] <= block.timestamp:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                              else:
                                                  if eth.balance(this.address) < 10^18 * stor3:
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          if 450 * balances[caller] / balances[caller] == 450:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if eth.balance(this.address) >= 10^18 * stor4:
                                                          if eth.balance(this.address) < 10^18 * stor5:
                                                              if balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if not balances[caller]:
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          if 475 * balances[caller] / balances[caller] == 475:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if stor4:
                                  if 10^18 * stor4 / stor4 == 10^18:
                                      if not stor5:
                                          if not stor6:
                                              if eth.balance(this.address) < 10^18 * stor2:
                                                  if not balances[caller]:
                                                      require time[caller] <= block.timestamp
                                                      require stor7
                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  require balances[caller]
                                                  require 425 * balances[caller] / balances[caller] == 425
                                                  require time[caller] <= block.timestamp
                                              else:
                                                  if eth.balance(this.address) < 10^18 * stor3:
                                                      if not balances[caller]:
                                                          require time[caller] <= block.timestamp
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      require balances[caller]
                                                      require 450 * balances[caller] / balances[caller] == 450
                                                  else:
                                                      if eth.balance(this.address) < 10^18 * stor4:
                                                          if not balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          require balances[caller]
                                                          require 475 * balances[caller] / balances[caller] == 475
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if eth.balance(this.address) >= 10^18 * stor5:
                                                          if eth.balance(this.address) < 10^18 * stor6:
                                                      else:
                                                          if balances[caller]:
                                                              require balances[caller]
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if stor6:
                                              if 10^18 * stor6 / stor6 == 10^18:
                                                  if eth.balance(this.address) < 10^18 * stor2:
                                                      if not balances[caller]:
                                                          require time[caller] <= block.timestamp
                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      if balances[caller]:
                                                          if 425 * balances[caller] / balances[caller] == 425:
                                                              if time[caller] <= block.timestamp:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if eth.balance(this.address) < 10^18 * stor3:
                                                          if not balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if balances[caller]:
                                                              if 450 * balances[caller] / balances[caller] == 450:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      else:
                                                          if eth.balance(this.address) >= 10^18 * stor4:
                                                              if eth.balance(this.address) < 10^18 * stor5:
                                                                  if balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if not balances[caller]:
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if balances[caller]:
                                                              if 475 * balances[caller] / balances[caller] == 475:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if stor5:
                                              if 10^18 * stor5 / stor5 == 10^18:
                                                  if not stor6:
                                                      if eth.balance(this.address) < 10^18 * stor2:
                                                          if not balances[caller]:
                                                              require time[caller] <= block.timestamp
                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          if balances[caller]:
                                                              if 425 * balances[caller] / balances[caller] == 425:
                                                                  if time[caller] <= block.timestamp:
                                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                      else:
                                                          if eth.balance(this.address) < 10^18 * stor3:
                                                              if not balances[caller]:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              if balances[caller]:
                                                                  if 450 * balances[caller] / balances[caller] == 450:
                                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                          else:
                                                              if eth.balance(this.address) >= 10^18 * stor4:
                                                                  if eth.balance(this.address) < 10^18 * stor5:
                                                                      if balances[caller]:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              if not balances[caller]:
                                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              if balances[caller]:
                                                                  if 475 * balances[caller] / balances[caller] == 475:
                                                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                  else:
                                                      if stor6:
                                                          if 10^18 * stor6 / stor6 == 10^18:
                                                              if eth.balance(this.address) < 10^18 * stor2:
                                                                  if not balances[caller]:
                                                                      if time[caller] <= block.timestamp:
                                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                                  else:
                                                                      if balances[caller]:
                                                                          if 425 * balances[caller] / balances[caller] == 425:
                                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                              else:
                                                                  if eth.balance(this.address) >= 10^18 * stor3:
                                                                      if eth.balance(this.address) >= 10^18 * stor4:
                                                                          if eth.balance(this.address) >= 10^18 * stor5:
                                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                                      if not balances[caller]:
                                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                                      if balances[caller]:
                                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                                  else:
                                                                      if not balances[caller]:
                                                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                                                      if balances[caller]:
                                                                          if 450 * balances[caller] / balances[caller] == 450:
                                                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
  revert


