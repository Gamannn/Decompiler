# Palkeoramix decompiler. 

def storage:
  timeOut is uint256 at storage 0
  kBalance is uint256 at storage 1
  feeRate is uint256 at storage 2
  technicalRiseAddress is address at storage 3
  lastBidderAddress is address at storage 4

def TechnicalRise(): # not payable
  return technicalRiseAddress

def timeOut(): # not payable
  return timeOut

def lastBidder(): # not payable
  return lastBidderAddress

def feeRate(): # not payable
  return feeRate

def kBalance(): # not payable
  return kBalance

#
#  Regular functions
#

def fund() payable: 
  require feeRate
  kBalance = kBalance + call.value - (call.value / feeRate)
  call technicalRiseAddress with:
     value call.value / feeRate wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  if call.value - (call.value / feeRate) < 275 * 10^10 * 3600:
      timeOut += 120
  else:
      if timeOut <= block.timestamp:
          call lastBidderAddress with:
             value kBalance - call.value + (call.value / feeRate) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          kBalance = call.value - (call.value / feeRate)
          timeOut = block.timestamp
      require call.value - (call.value / feeRate)
      timeOut += 165 * 10^13 * 24 * 3600 / call.value - (call.value / feeRate)
      lastBidderAddress = caller

def _fallback(?) payable: # default function
  require feeRate
  kBalance = kBalance + call.value - (call.value / feeRate)
  call technicalRiseAddress with:
     value call.value / feeRate wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  if call.value - (call.value / feeRate) < 275 * 10^10 * 3600:
      timeOut += 120
  else:
      if timeOut <= block.timestamp:
          call lastBidderAddress with:
             value kBalance - call.value + (call.value / feeRate) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          kBalance = call.value - (call.value / feeRate)
          timeOut = block.timestamp
      require call.value - (call.value / feeRate)
      timeOut += 165 * 10^13 * 24 * 3600 / call.value - (call.value / feeRate)
      lastBidderAddress = caller


