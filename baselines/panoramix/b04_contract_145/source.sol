# Palkeoramix decompiler. 

def storage:
  ownedBonus is mapping of uint256 at storage 0
  investorsAccounts is mapping of uint256 at storage 1
  finalTimestampOfBonusPeriod is uint256 at storage 2
  stor3 is address at storage 3
  fundariaTokenBuyAddress is address at storage 4
  stor5 is address at storage 5

def fundariaTokenBuyAddress(): # not payable
  return fundariaTokenBuyAddress

def ownedBonus(address _param1): # not payable
  return ownedBonus[_param1]

def investorsAccounts(address _param1): # not payable
  return investorsAccounts[_param1]

def finalTimestampOfBonusPeriod(): # not payable
  return finalTimestampOfBonusPeriod

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setOwnedBonus() payable: 
  if fundariaTokenBuyAddress == caller:
      ownedBonus[tx.origin] += call.value

def setRegisteringContractAddress(address _registeringContractAddress): # not payable
  if stor5 == caller:
      stor3 = _registeringContractAddress

def setFundariaTokenBuyAddress(address _fundariaTokenBuyAddress): # not payable
  if stor5 == caller:
      fundariaTokenBuyAddress = _fundariaTokenBuyAddress

def registerInvestorAccount(address accountAddress): # not payable
  if stor5 == caller:
      investorsAccounts[address(accountAddress)] = -1
  else:
      if stor3 == caller:
          investorsAccounts[address(accountAddress)] = -1

def setFinalTimestampOfBonusPeriod(uint256 _finalTimestampOfBonusPeriod): # not payable
  if stor5 == caller:
      if not finalTimestampOfBonusPeriod:
          finalTimestampOfBonusPeriod = _finalTimestampOfBonusPeriod
      else:
          if _finalTimestampOfBonusPeriod < finalTimestampOfBonusPeriod:
              finalTimestampOfBonusPeriod = _finalTimestampOfBonusPeriod

def withdrawBonus(): # not payable
  if ownedBonus[caller] <= 0:
      stop
  if block.timestamp <= finalTimestampOfBonusPeriod:
      stop
  ownedBonus[caller] = 0
  log BonusWithdrawn(
        address _address=ownedBonus[caller],
        uint256 _amount=caller)
  call caller with:
     value ownedBonus[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def fillInvestorAccountWithBonus(address accountAddress): # not payable
  if ownedBonus[caller] <= 0:
      stop
  if investorsAccounts[address(accountAddress)] != -1:
      if investorsAccounts[address(accountAddress)] <=′ 0:
          stop
  ownedBonus[caller] = 0
  investorsAccounts[address(accountAddress)] += ownedBonus[caller]
  log AccountFilledWithBonus(
        address accountAddress=ownedBonus[caller],
        uint256 bonusValue=ownedBonus[caller] + investorsAccounts[address(accountAddress)],
        int256 totalValue=accountAddress)
  call accountAddress with:
     value ownedBonus[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success


