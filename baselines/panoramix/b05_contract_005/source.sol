# Palkeoramix decompiler. 

const NEXT_POT_FRAC_BOT = 2
const BASE_DURATION = 5400
const MINIMUM_DURATION = 1800
const MIN_LEADER_FRAC_TOP = 5
const DEVELOPER_FEE_FRAC_TOP = 5
const NEXT_POT_FRAC_TOP = 1
const DIVIDEND_FUND_FRAC_BOT = 100
const DIVIDEND_FUND_FRAC_TOP = 20
const DEVELOPER_FEE_FRAC_BOT = 100
const DURATION_DECREASE_PER_ETHER = 120
const MIN_LEADER_FRAC_BOT = 1000

def storage:
  stor0 is address at storage 0
  earnings is mapping of uint256 at storage 1
  dividendShares is mapping of uint256 at storage 2
  totalDividendShares is uint256 at storage 3
  dividendFund is uint256 at storage 4
  round is uint256 at storage 5
  stor6 is uint256 at storage 6 offset 1
  pot is uint256 at storage 6
  leaderAddress is address at storage 7
  deadline is uint256 at storage 8

def round(): # not payable
  return round

def dividendFund(): # not payable
  return dividendFund

def deadline(): # not payable
  return deadline

def leader(): # not payable
  return leaderAddress

def pot(): # not payable
  return pot

def earnings(address _param1): # not payable
  return earnings[_param1]

def totalDividendShares(): # not payable
  return totalDividendShares

def dividendShares(address _param1): # not payable
  return dividendShares[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def withdrawDividends(): # not payable
  require dividendShares[caller] > 0
  require dividendShares[caller] <= totalDividendShares
  if not dividendFund:
      require totalDividendShares
      require 0 / totalDividendShares <= eth.balance(this.address)
      dividendShares[caller] = 0
      require dividendShares[caller] <= totalDividendShares
      totalDividendShares -= dividendShares[caller]
      require 0 / totalDividendShares <= dividendFund
      dividendFund -= 0 / totalDividendShares
      call caller with:
         value 0 / totalDividendShares wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log DividendsWithdrawal(
            uint256 _timestamp=block.timestamp,
            address _address=caller,
            uint256 _dividendShares=dividendShares[caller],
            uint256 _amount=0 / totalDividendShares,
            uint256 _newTotalDividendShares=totalDividendShares,
            uint256 _newDividendFund=dividendFund)
  else:
      require dividendFund
      require dividendFund * dividendShares[caller] / dividendFund == dividendShares[caller]
      require totalDividendShares
      require dividendFund * dividendShares[caller] / totalDividendShares <= eth.balance(this.address)
      dividendShares[caller] = 0
      require dividendShares[caller] <= totalDividendShares
      totalDividendShares -= dividendShares[caller]
      require dividendFund * dividendShares[caller] / totalDividendShares <= dividendFund
      dividendFund -= dividendFund * dividendShares[caller] / totalDividendShares
      call caller with:
         value dividendFund * dividendShares[caller] / totalDividendShares wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log DividendsWithdrawal(
            uint256 _timestamp=block.timestamp,
            address _address=caller,
            uint256 _dividendShares=dividendShares[caller],
            uint256 _amount=dividendFund * dividendShares[caller] / totalDividendShares,
            uint256 _newTotalDividendShares=totalDividendShares,
            uint256 _newDividendFund=dividendFund)

def withdrawEarnings(): # not payable
  if block.timestamp > deadline:
      if not pot:
          require 0 <= pot
          log Winner(
                uint256 _timestamp=block.timestamp,
                address _address=leaderAddress,
                uint256 _earnings=pot,
                uint256 _deadline=deadline)
          require earnings[stor7] + pot >= earnings[stor7]
          earnings[stor7] += pot
          round++
          pot = 0
      else:
          require pot
          require pot / pot == 1
          require stor6 <= pot
          log Winner(
                uint256 _timestamp=block.timestamp,
                address _address=leaderAddress,
                uint256 _earnings=pot - stor6,
                uint256 _deadline=deadline)
          require earnings[stor7] + pot - stor6 >= earnings[stor7]
          earnings[stor7] = earnings[stor7] + pot - stor6
          round++
          pot = stor6
      leaderAddress = stor0
      require 120 * pot / 10^18 / 120 == pot / 10^18
      require (120 * pot / 10^18) + 1800 >= 1800
      if (120 * pot / 10^18) + 1800 > 5400:
          require block.timestamp + 1800 >= block.timestamp
          deadline = block.timestamp + 1800
      else:
          require 120 * pot / 10^18 <= 5400
          require block.timestamp + (-120 * pot / 10^18) + 5400 >= block.timestamp
          deadline = block.timestamp + (-120 * pot / 10^18) + 5400
      log NewRound(
            uint256 _timestamp=block.timestamp,
            uint256 _round=round,
            uint256 _initialPot=pot)
      log NewLeader(
            uint256 _timestamp=block.timestamp,
            address _address=leaderAddress,
            uint256 _newPot=pot,
            uint256 _newDeadline=deadline)
  require earnings[caller] > 0
  require earnings[caller] <= eth.balance(this.address)
  earnings[caller] = 0
  call caller with:
     value earnings[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log EarningsWithdrawal(
        uint256 _timestamp=block.timestamp,
        address _address=caller,
        uint256 _amount=earnings[caller])

def bid() payable: 
  if block.timestamp > deadline:
      if not pot:
          require 0 <= pot
          log Winner(
                uint256 _timestamp=block.timestamp,
                address _address=leaderAddress,
                uint256 _earnings=pot,
                uint256 _deadline=deadline)
          require earnings[stor7] + pot >= earnings[stor7]
          earnings[stor7] += pot
          round++
          pot = 0
      else:
          require pot
          require pot / pot == 1
          require stor6 <= pot
          log Winner(
                uint256 _timestamp=block.timestamp,
                address _address=leaderAddress,
                uint256 _earnings=pot - stor6,
                uint256 _deadline=deadline)
          require earnings[stor7] + pot - stor6 >= earnings[stor7]
          earnings[stor7] = earnings[stor7] + pot - stor6
          round++
          pot = stor6
      leaderAddress = stor0
      require 120 * pot / 10^18 / 120 == pot / 10^18
      require (120 * pot / 10^18) + 1800 >= 1800
      if (120 * pot / 10^18) + 1800 > 5400:
          require block.timestamp + 1800 >= block.timestamp
          deadline = block.timestamp + 1800
      else:
          require 120 * pot / 10^18 <= 5400
          require block.timestamp + (-120 * pot / 10^18) + 5400 >= block.timestamp
          deadline = block.timestamp + (-120 * pot / 10^18) + 5400
      log NewRound(
            uint256 _timestamp=block.timestamp,
            uint256 _round=round,
            uint256 _initialPot=pot)
      log NewLeader(
            uint256 _timestamp=block.timestamp,
            address _address=leaderAddress,
            uint256 _newPot=pot,
            uint256 _newDeadline=deadline)
  if not pot:
      if not call.value:
          if not call.value:
              if 0 <= call.value:
                  if earnings[stor0] >= earnings[stor0]:
                      if dividendFund >= dividendFund:
                          if pot + call.value >= pot:
                              pot += call.value
                              log Bid(
                                    uint256 _timestamp=block.timestamp,
                                    address _address=caller,
                                    uint256 _amount=call.value,
                                    uint256 _newPot=pot)
                              if call.value < 0:
                                  stop
          else:
              if call.value:
                  if 20 * call.value / call.value == 20:
                      if 0 <= call.value:
                          if 20 * call.value / 100 <= call.value:
                              if earnings[stor0] >= earnings[stor0]:
                                  if dividendFund + (20 * call.value / 100) >= dividendFund:
                                      dividendFund += 20 * call.value / 100
                                      if pot + call.value - (20 * call.value / 100) >= pot:
                                          pot = pot + call.value - (20 * call.value / 100)
                                          log Bid(
                                                uint256 _timestamp=block.timestamp,
                                                address _address=caller,
                                                uint256 _amount=call.value,
                                                uint256 _newPot=pot)
                                          if call.value < 0:
                                              stop
      else:
          if call.value:
              if 5 * call.value / call.value == 5:
                  if not call.value:
                      if 5 * call.value / 100 <= call.value:
                          if 0 <= call.value - (5 * call.value / 100):
                              if earnings[stor0] + (5 * call.value / 100) >= earnings[stor0]:
                                  earnings[stor0] += 5 * call.value / 100
                                  if dividendFund >= dividendFund:
                                      if pot + call.value - (5 * call.value / 100) >= pot:
                                          pot = pot + call.value - (5 * call.value / 100)
                                          log Bid(
                                                uint256 _timestamp=block.timestamp,
                                                address _address=caller,
                                                uint256 _amount=call.value,
                                                uint256 _newPot=pot)
                                          if call.value < 0:
                                              stop
                  else:
                      if call.value:
                          if 20 * call.value / call.value == 20:
                              if 5 * call.value / 100 <= call.value:
                                  if 20 * call.value / 100 <= call.value - (5 * call.value / 100):
                                      if earnings[stor0] + (5 * call.value / 100) >= earnings[stor0]:
                                          earnings[stor0] += 5 * call.value / 100
                                          if dividendFund + (20 * call.value / 100) >= dividendFund:
                                              dividendFund += 20 * call.value / 100
                                              if pot + call.value - (5 * call.value / 100) - (20 * call.value / 100) >= pot:
                                                  pot = pot + call.value - (5 * call.value / 100) - (20 * call.value / 100)
                                                  log Bid(
                                                        uint256 _timestamp=block.timestamp,
                                                        address _address=caller,
                                                        uint256 _amount=call.value,
                                                        uint256 _newPot=pot)
                                                  if call.value < 0:
                                                      stop
      revert
  require pot
  require 5 * pot / pot == 5
  if not call.value:
      if not call.value:
          require 0 <= call.value
          require earnings[stor0] >= earnings[stor0]
          require dividendFund >= dividendFund
          require pot + call.value >= pot
          pot += call.value
      else:
          require call.value
          require 20 * call.value / call.value == 20
          require 0 <= call.value
          require 20 * call.value / 100 <= call.value
          require earnings[stor0] >= earnings[stor0]
          require dividendFund + (20 * call.value / 100) >= dividendFund
          dividendFund += 20 * call.value / 100
          require pot + call.value - (20 * call.value / 100) >= pot
          pot = pot + call.value - (20 * call.value / 100)
  else:
      require call.value
      require 5 * call.value / call.value == 5
      if not call.value:
          require 5 * call.value / 100 <= call.value
          require 0 <= call.value - (5 * call.value / 100)
          require earnings[stor0] + (5 * call.value / 100) >= earnings[stor0]
          earnings[stor0] += 5 * call.value / 100
          require dividendFund >= dividendFund
          require pot + call.value - (5 * call.value / 100) >= pot
          pot = pot + call.value - (5 * call.value / 100)
      else:
          require call.value
          require 20 * call.value / call.value == 20
          require 5 * call.value / 100 <= call.value
          require 20 * call.value / 100 <= call.value - (5 * call.value / 100)
          require earnings[stor0] + (5 * call.value / 100) >= earnings[stor0]
          earnings[stor0] += 5 * call.value / 100
          require dividendFund + (20 * call.value / 100) >= dividendFund
          dividendFund += 20 * call.value / 100
          require pot + call.value - (5 * call.value / 100) - (20 * call.value / 100) >= pot
          pot = pot + call.value - (5 * call.value / 100) - (20 * call.value / 100)
  log Bid(
        uint256 _timestamp=block.timestamp,
        address _address=caller,
        uint256 _amount=call.value,
        uint256 _newPot=pot)
  if call.value >= 5 * pot / 1000:
      require 5 * pot / 1000
      require dividendShares[caller] + (call.value / 5 * pot / 1000) >= dividendShares[caller]
      dividendShares[caller] += call.value / 5 * pot / 1000
      require totalDividendShares + (call.value / 5 * pot / 1000) >= totalDividendShares
      totalDividendShares += call.value / 5 * pot / 1000
      leaderAddress = caller
      require 120 * pot / 10^18 / 120 == pot / 10^18
      require (120 * pot / 10^18) + 1800 >= 1800
      if (120 * pot / 10^18) + 1800 > 5400:
          require block.timestamp + 1800 >= block.timestamp
          deadline = block.timestamp + 1800
      else:
          require 120 * pot / 10^18 <= 5400
          require block.timestamp + (-120 * pot / 10^18) + 5400 >= block.timestamp
          deadline = block.timestamp + (-120 * pot / 10^18) + 5400
      log NewLeader(
            uint256 _timestamp=block.timestamp,
            address _address=leaderAddress,
            uint256 _newPot=pot,
            uint256 _newDeadline=deadline)


