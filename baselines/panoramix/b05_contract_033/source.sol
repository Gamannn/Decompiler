# Palkeoramix decompiler. 

def storage:
  invested is mapping of uint256 at storage 0
  atBlock is mapping of uint256 at storage 1

def invested(address _param1): # not payable
  return invested[_param1]

def atBlock(address _param1): # not payable
  return atBlock[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  if invested[caller]:
      call caller with:
         value (block.number * (2 * invested[caller]) + (invested[caller] / 400 * invested[caller]) + (eth.balance(this.address) / 1500 * invested[caller]) / 100) - (atBlock[caller] * (2 * invested[caller]) + (invested[caller] / 400 * invested[caller]) + (eth.balance(this.address) / 1500 * invested[caller]) / 100) / 6000 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  atBlock[caller] = block.number
  invested[caller] += call.value


