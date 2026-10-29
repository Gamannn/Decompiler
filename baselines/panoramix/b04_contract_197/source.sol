# Palkeoramix decompiler. 

def storage:
  balances is mapping of uint256 at storage 0
  balances_for_refund is mapping of uint256 at storage 1
  bought_tokens is uint8 at storage 2
  token_set is uint8 at storage 2 offset 8
  contract_eth_value is uint256 at storage 3
  refund_contract_eth_value is uint256 at storage 4
  refund_eth_value is uint256 at storage 5
  kill_switch is uint8 at storage 6
  stor7 is uint256 at storage 7
  developerAddress is address at storage 8
  saleAddress is address at storage 9
  tokenAddress is address at storage 10
  eth_minimum is uint256 at storage 11

def balances(address _param1): # not payable
  return balances[_param1]

def balances_for_refund(address _param1): # not payable
  return balances_for_refund[_param1]

def refund_contract_eth_value(): # not payable
  return refund_contract_eth_value

def bought_tokens(): # not payable
  return bool(bought_tokens)

def sale(): # not payable
  return saleAddress

def refund_eth_value(): # not payable
  return refund_eth_value

def token_set(): # not payable
  return bool(token_set)

def kill_switch(): # not payable
  return bool(kill_switch)

def eth_minimum(): # not payable
  return eth_minimum

def contract_eth_value(): # not payable
  return contract_eth_value

def developer(): # not payable
  return developerAddress

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def set_token(address _token): # not payable
  require developerAddress == caller
  tokenAddress = _token
  token_set = 1

def withdraw_refund(): # not payable
  require refund_eth_value
  require balances_for_refund[caller]
  require refund_contract_eth_value
  refund_contract_eth_value -= balances_for_refund[caller]
  refund_eth_value -= balances_for_refund[caller] * refund_eth_value / refund_contract_eth_value
  balances_for_refund[caller] = 0
  call caller with:
     value balances_for_refund[caller] * refund_eth_value / refund_contract_eth_value wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def _fallback(?) payable: # default function
  if bought_tokens:
      require saleAddress == caller
      refund_eth_value += call.value
  else:
      balances[caller] += call.value
      balances_for_refund[caller] += call.value
      if eth.balance(this.address) >= eth_minimum:
          if not kill_switch:
              require saleAddress
              bought_tokens = 1
              contract_eth_value = eth.balance(this.address)
              refund_contract_eth_value = eth.balance(this.address)
              call saleAddress with:
                 value eth.balance(this.address) wei
                   gas gas_remaining - 34710 wei
              require ext_call.success
              require not eth.balance(this.address)

def activate_kill_switch(string password): # not payable
  mem[128 len password.length] = password[all]
  if developerAddress != caller:
      mem[ceil32(password.length) + 128 len floor32(password.length)] = call.data[password + 36 len floor32(password.length)]
      mem[ceil32(password.length) + floor32(password.length) + -(password.length % 32) + 160 len password.length % 32] = mem[-(password.length % 32) + floor32(password.length) + 160 len password.length % 32]
      require sha3(call.data[password + 36 len floor32(password.length)], mem[ceil32(password.length) + floor32(password.length) + 128 len password.length % 32]) == stor7
  kill_switch = 1

def personal_withdraw(string password, uint256 transfer_amount): # not payable
  mem[128 len password.length] = password[all]
  if developerAddress != caller:
      mem[ceil32(password.length) + 128 len floor32(password.length)] = call.data[password + 36 len floor32(password.length)]
      mem[ceil32(password.length) + floor32(password.length) + -(password.length % 32) + 160 len password.length % 32] = mem[-(password.length % 32) + floor32(password.length) + 160 len password.length % 32]
      require sha3(call.data[password + 36 len floor32(password.length)], mem[ceil32(password.length) + floor32(password.length) + 128 len password.length % 32]) == stor7
  call caller with:
     value transfer_amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def withdraw_token(address _token): # not payable
  if balances[caller]:
      require saleAddress != caller
      if not bought_tokens:
          balances[caller] = 0
          call caller with:
             value balances[caller] wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
      else:
          require ext_code.size(_token)
          call _token.balanceOf(address account) with:
               gas gas_remaining - 710 wei
              args this.address
          require ext_call.success
          require ext_call.return_data[0]
          require contract_eth_value
          contract_eth_value -= balances[caller]
          balances[caller] = 0
          require ext_code.size(_token)
          call _token.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args developerAddress, ext_call.return_data[0] * balances[caller] / contract_eth_value / 100
          require ext_call.success
          require ext_call.return_data[0]
          require ext_code.size(_token)
          call _token.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args caller, (ext_call.return_data[0] * balances[caller] / contract_eth_value) - (ext_call.return_data[0] * balances[caller] / contract_eth_value / 100)
          require ext_call.success
          require ext_call.return_data[0]


