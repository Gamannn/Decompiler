# Palkeoramix decompiler. 

def storage:
  checkInvestments is mapping of uint256 at storage 0
  stor1 is mapping of uint256 at storage 1
  checkWithdrawals is mapping of uint256 at storage 2
  checkReferral is mapping of uint256 at storage 3
  minimum is uint256 at storage 4
  step is uint256 at storage 5
  ownerWallet is address at storage 6
  owner is address at storage 7
  bountyManagerAddress is address at storage 8
  stor9 is address at storage 9

def checkReferral(address _hunter): # not payable
  return checkReferral[address(_hunter)]

def minimum(): # not payable
  return minimum

def checkInvestments(address _investor): # not payable
  return checkInvestments[address(_investor)]

def owner(): # not payable
  return owner

def ownerWallet(): # not payable
  return ownerWallet

def checkWithdrawals(address _investor): # not payable
  return checkWithdrawals[address(_investor)]

def bountyManager(): # not payable
  return bountyManagerAddress

def step(): # not payable
  return step

#
#  Regular functions
#

def transferOwnership(address newOwner, address newOwnerWallet): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner
  ownerWallet = newOwnerWallet

def updateReferral(address _hunter, uint256 _amount): # not payable
  require caller == bountyManagerAddress
  require checkReferral[address(_hunter)] + _amount >= checkReferral[address(_hunter)]
  checkReferral[address(_hunter)] += _amount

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
  require stor1[caller] <= block.timestamp
  if not checkInvestments[caller]:
      if checkWithdrawals[caller] <= 0:
          return -checkWithdrawals[caller]
  else:
      if checkInvestments[caller]:
          if checkInvestments[caller] * step / checkInvestments[caller] == step:
              if not checkInvestments[caller] * step / 100:
                  if checkWithdrawals[caller] <= 0:
                      return -checkWithdrawals[caller]
              else:
                  if checkInvestments[caller] * step / 100:
                      if checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / checkInvestments[caller] * step / 100 == block.timestamp - stor1[caller] / 60:
                          if checkWithdrawals[caller] <= checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600:
                              return ((checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller])
  revert

def getBalance(address _address): # not payable
  require stor1[address(_address)] <= block.timestamp
  if not checkInvestments[address(_address)]:
      if checkWithdrawals[address(_address)] <= 0:
          return -checkWithdrawals[address(_address)]
  else:
      if checkInvestments[address(_address)]:
          if checkInvestments[address(_address)] * step / checkInvestments[address(_address)] == step:
              if not checkInvestments[address(_address)] * step / 100:
                  if checkWithdrawals[address(_address)] <= 0:
                      return -checkWithdrawals[address(_address)]
              else:
                  if checkInvestments[address(_address)] * step / 100:
                      if checkInvestments[address(_address)] * step / 100 * block.timestamp - stor1[address(_address)] / 60 / checkInvestments[address(_address)] * step / 100 == block.timestamp - stor1[address(_address)] / 60:
                          if checkWithdrawals[address(_address)] <= checkInvestments[address(_address)] * step / 100 * block.timestamp - stor1[address(_address)] / 60 / 20 * 3600:
                              return ((checkInvestments[address(_address)] * step / 100 * block.timestamp - stor1[address(_address)] / 60 / 20 * 3600) - checkWithdrawals[address(_address)])
  revert

def withdraw(): # not payable
  require stor1[caller] > 0
  require stor1[caller] <= block.timestamp
  if not checkInvestments[caller]:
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
      require checkInvestments[caller]
      require checkInvestments[caller] * step / checkInvestments[caller] == step
      if not checkInvestments[caller] * step / 100:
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
          require checkInvestments[caller] * step / 100
          require checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / checkInvestments[caller] * step / 100 == block.timestamp - stor1[caller] / 60
          require checkWithdrawals[caller] <= checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600
          if eth.balance(this.address) <= (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller]:
              return 0
          if (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller] > 0:
              require checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600 >= checkWithdrawals[caller]
              checkWithdrawals[caller] = checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600
              call caller with:
                 value (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=(checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller])
  return 1

def _fallback(?) payable: # default function
  require call.value >= minimum
  if checkInvestments[caller] > 0:
      require stor1[caller] > 0
      require stor1[caller] <= block.timestamp
      if not checkInvestments[caller]:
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
          require checkInvestments[caller]
          require checkInvestments[caller] * step / checkInvestments[caller] == step
          if not checkInvestments[caller] * step / 100:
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
              require checkInvestments[caller] * step / 100
              require checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / checkInvestments[caller] * step / 100 == block.timestamp - stor1[caller] / 60
              require checkWithdrawals[caller] <= checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600
              if eth.balance(this.address) > (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller]:
                  if (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller] > 0:
                      require checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600 >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600
                      call caller with:
                         value (checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=(checkInvestments[caller] * step / 100 * block.timestamp - stor1[caller] / 60 / 20 * 3600) - checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
  require checkInvestments[caller] + call.value >= checkInvestments[caller]
  checkInvestments[caller] += call.value
  stor1[caller] = block.timestamp
  if not call.value / 100:
      call ownerWallet with:
           gas 2300 wei
  else:
      require call.value / 100
      require 5 * call.value / 100 / call.value / 100 == 5
      call ownerWallet with:
         value 5 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if not call.value / 100:
      call stor9 with:
           gas 2300 wei
  else:
      require call.value / 100
      require 5 * call.value / 100 / call.value / 100 == 5
      call stor9 with:
         value 5 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Invest(
        address investor=caller,
        uint256 amount=call.value)


