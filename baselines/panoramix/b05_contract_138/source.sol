# Palkeoramix decompiler. 

def storage:
  checkInvestments is mapping of uint256 at storage 0
  checkRecentInvestment is mapping of uint256 at storage 1
  stor2 is mapping of uint256 at storage 2
  checkWithdrawals is mapping of uint256 at storage 3
  checkReferral is mapping of uint256 at storage 4
  step is uint256 at storage 5
  minimum is uint256 at storage 6
  stakingRequirement is uint256 at storage 7
  ownerWallet is address at storage 8
  owner is address at storage 9

def checkReferral(address _hunter): # not payable
  return checkReferral[address(_hunter)]

def checkRecentInvestment(address _investor): # not payable
  return checkRecentInvestment[address(_investor)]

def minimum(): # not payable
  return minimum

def stakingRequirement(): # not payable
  return stakingRequirement

def checkInvestments(address _investor): # not payable
  return checkInvestments[address(_investor)]

def owner(): # not payable
  return owner

def ownerWallet(): # not payable
  return ownerWallet

def checkWithdrawals(address _investor): # not payable
  return checkWithdrawals[address(_investor)]

def step(): # not payable
  return step

#
#  Regular functions
#

def getMinutes(address _address): # not payable
  require stor2[address(_address)] <= block.timestamp
  return (block.timestamp - stor2[address(_address)] / 60)

def transferOwnership(address newOwner, address newOwnerWallet): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner
  ownerWallet = newOwnerWallet

def bounty(): # not payable
  if checkReferral[caller] >= minimum:
      if eth.balance(this.address) > checkReferral[caller]:
          checkReferral[caller] = 0
          call caller with:
             value checkReferral[caller] wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log Bounty(
                address hunter=caller,
                uint256 amount=checkReferral[caller])

def checkBalance(): # not payable
  require stor2[caller] <= block.timestamp
  if block.timestamp - stor2[caller] / 60 >= 4321:
      if not checkRecentInvestment[caller]:
          if checkWithdrawals[caller] <= 0:
              return -checkWithdrawals[caller]
      else:
          if checkRecentInvestment[caller]:
              if 150 * checkRecentInvestment[caller] / checkRecentInvestment[caller] == 150:
                  if checkWithdrawals[caller] <= 150 * checkRecentInvestment[caller] / 100:
                      return ((150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller])
  else:
      if not checkRecentInvestment[caller]:
          if checkWithdrawals[caller] <= 0:
              return -checkWithdrawals[caller]
      else:
          if checkRecentInvestment[caller]:
              if checkRecentInvestment[caller] * step / checkRecentInvestment[caller] == step:
                  if not checkRecentInvestment[caller] * step / 100:
                      if checkWithdrawals[caller] <= 0:
                          return -checkWithdrawals[caller]
                  else:
                      if checkRecentInvestment[caller] * step / 100:
                          if checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / checkRecentInvestment[caller] * step / 100 == block.timestamp - stor2[caller] / 60:
                              if checkWithdrawals[caller] <= checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440:
                                  return ((checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller])
  revert

def getBalance(address _address): # not payable
  require stor2[address(_address)] <= block.timestamp
  if block.timestamp - stor2[address(_address)] / 60 >= 4321:
      if not checkRecentInvestment[address(_address)]:
          if checkWithdrawals[address(_address)] <= 0:
              return -checkWithdrawals[address(_address)]
      else:
          if checkRecentInvestment[address(_address)]:
              if 150 * checkRecentInvestment[address(_address)] / checkRecentInvestment[address(_address)] == 150:
                  if checkWithdrawals[address(_address)] <= 150 * checkRecentInvestment[address(_address)] / 100:
                      return ((150 * checkRecentInvestment[address(_address)] / 100) - checkWithdrawals[address(_address)])
  else:
      if not checkRecentInvestment[address(_address)]:
          if checkWithdrawals[address(_address)] <= 0:
              return -checkWithdrawals[address(_address)]
      else:
          if checkRecentInvestment[address(_address)]:
              if checkRecentInvestment[address(_address)] * step / checkRecentInvestment[address(_address)] == step:
                  if not checkRecentInvestment[address(_address)] * step / 100:
                      if checkWithdrawals[address(_address)] <= 0:
                          return -checkWithdrawals[address(_address)]
                  else:
                      if checkRecentInvestment[address(_address)] * step / 100:
                          if checkRecentInvestment[address(_address)] * step / 100 * block.timestamp - stor2[address(_address)] / 60 / checkRecentInvestment[address(_address)] * step / 100 == block.timestamp - stor2[address(_address)] / 60:
                              if checkWithdrawals[address(_address)] <= checkRecentInvestment[address(_address)] * step / 100 * block.timestamp - stor2[address(_address)] / 60 / 1440:
                                  return ((checkRecentInvestment[address(_address)] * step / 100 * block.timestamp - stor2[address(_address)] / 60 / 1440) - checkWithdrawals[address(_address)])
  revert

def withdraw(): # not payable
  require stor2[caller] > 0
  require stor2[caller] <= block.timestamp
  if block.timestamp - stor2[caller] / 60 >= 4321:
      if not checkRecentInvestment[caller]:
          require checkWithdrawals[caller] <= 0
          if eth.balance(this.address) <= -checkWithdrawals[caller]:
              return 0
          if -checkWithdrawals[caller] > 0:
              require 0 >= checkWithdrawals[caller]
              checkWithdrawals[caller] = 0
              call caller with:
                 value -checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=-checkWithdrawals[caller])
      else:
          require checkRecentInvestment[caller]
          require 150 * checkRecentInvestment[caller] / checkRecentInvestment[caller] == 150
          require checkWithdrawals[caller] <= 150 * checkRecentInvestment[caller] / 100
          if eth.balance(this.address) <= (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller]:
              return 0
          if (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] > 0:
              require 150 * checkRecentInvestment[caller] / 100 >= checkWithdrawals[caller]
              checkWithdrawals[caller] = 150 * checkRecentInvestment[caller] / 100
              call caller with:
                 value (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=(150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller])
  else:
      if not checkRecentInvestment[caller]:
          require checkWithdrawals[caller] <= 0
          if eth.balance(this.address) <= -checkWithdrawals[caller]:
              return 0
          if -checkWithdrawals[caller] > 0:
              require 0 >= checkWithdrawals[caller]
              checkWithdrawals[caller] = 0
              call caller with:
                 value -checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=-checkWithdrawals[caller])
      else:
          require checkRecentInvestment[caller]
          require checkRecentInvestment[caller] * step / checkRecentInvestment[caller] == step
          if not checkRecentInvestment[caller] * step / 100:
              require checkWithdrawals[caller] <= 0
              if eth.balance(this.address) <= -checkWithdrawals[caller]:
                  return 0
              if -checkWithdrawals[caller] > 0:
                  require 0 >= checkWithdrawals[caller]
                  checkWithdrawals[caller] = 0
                  call caller with:
                     value -checkWithdrawals[caller] wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log Withdraw(
                        address user=caller,
                        uint256 amount=-checkWithdrawals[caller])
          else:
              require checkRecentInvestment[caller] * step / 100
              require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / checkRecentInvestment[caller] * step / 100 == block.timestamp - stor2[caller] / 60
              require checkWithdrawals[caller] <= checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
              if eth.balance(this.address) <= (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller]:
                  return 0
              if (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] > 0:
                  require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440 >= checkWithdrawals[caller]
                  checkWithdrawals[caller] = checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
                  call caller with:
                     value (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log Withdraw(
                        address user=caller,
                        uint256 amount=(checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller])
  return 1

def _fallback(?) payable: # default function
  require call.value >= minimum
  if checkInvestments[caller] > 0:
      require stor2[caller] > 0
      require stor2[caller] <= block.timestamp
      if block.timestamp - stor2[caller] / 60 >= 4321:
          if not checkRecentInvestment[caller]:
              require checkWithdrawals[caller] <= 0
              if eth.balance(this.address) > -checkWithdrawals[caller]:
                  if -checkWithdrawals[caller] > 0:
                      require 0 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 0
                      call caller with:
                         value -checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
          else:
              require checkRecentInvestment[caller]
              require 150 * checkRecentInvestment[caller] / checkRecentInvestment[caller] == 150
              require checkWithdrawals[caller] <= 150 * checkRecentInvestment[caller] / 100
              if eth.balance(this.address) > (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller]:
                  if (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] > 0:
                      require 150 * checkRecentInvestment[caller] / 100 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 150 * checkRecentInvestment[caller] / 100
                      call caller with:
                         value (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=(150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
      else:
          if not checkRecentInvestment[caller]:
              require checkWithdrawals[caller] <= 0
              if eth.balance(this.address) > -checkWithdrawals[caller]:
                  if -checkWithdrawals[caller] > 0:
                      require 0 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 0
                      call caller with:
                         value -checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
          else:
              require checkRecentInvestment[caller]
              require checkRecentInvestment[caller] * step / checkRecentInvestment[caller] == step
              if not checkRecentInvestment[caller] * step / 100:
                  require checkWithdrawals[caller] <= 0
                  if eth.balance(this.address) > -checkWithdrawals[caller]:
                      if -checkWithdrawals[caller] > 0:
                          require 0 >= checkWithdrawals[caller]
                          checkWithdrawals[caller] = 0
                          call caller with:
                             value -checkWithdrawals[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-checkWithdrawals[caller])
                      checkWithdrawals[caller] = 0
              else:
                  require checkRecentInvestment[caller] * step / 100
                  require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / checkRecentInvestment[caller] * step / 100 == block.timestamp - stor2[caller] / 60
                  require checkWithdrawals[caller] <= checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
                  if eth.balance(this.address) > (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller]:
                      if (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] > 0:
                          require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440 >= checkWithdrawals[caller]
                          checkWithdrawals[caller] = checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
                          call caller with:
                             value (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller])
                      checkWithdrawals[caller] = 0
  require checkInvestments[caller] + call.value >= checkInvestments[caller]
  checkInvestments[caller] += call.value
  checkRecentInvestment[caller] = call.value
  stor2[caller] = block.timestamp
  if not call.value:
      call ownerWallet with:
           gas 2300 wei
  else:
      require call.value
      require 5 * call.value / call.value == 5
      call ownerWallet with:
         value 5 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Invest(
        address investor=caller,
        uint256 amount=call.value)

def buy(address _referredBy) payable: 
  require call.value >= minimum
  if _referredBy:
      if _referredBy != caller:
          if checkInvestments[address(_referredBy)] >= stakingRequirement:
              if not call.value:
                  require checkReferral[address(_referredBy)] >= checkReferral[address(_referredBy)]
              else:
                  require call.value
                  require 5 * call.value / call.value == 5
                  require checkReferral[address(_referredBy)] + (5 * call.value / 100) >= checkReferral[address(_referredBy)]
                  checkReferral[address(_referredBy)] += 5 * call.value / 100
  if checkInvestments[caller] > 0:
      require stor2[caller] > 0
      require stor2[caller] <= block.timestamp
      if block.timestamp - stor2[caller] / 60 >= 4321:
          if not checkRecentInvestment[caller]:
              require checkWithdrawals[caller] <= 0
              if eth.balance(this.address) > -checkWithdrawals[caller]:
                  if -checkWithdrawals[caller] > 0:
                      require 0 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 0
                      call caller with:
                         value -checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
          else:
              require checkRecentInvestment[caller]
              require 150 * checkRecentInvestment[caller] / checkRecentInvestment[caller] == 150
              require checkWithdrawals[caller] <= 150 * checkRecentInvestment[caller] / 100
              if eth.balance(this.address) > (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller]:
                  if (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] > 0:
                      require 150 * checkRecentInvestment[caller] / 100 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 150 * checkRecentInvestment[caller] / 100
                      call caller with:
                         value (150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=(150 * checkRecentInvestment[caller] / 100) - checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
      else:
          if not checkRecentInvestment[caller]:
              require checkWithdrawals[caller] <= 0
              if eth.balance(this.address) > -checkWithdrawals[caller]:
                  if -checkWithdrawals[caller] > 0:
                      require 0 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = 0
                      call caller with:
                         value -checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=-checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
          else:
              require checkRecentInvestment[caller]
              require checkRecentInvestment[caller] * step / checkRecentInvestment[caller] == step
              if not checkRecentInvestment[caller] * step / 100:
                  require checkWithdrawals[caller] <= 0
                  if eth.balance(this.address) > -checkWithdrawals[caller]:
                      if -checkWithdrawals[caller] > 0:
                          require 0 >= checkWithdrawals[caller]
                          checkWithdrawals[caller] = 0
                          call caller with:
                             value -checkWithdrawals[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=-checkWithdrawals[caller])
                      checkWithdrawals[caller] = 0
              else:
                  require checkRecentInvestment[caller] * step / 100
                  require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / checkRecentInvestment[caller] * step / 100 == block.timestamp - stor2[caller] / 60
                  require checkWithdrawals[caller] <= checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
                  if eth.balance(this.address) > (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller]:
                      if (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] > 0:
                          require checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440 >= checkWithdrawals[caller]
                          checkWithdrawals[caller] = checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440
                          call caller with:
                             value (checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller] wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=caller,
                                uint256 amount=(checkRecentInvestment[caller] * step / 100 * block.timestamp - stor2[caller] / 60 / 1440) - checkWithdrawals[caller])
                      checkWithdrawals[caller] = 0
  require checkInvestments[caller] + call.value >= checkInvestments[caller]
  checkInvestments[caller] += call.value
  checkRecentInvestment[caller] = call.value
  stor2[caller] = block.timestamp
  if not call.value:
      call ownerWallet with:
           gas 2300 wei
  else:
      require call.value
      require 5 * call.value / call.value == 5
      call ownerWallet with:
         value 5 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Invest(
        address investor=caller,
        uint256 amount=call.value)


