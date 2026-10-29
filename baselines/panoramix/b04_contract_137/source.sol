# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  stor0 is address at storage 0

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def deposit() payable: 
  log Deposit(uint256 amount=call.value)

def send(address receiver, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require caller == stor0
  call receiver with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Transfer(
        address to=address(receiver),
        uint256 value=amount)


