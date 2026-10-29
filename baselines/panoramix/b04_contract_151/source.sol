# Palkeoramix decompiler. 

def storage:
  adminAddress_1 is address at storage 0
  adminAddress_2 is address at storage 1
  adminAddress_3 is address at storage 2
  tokenAddress is address at storage 3

def adminAddress_1(): # not payable
  return adminAddress_1

def adminAddress_3(): # not payable
  return adminAddress_3

def adminAddress_2(): # not payable
  return adminAddress_2

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def transferDividends(): # not payable
  if adminAddress_1 != caller:
      if adminAddress_2 != caller:
          require caller == adminAddress_3
  require ext_code.size(tokenAddress)
  call tokenAddress.sendDividends() with:
     value eth.balance(this.address) wei
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


