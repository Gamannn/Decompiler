# Palkeoramix decompiler. 

def storage:
  currentInvestorAddress is address at storage 0
  currentInvestment is uint256 at storage 1

def currentInvestor(): # not payable
  return currentInvestorAddress

def currentInvestment(): # not payable
  return currentInvestment

#
#  Regular functions
#

def _fallback(?) payable: # default function
  require call.value > currentInvestment
  call currentInvestorAddress with:
     value currentInvestment wei
       gas 2300 * is_zero(value) wei
  currentInvestorAddress = caller
  currentInvestment = call.value


