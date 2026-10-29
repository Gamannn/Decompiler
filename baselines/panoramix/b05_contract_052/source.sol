# Palkeoramix decompiler. 

def storage:
  isStillPrime is mapping of uint256 at storage 0

def isStillPrime(uint256 n): # not payable
  require calldata.size - 4 >= 32
  return isStillPrime[n]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def deposit(uint256 _amount) payable: 
  require calldata.size - 4 >= 32
  isStillPrime[_amount] += call.value

def factor(uint256 p, uint256 q): # not payable
  require calldata.size - 4 >= 64
  require p > 1
  require q > 1
  if not p:
      isStillPrime = 0
      call caller with:
         value isStillPrime wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log NotPrime(uint256 n=0)
  else:
      if q * p / p != q:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'SafeMath: multiplication overflow'
      isStillPrime[q * p] = 0
      call caller with:
         value isStillPrime[q * p] wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log NotPrime(uint256 n=(q * p))


