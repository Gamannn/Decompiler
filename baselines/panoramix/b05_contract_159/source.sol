# Palkeoramix decompiler. 

def storage:
  invested is mapping of uint256 at storage 0
  atBlock is mapping of uint256 at storage 1
  investorAddress is address at storage 2
  balance is uint256 at storage 3

def getBalance(): # not payable
  return balance

def invested(address _param1): # not payable
  return invested[_param1]

def getInvestor(): # not payable
  require caller == investorAddress
  return investorAddress

def atBlock(address _param1): # not payable
  return atBlock[_param1]

#
#  Regular functions
#

def approveInvestor(address toApprove): # not payable
  require caller == investorAddress
  investorAddress = toApprove

def sendInvestor(address _investor, uint256 amount) payable: 
  require caller == investorAddress
  call _investor with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  balance -= amount

def _fallback(?) payable: # default function
  if invested[caller]:
      call caller with:
         value (block.number * 6 * invested[caller] / 100) - (atBlock[caller] * 6 * invested[caller] / 100) / 5900 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  atBlock[caller] = block.number
  invested[caller] += call.value
  balance += call.value


