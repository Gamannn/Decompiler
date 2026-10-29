# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  pinCode is uint256 at storage 1

def PinCode(): # not payable
  return pinCode

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def Withdraw(): # not payable
  require stor0 == caller
  call stor0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def Take(uint256 n) payable: 
  if call.value >= eth.balance(this.address):
      if call.value > 10^17:
          if n <= 9999:
              if n == pinCode:
                  call caller with:
                     value eth.balance(this.address) + call.value wei
                       gas 2300 * is_zero(value) wei
                  require ext_call.success


