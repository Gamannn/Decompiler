# Palkeoramix decompiler. 

const version = 1

def storage:
  state is uint8 at storage 0
  startTime is uint256 at storage 1
  totalRaised is uint256 at storage 2
  currentBalance is uint256 at storage 3
  preSaledeadline is uint256 at storage 4
  iCOdeadline is uint256 at storage 5
  completedAt is uint256 at storage 6
  tokenRewardAddress is address at storage 7
  creatorAddress is address at storage 8
  campaignUrl is array of uint256 at storage 9
  prices is array of uint256 at storage 10
  stor11 is uint256 at storage 11
  stor12 is uint256 at storage 12
  stor13 is uint256 at storage 13

def creator(): # not payable
  return creatorAddress

def preSaledeadline(): # not payable
  return preSaledeadline

def completedAt(): # not payable
  return completedAt

def tokenReward(): # not payable
  return tokenRewardAddress

def startTime(): # not payable
  return startTime

def ICOdeadline(): # not payable
  return iCOdeadline

def prices(uint256 _param1): # not payable
  require _param1 < 4
  return prices[_param1]

def state(): # not payable
  require state <= 2
  return state

def totalRaised(): # not payable
  return totalRaised

def currentBalance(): # not payable
  return currentBalance

def campaignUrl(): # not payable
  return campaignUrl[0 len campaignUrl.length]

#
#  Regular functions
#

def finished(): # not payable
  require state <= 2
  require state == 2
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  currentBalance = 0
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args creatorAddress, ext_call.return_data[0]
  require ext_call.success
  call creatorAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
  log LogContributorsPayout(
        address _addr=creatorAddress,
        uint256 _amount=ext_call.return_data[0])

def checkIfFundingCompleteOrExpired(): # not payable
  if block.timestamp <= preSaledeadline:
      if block.timestamp > iCOdeadline:
          require state <= 2
          if state == 1:
              state = 2
              completedAt = block.timestamp
              log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
              require state <= 2
              require state == 2
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.balanceOf(address account) with:
                   gas gas_remaining - 710 wei
                  args this.address
              require ext_call.success
              currentBalance = 0
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args creatorAddress, ext_call.return_data[0]
              require ext_call.success
              call creatorAddress with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
              log LogContributorsPayout(
                    address _addr=creatorAddress,
                    uint256 _amount=ext_call.return_data[0])
  else:
      if block.timestamp < iCOdeadline:
          state = 1
      else:
          if block.timestamp > iCOdeadline:
              require state <= 2
              if state == 1:
                  state = 2
                  completedAt = block.timestamp
                  log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
                  require state <= 2
                  require state == 2
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.balanceOf(address account) with:
                       gas gas_remaining - 710 wei
                      args this.address
                  require ext_call.success
                  currentBalance = 0
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args creatorAddress, ext_call.return_data[0]
                  require ext_call.success
                  call creatorAddress with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
                  log LogContributorsPayout(
                        address _addr=creatorAddress,
                        uint256 _amount=ext_call.return_data[0])

def contribute() payable: 
  require state <= 2
  require state != 2
  require call.value + totalRaised >= totalRaised
  totalRaised += call.value
  currentBalance = call.value + totalRaised
  require state <= 2
  if state:
      require state <= 2
      if state:
          require state <= 2
          if state:
              require state <= 2
              require state == 1
              if call.value:
                  require call.value
                  require stor13 * call.value / call.value == stor13
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args caller, stor13 * call.value
              require ext_call.success
              log LogFundingReceived(
                    address _addr=caller,
                    uint256 _amount=call.value,
                    uint256 _currentTotal=totalRaised)
              log LogContributorsPayout(
                    address _addr=caller,
                    uint256 _amount=stor13 * call.value)
          else:
              if block.timestamp >= startTime + (504 * 24 * 3600):
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if call.value:
                      require call.value
                      require stor12 * call.value / call.value == stor12
                  require (stor12 * call.value) + totalRaised >= totalRaised
                  require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor12 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor12 * call.value)
      else:
          if block.timestamp < startTime + (336 * 24 * 3600):
              if call.value:
                  require call.value
                  require stor11 * call.value / call.value == stor11
              require (stor11 * call.value) + totalRaised >= totalRaised
              require (stor11 * call.value) + totalRaised <= 10000000 * 10^18
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args caller, stor11 * call.value
              require ext_call.success
              log LogFundingReceived(
                    address _addr=caller,
                    uint256 _amount=call.value,
                    uint256 _currentTotal=totalRaised)
              log LogContributorsPayout(
                    address _addr=caller,
                    uint256 _amount=stor11 * call.value)
          else:
              require state <= 2
              if state:
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if block.timestamp >= startTime + (504 * 24 * 3600):
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if call.value:
                          require call.value
                          require stor12 * call.value / call.value == stor12
                      require (stor12 * call.value) + totalRaised >= totalRaised
                      require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor12 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor12 * call.value)
  else:
      if block.timestamp < startTime + (168 * 24 * 3600):
          if call.value:
              require call.value
              require prices.length * call.value / call.value == prices.length
          require (prices.length * call.value) + totalRaised >= totalRaised
          require (prices.length * call.value) + totalRaised <= 10000000 * 10^18
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args caller, prices.length * call.value
          require ext_call.success
          log LogFundingReceived(
                address _addr=caller,
                uint256 _amount=call.value,
                uint256 _currentTotal=totalRaised)
          log LogContributorsPayout(
                address _addr=caller,
                uint256 _amount=prices.length * call.value)
      else:
          require state <= 2
          if state:
              require state <= 2
              if state:
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if block.timestamp >= startTime + (504 * 24 * 3600):
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if call.value:
                          require call.value
                          require stor12 * call.value / call.value == stor12
                      require (stor12 * call.value) + totalRaised >= totalRaised
                      require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor12 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor12 * call.value)
          else:
              if block.timestamp < startTime + (336 * 24 * 3600):
                  if call.value:
                      require call.value
                      require stor11 * call.value / call.value == stor11
                  require (stor11 * call.value) + totalRaised >= totalRaised
                  require (stor11 * call.value) + totalRaised <= 10000000 * 10^18
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor11 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor11 * call.value)
              else:
                  require state <= 2
                  if state:
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if block.timestamp >= startTime + (504 * 24 * 3600):
                          require state <= 2
                          require state == 1
                          if call.value:
                              require call.value
                              require stor13 * call.value / call.value == stor13
                          require ext_code.size(tokenRewardAddress)
                          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                               gas gas_remaining - 710 wei
                              args caller, stor13 * call.value
                          require ext_call.success
                          log LogFundingReceived(
                                address _addr=caller,
                                uint256 _amount=call.value,
                                uint256 _currentTotal=totalRaised)
                          log LogContributorsPayout(
                                address _addr=caller,
                                uint256 _amount=stor13 * call.value)
                      else:
                          if call.value:
                              require call.value
                              require stor12 * call.value / call.value == stor12
                          require (stor12 * call.value) + totalRaised >= totalRaised
                          require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                          require ext_code.size(tokenRewardAddress)
                          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                               gas gas_remaining - 710 wei
                              args caller, stor12 * call.value
                          require ext_call.success
                          log LogFundingReceived(
                                address _addr=caller,
                                uint256 _amount=call.value,
                                uint256 _currentTotal=totalRaised)
                          log LogContributorsPayout(
                                address _addr=caller,
                                uint256 _amount=stor12 * call.value)
  if block.timestamp <= preSaledeadline:
      if block.timestamp > iCOdeadline:
          require state <= 2
          if state == 1:
              state = 2
              completedAt = block.timestamp
              log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
              require state <= 2
              require state == 2
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.balanceOf(address account) with:
                   gas gas_remaining - 710 wei
                  args this.address
              require ext_call.success
              currentBalance = 0
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args creatorAddress, ext_call.return_data[0]
              require ext_call.success
              call creatorAddress with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
              log LogContributorsPayout(
                    address _addr=creatorAddress,
                    uint256 _amount=ext_call.return_data[0])
  else:
      if block.timestamp < iCOdeadline:
          state = 1
      else:
          if block.timestamp > iCOdeadline:
              require state <= 2
              if state == 1:
                  state = 2
                  completedAt = block.timestamp
                  log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
                  require state <= 2
                  require state == 2
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.balanceOf(address account) with:
                       gas gas_remaining - 710 wei
                      args this.address
                  require ext_call.success
                  currentBalance = 0
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args creatorAddress, ext_call.return_data[0]
                  require ext_call.success
                  call creatorAddress with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
                  log LogContributorsPayout(
                        address _addr=creatorAddress,
                        uint256 _amount=ext_call.return_data[0])

def _fallback(?) payable: # default function
  require call.value > 10^15
  require state <= 2
  require state != 2
  require call.value + totalRaised >= totalRaised
  totalRaised += call.value
  currentBalance = call.value + totalRaised
  require state <= 2
  if state:
      require state <= 2
      if state:
          require state <= 2
          if state:
              require state <= 2
              require state == 1
              if call.value:
                  require call.value
                  require stor13 * call.value / call.value == stor13
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args caller, stor13 * call.value
              require ext_call.success
              log LogFundingReceived(
                    address _addr=caller,
                    uint256 _amount=call.value,
                    uint256 _currentTotal=totalRaised)
              log LogContributorsPayout(
                    address _addr=caller,
                    uint256 _amount=stor13 * call.value)
          else:
              if block.timestamp >= startTime + (504 * 24 * 3600):
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if call.value:
                      require call.value
                      require stor12 * call.value / call.value == stor12
                  require (stor12 * call.value) + totalRaised >= totalRaised
                  require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor12 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor12 * call.value)
      else:
          if block.timestamp < startTime + (336 * 24 * 3600):
              if call.value:
                  require call.value
                  require stor11 * call.value / call.value == stor11
              require (stor11 * call.value) + totalRaised >= totalRaised
              require (stor11 * call.value) + totalRaised <= 10000000 * 10^18
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args caller, stor11 * call.value
              require ext_call.success
              log LogFundingReceived(
                    address _addr=caller,
                    uint256 _amount=call.value,
                    uint256 _currentTotal=totalRaised)
              log LogContributorsPayout(
                    address _addr=caller,
                    uint256 _amount=stor11 * call.value)
          else:
              require state <= 2
              if state:
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if block.timestamp >= startTime + (504 * 24 * 3600):
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if call.value:
                          require call.value
                          require stor12 * call.value / call.value == stor12
                      require (stor12 * call.value) + totalRaised >= totalRaised
                      require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor12 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor12 * call.value)
  else:
      if block.timestamp < startTime + (168 * 24 * 3600):
          if call.value:
              require call.value
              require prices.length * call.value / call.value == prices.length
          require (prices.length * call.value) + totalRaised >= totalRaised
          require (prices.length * call.value) + totalRaised <= 10000000 * 10^18
          require ext_code.size(tokenRewardAddress)
          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args caller, prices.length * call.value
          require ext_call.success
          log LogFundingReceived(
                address _addr=caller,
                uint256 _amount=call.value,
                uint256 _currentTotal=totalRaised)
          log LogContributorsPayout(
                address _addr=caller,
                uint256 _amount=prices.length * call.value)
      else:
          require state <= 2
          if state:
              require state <= 2
              if state:
                  require state <= 2
                  require state == 1
                  if call.value:
                      require call.value
                      require stor13 * call.value / call.value == stor13
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor13 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor13 * call.value)
              else:
                  if block.timestamp >= startTime + (504 * 24 * 3600):
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if call.value:
                          require call.value
                          require stor12 * call.value / call.value == stor12
                      require (stor12 * call.value) + totalRaised >= totalRaised
                      require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor12 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor12 * call.value)
          else:
              if block.timestamp < startTime + (336 * 24 * 3600):
                  if call.value:
                      require call.value
                      require stor11 * call.value / call.value == stor11
                  require (stor11 * call.value) + totalRaised >= totalRaised
                  require (stor11 * call.value) + totalRaised <= 10000000 * 10^18
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args caller, stor11 * call.value
                  require ext_call.success
                  log LogFundingReceived(
                        address _addr=caller,
                        uint256 _amount=call.value,
                        uint256 _currentTotal=totalRaised)
                  log LogContributorsPayout(
                        address _addr=caller,
                        uint256 _amount=stor11 * call.value)
              else:
                  require state <= 2
                  if state:
                      require state <= 2
                      require state == 1
                      if call.value:
                          require call.value
                          require stor13 * call.value / call.value == stor13
                      require ext_code.size(tokenRewardAddress)
                      call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                           gas gas_remaining - 710 wei
                          args caller, stor13 * call.value
                      require ext_call.success
                      log LogFundingReceived(
                            address _addr=caller,
                            uint256 _amount=call.value,
                            uint256 _currentTotal=totalRaised)
                      log LogContributorsPayout(
                            address _addr=caller,
                            uint256 _amount=stor13 * call.value)
                  else:
                      if block.timestamp >= startTime + (504 * 24 * 3600):
                          require state <= 2
                          require state == 1
                          if call.value:
                              require call.value
                              require stor13 * call.value / call.value == stor13
                          require ext_code.size(tokenRewardAddress)
                          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                               gas gas_remaining - 710 wei
                              args caller, stor13 * call.value
                          require ext_call.success
                          log LogFundingReceived(
                                address _addr=caller,
                                uint256 _amount=call.value,
                                uint256 _currentTotal=totalRaised)
                          log LogContributorsPayout(
                                address _addr=caller,
                                uint256 _amount=stor13 * call.value)
                      else:
                          if call.value:
                              require call.value
                              require stor12 * call.value / call.value == stor12
                          require (stor12 * call.value) + totalRaised >= totalRaised
                          require (stor12 * call.value) + totalRaised <= 10000000 * 10^18
                          require ext_code.size(tokenRewardAddress)
                          call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                               gas gas_remaining - 710 wei
                              args caller, stor12 * call.value
                          require ext_call.success
                          log LogFundingReceived(
                                address _addr=caller,
                                uint256 _amount=call.value,
                                uint256 _currentTotal=totalRaised)
                          log LogContributorsPayout(
                                address _addr=caller,
                                uint256 _amount=stor12 * call.value)
  if block.timestamp <= preSaledeadline:
      if block.timestamp > iCOdeadline:
          require state <= 2
          if state == 1:
              state = 2
              completedAt = block.timestamp
              log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
              require state <= 2
              require state == 2
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.balanceOf(address account) with:
                   gas gas_remaining - 710 wei
                  args this.address
              require ext_call.success
              currentBalance = 0
              require ext_code.size(tokenRewardAddress)
              call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining - 710 wei
                  args creatorAddress, ext_call.return_data[0]
              require ext_call.success
              call creatorAddress with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
              log LogContributorsPayout(
                    address _addr=creatorAddress,
                    uint256 _amount=ext_call.return_data[0])
  else:
      if block.timestamp < iCOdeadline:
          state = 1
      else:
          if block.timestamp > iCOdeadline:
              require state <= 2
              if state == 1:
                  state = 2
                  completedAt = block.timestamp
                  log LogFundingSuccessful(uint256 _totalRaised=totalRaised)
                  require state <= 2
                  require state == 2
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.balanceOf(address account) with:
                       gas gas_remaining - 710 wei
                      args this.address
                  require ext_call.success
                  currentBalance = 0
                  require ext_code.size(tokenRewardAddress)
                  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
                       gas gas_remaining - 710 wei
                      args creatorAddress, ext_call.return_data[0]
                  require ext_call.success
                  call creatorAddress with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  log LogBeneficiaryPaid(address _beneficiaryAddress=creatorAddress)
                  log LogContributorsPayout(
                        address _addr=creatorAddress,
                        uint256 _amount=ext_call.return_data[0])


