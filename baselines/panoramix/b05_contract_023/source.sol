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
  require _amount + checkReferral[address(_hunter)] >= checkReferral[address(_hunter)]
  checkReferral[address(_hunter)] += _amount

def bounty(): # not payable
  if checkReferral[caller] >= minimum:
      if checkReferral[caller] < eth.balance(this.address):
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
      if step * checkInvestments[caller] / checkInvestments[caller] == step:
          if not step * checkInvestments[caller] / 100:
              if checkWithdrawals[caller] <= 0:
                  return -checkWithdrawals[caller]
          else:
              if block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / step * checkInvestments[caller] / 100 == block.timestamp - stor1[caller] / 60:
                  if checkWithdrawals[caller] <= block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440:
                      return ((block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller])
  revert

def getBalance(address _address): # not payable
  require stor1[address(_address)] <= block.timestamp
  if not checkInvestments[address(_address)]:
      if checkWithdrawals[address(_address)] <= 0:
          return -checkWithdrawals[address(_address)]
  else:
      if step * checkInvestments[address(_address)] / checkInvestments[address(_address)] == step:
          if not step * checkInvestments[address(_address)] / 100:
              if checkWithdrawals[address(_address)] <= 0:
                  return -checkWithdrawals[address(_address)]
          else:
              if block.timestamp - stor1[address(_address)] / 60 * step * checkInvestments[address(_address)] / 100 / step * checkInvestments[address(_address)] / 100 == block.timestamp - stor1[address(_address)] / 60:
                  if checkWithdrawals[address(_address)] <= block.timestamp - stor1[address(_address)] / 60 * step * checkInvestments[address(_address)] / 100 / 1440:
                      return ((block.timestamp - stor1[address(_address)] / 60 * step * checkInvestments[address(_address)] / 100 / 1440) - checkWithdrawals[address(_address)])
  revert

def withdraw(): # not payable
  require 0 < stor1[caller]
  require stor1[caller] <= block.timestamp
  if not checkInvestments[caller]:
      require checkWithdrawals[caller] <= 0
      if -checkWithdrawals[caller] >= eth.balance(this.address):
          return 0
      if -checkWithdrawals[caller] > 0:
          require -checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
          checkWithdrawals[caller] -= checkWithdrawals[caller]
          call caller with:
             value -checkWithdrawals[caller] wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log Withdraw(
                address user=caller,
                uint256 amount=-checkWithdrawals[caller])
  else:
      require step * checkInvestments[caller] / checkInvestments[caller] == step
      if not step * checkInvestments[caller] / 100:
          require checkWithdrawals[caller] <= 0
          if -checkWithdrawals[caller] >= eth.balance(this.address):
              return 0
          if -checkWithdrawals[caller] > 0:
              require -checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
              checkWithdrawals[caller] -= checkWithdrawals[caller]
              call caller with:
                 value -checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=-checkWithdrawals[caller])
      else:
          require block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / step * checkInvestments[caller] / 100 == block.timestamp - stor1[caller] / 60
          require checkWithdrawals[caller] <= block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440
          if (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] >= eth.balance(this.address):
              return 0
          if (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] > 0:
              require (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
              checkWithdrawals[caller] = (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] + checkWithdrawals[caller]
              call caller with:
                 value (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log Withdraw(
                    address user=caller,
                    uint256 amount=(block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller])
  return 1

def _fallback(?) payable: # default function
  require call.value >= minimum
  if checkInvestments[caller] > 0:
      require 0 < stor1[caller]
      require stor1[caller] <= block.timestamp
      if not checkInvestments[caller]:
          require checkWithdrawals[caller] <= 0
          if -checkWithdrawals[caller] < eth.balance(this.address):
              if -checkWithdrawals[caller] > 0:
                  require -checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
                  checkWithdrawals[caller] -= checkWithdrawals[caller]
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
          require step * checkInvestments[caller] / checkInvestments[caller] == step
          if not step * checkInvestments[caller] / 100:
              require checkWithdrawals[caller] <= 0
              if -checkWithdrawals[caller] < eth.balance(this.address):
                  if -checkWithdrawals[caller] > 0:
                      require -checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
                      checkWithdrawals[caller] -= checkWithdrawals[caller]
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
              require block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / step * checkInvestments[caller] / 100 == block.timestamp - stor1[caller] / 60
              require checkWithdrawals[caller] <= block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440
              if (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] < eth.balance(this.address):
                  if (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] > 0:
                      require (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] + checkWithdrawals[caller] >= checkWithdrawals[caller]
                      checkWithdrawals[caller] = (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] + checkWithdrawals[caller]
                      call caller with:
                         value (block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller] wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=caller,
                            uint256 amount=(block.timestamp - stor1[caller] / 60 * step * checkInvestments[caller] / 100 / 1440) - checkWithdrawals[caller])
                  checkWithdrawals[caller] = 0
  require call.value + checkInvestments[caller] >= checkInvestments[caller]
  checkInvestments[caller] += call.value
  stor1[caller] = block.timestamp
  if not call.value / 1000:
      call ownerWallet with:
           gas 2300 wei
  else:
      require 5 * call.value / 1000 / call.value / 1000 == 5
      call ownerWallet with:
         value 5 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if not call.value / 1000:
      call stor9 with:
           gas 2300 wei
  else:
      require 5 * call.value / 1000 / call.value / 1000 == 5
      call stor9 with:
         value 5 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Invest(
        address investor=caller,
        uint256 amount=call.value)


