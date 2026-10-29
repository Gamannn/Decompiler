# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  stor1 is address at storage 1

def _fallback(?) payable: # default function
  stop

def withdrawMicroDivs(): # not payable
  require caller == stor1
  call stor1 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def buyTokensWithProperEvent(address _referredBy, uint8 divChoice) payable: 
  require ext_code.size(stor0)
  call stor0.balanceOf(address account) with:
       gas gas_remaining wei
      args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(stor0)
  call stor0.buyAndTransfer(address _referredBy, address target, bytes _data, uint8 divChoice) with:
     value call.value wei
       gas gas_remaining wei
      args 0, 0, caller, 128, divChoice << 248, 0, mem[260]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require ext_code.size(stor0)
  call stor0.balanceOf(address account) with:
       gas gas_remaining wei
      args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  log onTokenPurchase(
        address customerAddress=call.value,
        uint256 incomingEthereum=0,
        uint256 tokensMinted=caller,
        address referredBy=_referredBy)


