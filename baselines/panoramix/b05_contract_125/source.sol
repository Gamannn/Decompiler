# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def tokenFallback(address _from, uint256 _value, bytes _data): # not payable
  stop

def _fallback(?) payable: # default function
  require ext_code.size(stor0)
  call stor0.logEthDeposit(address _from, address _to, uint256 _amount) with:
       gas gas_remaining wei
      args caller, address(this.address), call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def sweep(address token, uint256 amount): # not payable
  require ext_code.size(stor0)
  call stor0.sweeperOf(address _token) with:
       gas gas_remaining wei
      args token
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  delegate address(ext_call.return_data[0]) with:
     funct call.data[0 len 4]
       gas gas_remaining wei
      args call.data[4 len calldata.size - 4]
  return bool(delegate.return_code)


