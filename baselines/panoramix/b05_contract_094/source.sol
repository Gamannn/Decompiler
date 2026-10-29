# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def kill(): # not payable
  if stor0 != caller:
      stop
  selfdestruct(stor0)

def _fallback(?) payable: # default function
  stop

def withdraw(): # not payable
  require caller == stor0
  require eth.balance(this.address) > 0
  call stor0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def wcf(address target, uint256 a) payable: 
  require caller == stor0
  call target with:
     funct Mask(32, 224, sha3('play(uint256)')) >> 224
     value call.value wei
       gas gas_remaining wei
      args a
  require eth.balance(this.address) > eth.balance(this.address)
  call stor0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


