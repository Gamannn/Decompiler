# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def Buy() payable: 
  stop

def _fallback(?) payable: # default function
  revert

def Withdraw(): # not payable
  call stor0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success


