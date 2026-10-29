# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  stor1 is address at storage 1
  stor2 is address at storage 2
  stor3 is address at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint256 at storage 7
  balanceOf is mapping of uint256 at storage 8
  stor9 is uint8 at storage 9
  stor9 is uint8 at storage 9 offset 8
  stor9 is uint8 at storage 9 offset 16
  stor9 is uint8 at storage 9 offset 24
  stor9 is uint8 at storage 9 offset 32
  stor9 is uint8 at storage 9 offset 40
  stor9 is uint256 at storage 9 offset 32
  stor9 is uint256 at storage 9 offset 24
  stor9 is uint256 at storage 9 offset 16
  stor9 is uint256 at storage 9 offset 8

def balanceOf(address account): # not payable
  return balanceOf[account]

#
#  Regular functions
#

def endOfRewardsConfirmed(bool isEndNow): # not payable
  require caller == stor1
  if bool(uint8(stor9.field_40)) != 1:
      stop
  if isEndNow != 1:
      stop
  selfdestruct(stor1)

def endOfRewards(bool isEndNow): # not payable
  require caller == stor1

def transferOr(address _Or): # not payable
  require caller == stor1
  stor1 = _Or

def setContrAddr(address tkn_ma_addr, address ico_ma_addr): # not payable
  require caller == stor1
  stor2 = tkn_ma_addr
  stor3 = ico_ma_addr
  return 1

def viewMyContribution(bool show): # not payable
  if show != 1:
      return 0
  if bool(uint8(stor9.field_16)) != 1:
      return 0
  return balanceOf[caller]

def unlockFundrBal(bool unlockFundersBalance_): # not payable
  require caller == stor1
  if block.timestamp < stor6:
      return 0
  Mask(232, 0, stor9.field_24) = Mask(232, 0, unlockFundersBalance_)
  return 1

def viewAllControls(bool show): # not payable
  require caller == stor1
  if show != 1:
      return 0
  return bool(uint8(stor9.field_32)), 
         bool(uint8(stor9.field_16)),
         bool(uint8(stor9.field_8)),
         bool(uint8(stor9.field_0)),
         bool(uint8(stor9.field_24))

def setFundingGoal(uint256 fundingGoalInEthers, bool resetForUnexpected): # not payable
  require caller == stor1
  if not uint8(stor9.field_32):
      stor4 = 10^18 * fundingGoalInEthers
      Mask(224, 0, stor9.field_32) = 1
  else:
      if resetForUnexpected == 1:
          stor4 = 10^18 * fundingGoalInEthers
          Mask(224, 0, stor9.field_32) = 1
  return 1

def checkGoalReached(): # not payable
  if block.timestamp >= stor6:
      if bool(uint8(stor9.field_16)) == 1:
          if stor5 < stor4:
              uint8(stor9.field_0) = 0
          else:
              uint8(stor9.field_0) = 1
              log GoalReached(
                    address recipient=stor0,
                    uint256 totalAmountRaised=stor5)
              Mask(248, 0, stor9.field_8) = 1

def startOrHoldCrowdSale(bool setStartCrowdSale, bool crowdsaleStart_, bool setDuration, uint256 durationInMinutes, bool resetAmountRaisedAndWithdrawnToZero): # not payable
  require caller == stor1
  if setDuration == 1:
      stor6 = block.timestamp + (60 * durationInMinutes)
  if setStartCrowdSale == 1:
      Mask(240, 0, stor9.field_16) = Mask(240, 0, crowdsaleStart_)
      Mask(248, 0, stor9.field_8) = 0
      Mask(232, 0, stor9.field_24) = 0
  if resetAmountRaisedAndWithdrawnToZero == 1:
      stor5 = 0
      stor7 = 0
  return 1

def withdrawFund(uint256 withdrawAmount, bool withdrawTotalAmountBalance): # not payable
  require caller == stor1
  if not uint8(stor9.field_0):
      return 0
  if stor0 != caller:
      return 0
  if uint8(stor9.field_24):
      return 0
  if withdrawTotalAmountBalance != 1:
      require eth.balance(this.address) >= withdrawAmount
      require stor7 + withdrawAmount >= stor7
      stor7 += withdrawAmount
      call stor0 with:
         value withdrawAmount wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log FundOrPaymentTransfer(
            address beneficiary=stor0,
            uint256 amount=withdrawAmount)
  else:
      require stor7 <= stor5
      require eth.balance(this.address) >= stor5 - stor7
      require stor5 >= stor7
      stor7 = stor5
      call stor0 with:
         value stor5 - stor7 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log FundOrPaymentTransfer(
            address beneficiary=stor0,
            uint256 amount=stor5 - stor7)
  return 1

def _fallback(?) payable: # default function
  if stor1 != caller:
      require not uint8(stor9.field_8)
      require bool(uint8(stor9.field_16)) == 1
      require ext_code.size(stor2)
      call stor2.buyCoinsCrowdSale(address buyer, uint256 payment, address crowdSaleContr) with:
           gas gas_remaining - 710 wei
          args caller, call.value, this.address
      require ext_call.success
      require bool(ext_call.return_data[0]) == 1
      if ext_call.return_data[32] > 0:
          call caller with:
             value ext_call.return_data[32] wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          log FundOrPaymentTransfer(
                address beneficiary=caller,
                uint256 amount=ext_call.return_data[32])
          require ext_call.return_data[32] <= call.value
      require balanceOf[caller] + call.value - ext_call.return_data[32] >= balanceOf[caller]
      balanceOf[caller] = balanceOf[caller] + call.value - ext_call.return_data[32]
      require stor5 + call.value - ext_call.return_data[32] >= stor5
      stor5 = stor5 + call.value - ext_call.return_data[32]
      log FundTransfer(
            address backer=caller,
            uint256 amount=call.value - ext_call.return_data[32],
            bool isContribution=1)

def viewCrowdSaleLive(bool show, bool showFundsInWei): # not payable
  if show != 1:
      return 0
  if bool(uint8(stor9.field_16)) != 1:
      return 0
  if stor6 < block.timestamp:
      require ext_code.size(stor3)
      call stor3.getPrices() with:
           gas gas_remaining - 710 wei
      require ext_call.success
      if not showFundsInWei:
          return stor4 / 10^18, ext_call.return_data[32 len 64], 0, ext_call.return_data[0], bool(uint8(stor9.field_0))
      if showFundsInWei != 1:
          return 0, ext_call.return_data[32 len 64], 0, 0, 0
      return stor4, ext_call.return_data[32 len 64], 0, ext_call.return_data[0], bool(uint8(stor9.field_0))
  require block.timestamp <= stor6
  require ext_code.size(stor3)
  call stor3.getPrices() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  if not showFundsInWei:
      return stor4 / 10^18, 
             ext_call.return_data[32 len 64],
             stor6 - block.timestamp / 60,
             ext_call.return_data[0],
             bool(uint8(stor9.field_0))
  if showFundsInWei != 1:
      return 0, ext_call.return_data[32 len 64], stor6 - block.timestamp / 60, 0, 0
  return stor4, 
         ext_call.return_data[32 len 64],
         stor6 - block.timestamp / 60,
         ext_call.return_data[0],
         bool(uint8(stor9.field_0))

def safeWithdrawal(): # not payable
  if block.timestamp >= stor6:
      if not uint8(stor9.field_0):
          if stor1 != caller:
              balanceOf[caller] = 0
              if balanceOf[caller] > 0:
                  require eth.balance(this.address) >= balanceOf[caller]
                  call caller with:
                     value balanceOf[caller] wei
                       gas 2300 * is_zero(value) wei
                  if ext_call.success:
                      log FundTransfer(
                            address backer=caller,
                            uint256 amount=balanceOf[caller],
                            bool isContribution=0)
                      require stor7 + balanceOf[caller] >= stor7
                      stor7 += balanceOf[caller]
      else:
          if bool(uint8(stor9.field_24)) == 1:
              if stor1 != caller:
                  balanceOf[caller] = 0
                  if balanceOf[caller] > 0:
                      require eth.balance(this.address) >= balanceOf[caller]
                      call caller with:
                         value balanceOf[caller] wei
                           gas 2300 * is_zero(value) wei
                      if ext_call.success:
                          log FundTransfer(
                                address backer=caller,
                                uint256 amount=balanceOf[caller],
                                bool isContribution=0)
                          require stor7 + balanceOf[caller] >= stor7
                          stor7 += balanceOf[caller]


