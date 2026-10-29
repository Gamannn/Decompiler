# Palkeoramix decompiler. 

const creator = 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
const min_required_amount = 20 * 10^18

def storage:
  balances is mapping of uint256 at storage 0
  picops_balances is mapping of uint256 at storage 1
  bought_tokens is uint8 at storage 2
  contract_enabled is uint8 at storage 2 offset 8
  stor2 is uint256 at storage 2 offset 8
  contract_eth_value is uint256 at storage 3
  saleAddress is address at storage 4
  is_verified is uint8 at storage 5 offset 160
  stor5 is uint128 at storage 5 offset 160
  picops_userAddress is address at storage 5
  h_pwd is uint256 at storage 6
  s_pwd is uint256 at storage 7
  creator_fee is uint256 at storage 8
  claim_block is uint256 at storage 9
  change_block is uint256 at storage 10

def picops_balances(address _param1): # not payable
  return picops_balances[_param1]

def balances(address _param1): # not payable
  return balances[_param1]

def h_pwd(): # not payable
  return h_pwd

def bought_tokens(): # not payable
  return bool(bought_tokens)

def sale(): # not payable
  return saleAddress

def claim_block(): # not payable
  return claim_block

def picops_user(): # not payable
  return picops_userAddress

def s_pwd(): # not payable
  return s_pwd

def change_block(): # not payable
  return change_block

def contract_eth_value(): # not payable
  return contract_eth_value

def is_verified(): # not payable
  return bool(is_verified)

def contract_enabled(): # not payable
  return bool(contract_enabled)

def creator_fee(): # not payable
  return creator_fee

#
#  Regular functions
#

def verify_fund() payable: 
  if not is_verified:
      picops_balances[caller] += call.value

def delay_pool_drain_block(uint256 _block): # not payable
  require _block > claim_block
  claim_block = _block

def delay_pool_change_block(uint256 _block): # not payable
  require _block > change_block
  change_block = _block

def enable_deposits(bool toggle): # not payable
  require caller == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
  stor2 = Mask(248, 0, toggle)

def picops_is_verified(bool toggle): # not payable
  require caller == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
  stor5 = Mask(96, 0, toggle)

def _fallback(?) payable: # default function
  require not bought_tokens
  require contract_enabled
  balances[caller] += call.value

def set_successful_verifier(address _picops_user): # not payable
  require caller == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
  picops_userAddress = _picops_user

def verify_withdraw(): # not payable
  picops_balances[caller] = 0
  call caller with:
     value picops_balances[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def set_sale_address(address _sale, bytes32 _pwd): # not payable
  if sha3(_pwd) != s_pwd:
      require caller == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
  require block.number > change_block
  saleAddress = _sale

def refund_me(): # not payable
  require eth.balance(this.address) > 0
  balances[caller] = 0
  call caller with:
     value balances[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def verify_send(address _picops, uint256 amount): # not payable
  require picops_balances[caller] > 0
  require picops_balances[caller] >= amount
  picops_balances[caller] -= amount
  call _picops with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def pool_drain(address tokenAddress): # not payable
  require caller == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c
  require block.number >= claim_block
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

def buy_the_tokens(bytes32 _pwd): # not payable
  require eth.balance(this.address) > 20 * 10^18
  require not bought_tokens
  if 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c != caller:
      require h_pwd == sha3(_pwd)
  bought_tokens = 1
  creator_fee = eth.balance(this.address) / 100
  contract_eth_value = eth.balance(this.address) - creator_fee
  call 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c with:
     value creator_fee wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  call saleAddress with:
     value contract_eth_value wei
       gas 2300 * is_zero(value) wei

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
      args caller, (balances[caller] * ext_call.return_data[0] / contract_eth_value) - (balances[caller] * ext_call.return_data[0] / contract_eth_value / 100)
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args picops_userAddress, balances[caller] * ext_call.return_data[0] / contract_eth_value / 100
  require ext_call.success
  require ext_call.return_data[0]


