# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def _fallback(?) payable: # default function
  log Gift(
        address _to=caller,
        uint256 _mintAmount=call.value)

def buyLambo(): # not payable
  require block.timestamp > 571872 * 24 * 3600
  require caller == stor0
  log Lambo(uint256 amount=eth.balance(this.address))
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success


