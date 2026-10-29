# Palkeoramix decompiler. 

def storage:
  richCriterion is uint256 at storage 0
  raised is uint256 at storage 1
  investors is uint256 at storage 2
  currentPercentage is uint256 at storage 3
  invested is mapping of uint256 at storage 4
  atBlock is mapping of uint256 at storage 5
  percentages is mapping of uint256 at storage 6

def invested(address _param1): # not payable
  return invested[_param1]

def atBlock(address _param1): # not payable
  return atBlock[_param1]

def investors(): # not payable
  return investors

def percentages(address _param1): # not payable
  return percentages[_param1]

def currentPercentage(): # not payable
  return currentPercentage

def richCriterion(): # not payable
  return richCriterion

def raised(): # not payable
  return raised

#
#  Regular functions
#

def _fallback(?) payable: # default function
  if not percentages[caller]:
      investors++
      if call.value < richCriterion:
          percentages[caller] = 10
      else:
          percentages[caller] = currentPercentage
          if 10 < currentPercentage:
              currentPercentage--
  if not invested[caller]:
      call 0x479faaad7cb3af66956d00299cae1f95bc1213a1 with:
         value call.value / 10 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      if (block.number * percentages[caller] * invested[caller]) - (atBlock[caller] * percentages[caller] * invested[caller]) / 5900000 <= 9 * raised / 10:
          call caller with:
             value (block.number * percentages[caller] * invested[caller]) - (atBlock[caller] * percentages[caller] * invested[caller]) / 5900000 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          raised -= (block.number * percentages[caller] * invested[caller]) - (atBlock[caller] * percentages[caller] * invested[caller]) / 5900000
      else:
          call caller with:
             value 9 * raised / 10 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          raised -= 9 * raised / 10
      call 0x479faaad7cb3af66956d00299cae1f95bc1213a1 with:
         value call.value / 10 wei
           gas 2300 * is_zero(value) wei
  raised = call.value - (call.value / 10) + raised
  atBlock[caller] = block.number
  invested[caller] += call.value


