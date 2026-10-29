# Palkeoramix decompiler. 

def storage:
  proxyAddress is address at storage 0
  stor1 is address at storage 1
  stor2 is address at storage 2
  stor3 is array of struct at storage 3
  stor4 is address at storage 4

def proxy(): # not payable
  return proxyAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def getKyberBuyPrice(): # not payable
  require ext_code.size(stor1)
  call stor1.getExchangeRate(string fromSymbol, string toSymbol, string venue, uint256 amount) with:
       gas gas_remaining wei
      args 0, 128, 192, 256, 10^18, 3, 'ETH', 3, 'SAI', 18, 'BUY-KYBER-EXCHANGE'
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def getUniswapSellPrice(): # not payable
  require ext_code.size(stor1)
  call stor1.getExchangeRate(string fromSymbol, string toSymbol, string venue, uint256 amount) with:
       gas gas_remaining wei
      args 0, 128, 192, 256, 10^18, 3, 'ETH', 3, 'SAI', 21, 'SELL-UNISWAP-EXCHANGE'
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def withdrawETHAndTokens(): # not payable
  require caller == stor4
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_code.size(stor2)
  call stor2.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(stor2)
  call stor2.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def kyberToUniSwapArb(address fromAddress, address uniSwapContract, uint256 theAmount) payable: 
  require caller == stor4
  require ext_code.size(fromAddress)
  call fromAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), theAmount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(fromAddress)
  call fromAddress.approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args proxyAddress, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(fromAddress)
  call fromAddress.approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args proxyAddress, theAmount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  mem[388] = uint256(stor3.field_0)
  idx = 388
  s = 0
  while stor3.length + 388 > idx + 32:
      mem[idx + 32] = stor3[s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  require ext_code.size(proxyAddress)
  call proxyAddress.tradeWithHint(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId, bytes hint) with:
       gas gas_remaining wei
      args stor2, theAmount, 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee, address(this.address), 0x13726987666190aeec798abe93f11d65ee7f340000000000000000, 0, 4, 256, stor3.length, mem[388 len stor3.length + (floor32(stor3.length - 1) + -stor3.length + 32 % 32)]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(uniSwapContract)
  call uniSwapContract.ethToTokenSwapInput(uint256 min_tokens, uint256 deadline) with:
     value ext_call.return_data[0] wei
       gas gas_remaining wei
      args 1, block.timestamp
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return 1


