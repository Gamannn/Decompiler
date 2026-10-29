# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def _fallback(?) payable: # default function
  revert

def makeWish(string wish) payable: 
  log wishMade(
        address wisher=Array(len=wish.length, data=wish[all]),
        string wish=call.value,
        uint256 amount=caller)

def changeOwner(address _newOwner): # not payable
  if stor0 != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Only owner can call this function.'
  stor0 = _newOwner

def withdrawAll(): # not payable
  if stor0 != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Only owner can call this function.'
  call stor0 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


