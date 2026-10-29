# Palkeoramix decompiler. 

def storage:
  invested is mapping of uint256 at storage 0
  atBlock is mapping of uint256 at storage 1
  previousBalance is uint256 at storage 2
  calculatedLow is uint256 at storage 3
  investedTotal is uint256 at storage 4
  interestRate is uint256 at storage 5
  nextBlock is uint256 at storage 6

def calculatedLow(): # not payable
  return calculatedLow

def investedTotal(): # not payable
  return investedTotal

def invested(address _param1): # not payable
  return invested[_param1]

def interestRate(): # not payable
  return interestRate

def nextBlock(): # not payable
  return nextBlock

def atBlock(address _param1): # not payable
  return atBlock[_param1]

def previousBalance(): # not payable
  return previousBalance

#
#  Regular functions
#

def _fallback(?) payable: # default function
  investedTotal += call.value
  if block.number >= nextBlock:
      if eth.balance(this.address) < previousBalance:
          interestRate = 100
          if interestRate > 1000:
              interestRate = 1000
          if not calculatedLow:
              calculatedLow = previousBalance - (investedTotal * interestRate / 10000)
          if previousBalance <= calculatedLow:
              if interestRate == 100:
                  require previousBalance - calculatedLow
                  interestRate = 0 / previousBalance - calculatedLow
          else:
              if interestRate == 100:
                  require previousBalance - calculatedLow
                  interestRate = (100 * previousBalance) - (100 * calculatedLow) / previousBalance - calculatedLow
      else:
          calculatedLow = 0
          interestRate = (eth.balance(this.address) - previousBalance / 10^17) + 100
          if interestRate > 1000:
              interestRate = 1000
          previousBalance = eth.balance(this.address)
          if not calculatedLow:
              calculatedLow = eth.balance(this.address) - (investedTotal * interestRate / 10000)
          if eth.balance(this.address) <= calculatedLow:
              if interestRate == 100:
                  require previousBalance - calculatedLow
                  interestRate = 0 / previousBalance - calculatedLow
          else:
              if interestRate == 100:
                  require previousBalance - calculatedLow
                  interestRate = (100 * eth.balance(this.address)) - (100 * calculatedLow) / previousBalance - calculatedLow
      if interestRate < 5:
          interestRate = 5
      nextBlock = nextBlock + (5900 * block.number - nextBlock / 5900) + 5900
  if invested[caller]:
      if (block.number * invested[caller] * interestRate / 10000) - (atBlock[caller] * invested[caller] * interestRate / 10000) / 5900 > invested[caller] / 10:
          call caller with:
             value invested[caller] / 10 wei
               gas 2300 * is_zero(value) wei
      else:
          call caller with:
             value (block.number * invested[caller] * interestRate / 10000) - (atBlock[caller] * invested[caller] * interestRate / 10000) / 5900 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  atBlock[caller] = block.number
  invested[caller] += call.value


