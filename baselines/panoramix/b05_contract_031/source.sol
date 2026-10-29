# Palkeoramix decompiler. 

const getCurrentBalance = eth.balance(this.address)

def storage:
  owner is address at storage 0

def owner(): # not payable
  return owner

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def distribution(): # not payable
  require caller == owner
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


