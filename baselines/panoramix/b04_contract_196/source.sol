# Palkeoramix decompiler. 

const creator = 0x5777c72fb022ddf1185d3e2c7bb858862c134080
const min_required_amount = 20 * 10^18

def storage:
  balances is mapping of uint256 at storage 0
  bought_tokens is uint8 at storage 1
  contract_enabled is uint8 at storage 1 offset 8
  stor1 is uint256 at storage 1 offset 8
  contract_eth_value is uint256 at storage 2
  max_raised_amount is uint256 at storage 3
  saleAddress is address at storage 4
  drain_block is uint256 at storage 5
  picops_block is uint256 at storage 6
  picops_enabled is uint8 at storage 7 offset 160
  stor7 is uint128 at storage 7 offset 160
  picops_userAddress is address at storage 7

def picops_block(): # not payable
  return picops_block

def balances(address _param1): # not payable
  return balances[_param1]

def picops_enabled(): # not payable
  return bool(picops_enabled)

def bought_tokens(): # not payable
  return bool(bought_tokens)

def sale(): # not payable
  return saleAddress

def picops_user(): # not payable
  return picops_userAddress

def contract_eth_value(): # not payable
  return contract_eth_value

def drain_block(): # not payable
  return drain_block

def max_raised_amount(): # not payable
  return max_raised_amount

def contract_enabled(): # not payable
  return bool(contract_enabled)

#
#  Regular functions
#

def picops_is_enabled(): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  stor7 = Mask(96, 0, not bool(picops_enabled))

def set_successful_verifier(address _picops_user): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  picops_userAddress = _picops_user

def set_block(uint256 _drain_block): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  require not drain_block
  drain_block = _drain_block

def set_sale_address(address _sale): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  require not saleAddress
  require not bought_tokens
  saleAddress = _sale

def enable_deposits(bool toggle): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  require saleAddress
  require drain_block
  require picops_enabled
  stor1 = Mask(248, 0, toggle)

def refund_me(): # not payable
  require not bought_tokens
  balances[caller] = 0
  call caller with:
     value balances[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def picops_identity(address picopsAddress, uint256 amount): # not payable
  require caller == picops_userAddress
  require not picops_enabled
  call picopsAddress with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def picops_withdraw_excess(): # not payable
  require not saleAddress
  require caller == picops_userAddress
  require not picops_enabled
  picops_block = 0
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def buy_the_tokens(): # not payable
  require eth.balance(this.address) > 20 * 10^18
  require not bought_tokens
  bought_tokens = 1
  contract_eth_value = eth.balance(this.address)
  call saleAddress with:
     value contract_eth_value wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def _fallback(?) payable: # default function
  require not bought_tokens
  if contract_enabled:
      require eth.balance(this.address) < max_raised_amount
      balances[caller] += call.value
  else:
      require block.number >= picops_block + 120
      picops_userAddress = caller
      picops_block = block.number

def pool_drain(address tokenAddress): # not payable
  require caller == 0x5777c72fb022ddf1185d3e2c7bb858862c134080
  require bought_tokens
  require block.number >= drain_block
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, ext_call.return_data[0]
  require ext_call.success
  require ext_call.return_data[0]

def perform_withdraw(address tokenAddress): # not payable
  require bought_tokens
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0]
  require contract_eth_value
  contract_eth_value -= balances[caller]
  balances[caller] = 0
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, (balances[caller] * ext_call.return_data[0] / contract_eth_value) - (2 * balances[caller] * ext_call.return_data[0] / contract_eth_value / 100)
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args 0x5777c72fb022ddf1185d3e2c7bb858862c134080, balances[caller] * ext_call.return_data[0] / contract_eth_value / 100
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args picops_userAddress, balances[caller] * ext_call.return_data[0] / contract_eth_value / 100
  require ext_call.success
  require ext_call.return_data[0]


