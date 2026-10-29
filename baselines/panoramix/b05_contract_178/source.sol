# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  balanceOf is mapping of uint256 at storage 1
  stor2 is mapping of uint256 at storage 2

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

#
#  Regular functions
#

def paymentDue(address userAddress): # not payable
  return ((block.number * 2 * balanceOf[address(userAddress)] / 100) - (stor2[address(userAddress)] * 2 * balanceOf[address(userAddress)] / 100) / 6000)

def _fallback(?) payable: # default function
  call stor0 with:
     value call.value / 20 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if balanceOf[caller]:
      call caller with:
         value (block.number * 2 * balanceOf[caller] / 100) - (stor2[caller] * 2 * balanceOf[caller] / 100) / 6000 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  stor2[caller] = block.number
  balanceOf[caller] += call.value


