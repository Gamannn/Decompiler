# Palkeoramix decompiler. 

const ADMIN_FEE = 4
const FEE = 4

def storage:
  stor0 is mapping of uint256 at storage 0
  stor1 is mapping of uint256 at storage 1
  stor2 is address at storage 2

#
#  Regular functions
#

def getInvestorDividend(address addr): # not payable
  return ((block.timestamp * 4 * stor0[address(addr)] / 100) - (stor1[address(addr)] * 4 * stor0[address(addr)] / 100) / 24 * 3600)

def _fallback(?) payable: # default function
  if not stor0[caller]:
      stor1[caller] = block.timestamp
      stor0[caller] += call.value
      if call.value > 0:
          call stor2 with:
             value 4 * call.value / 100 wei
               gas 2300 * is_zero(value) wei
  else:
      if (block.timestamp * 4 * stor0[caller] / 100) - (stor1[caller] * 4 * stor0[caller] / 100) / 24 * 3600 < eth.balance(this.address):
          call caller with:
             value (block.timestamp * 4 * stor0[caller] / 100) - (stor1[caller] * 4 * stor0[caller] / 100) / 24 * 3600 wei
               gas 2300 * is_zero(value) wei
      else:
          call caller with:
             value eth.balance(this.address) wei
               gas 2300 * is_zero(value) wei
      stor1[caller] = block.timestamp
      stor0[caller] += call.value
      if call.value > 0:
          call stor2 with:
             value 4 * call.value / 100 wei
               gas 2300 * is_zero(value) wei


