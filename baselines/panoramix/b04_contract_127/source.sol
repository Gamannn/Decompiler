# Palkeoramix decompiler. 

def storage:
  hodlers is mapping of uint256 at storage 0
  stor1 is uint256 at storage 1

def hodlers(address _param1): # not payable
  return hodlers[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  hodlers[caller] += call.value
  log Hodl(
        address hodler=caller,
        uint256 amount=call.value)

def party(): # not payable
  require block.timestamp > stor1
  require hodlers[caller] > 0
  hodlers[caller] = 0
  call caller with:
     value hodlers[caller] / 100 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log Party(
        address hodler=caller,
        uint256 amount=hodlers[caller] / 100)
  stor1 += 120

def withdrawForeignTokens(address _tokenContract): # not payable
  require caller == 0x239c09c910ea910994b320ebdc6bb159e71d0b30
  require block.timestamp > stor1
  require ext_code.size(_tokenContract)
  call _tokenContract.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  require ext_call.success
  require ext_code.size(_tokenContract)
  call _tokenContract.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args 0x239c09c910ea910994b320ebdc6bb159e71d0b30, ext_call.return_data[0] / 100
  require ext_call.success
  return bool(ext_call.return_data[0])


