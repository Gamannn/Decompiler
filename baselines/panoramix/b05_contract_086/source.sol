# Palkeoramix decompiler. 

def storage:
  etheroAddress is address at storage 0
  investFund is uint256 at storage 1
  stor2 is uint256 at storage 2

def investFund(): # not payable
  return investFund

def ethero(): # not payable
  return etheroAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  investFund += call.value
  log MoneyAdd(uint256 holding=call.value)

def ReturnEthToEthero(): # not payable
  if etheroAddress != caller:
      revert with 0, 'Only Hero call'
  if eth.balance(this.address) <= stor2:
      revert with 0, 'Not enough funds for transaction'
  call etheroAddress with:
     value eth.balance(this.address) wei
       gas stor2 wei
  if not ext_call.success:
      return 0
  log MoneyWithdraw(uint256 balance=eth.balance(this.address))
  investFund = eth.balance(this.address)
  return 1


