# Palkeoramix decompiler. 

def storage:
  balances is mapping of uint256 at storage 0
  buy_bounty is uint256 at storage 1
  withdraw_bounty is uint256 at storage 2
  bought_tokens is uint8 at storage 3
  contract_eth_value is uint256 at storage 4
  kill_switch is uint8 at storage 5
  stor6 is uint256 at storage 6
  earliest_buy_time is uint256 at storage 7
  eth_cap is uint256 at storage 8
  developerAddress is address at storage 9
  saleAddress is address at storage 10
  tokenAddress is address at storage 11

def buy_bounty(): # not payable
  return buy_bounty

def balances(address _param1): # not payable
  return balances[_param1]

def bought_tokens(): # not payable
  return bool(bought_tokens)

def sale(): # not payable
  return saleAddress

def kill_switch(): # not payable
  return bool(kill_switch)

def withdraw_bounty(): # not payable
  return withdraw_bounty

def contract_eth_value(): # not payable
  return contract_eth_value

def developer(): # not payable
  return developerAddress

def eth_cap(): # not payable
  return eth_cap

def earliest_buy_time(): # not payable
  return earliest_buy_time

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def add_to_buy_bounty() payable: 
  require developerAddress == caller
  buy_bounty += call.value

def add_to_withdraw_bounty() payable: 
  require developerAddress == caller
  withdraw_bounty += call.value

def _fallback(?) payable: # default function
  require not kill_switch
  require not bought_tokens
  require eth.balance(this.address) < eth_cap
  balances[caller] += call.value

def set_addresses(address _sale, address _token): # not payable
  require developerAddress == caller
  require not saleAddress
  saleAddress = _sale
  tokenAddress = _token

def claim_bounty(): # not payable
  if not bought_tokens:
      if block.timestamp >= earliest_buy_time:
          if not kill_switch:
              require saleAddress
              bought_tokens = 1
              buy_bounty = 0
              contract_eth_value = eth.balance(this.address) - buy_bounty - withdraw_bounty
              call saleAddress with:
                 value eth.balance(this.address) - buy_bounty - withdraw_bounty wei
                   gas gas_remaining - 34710 wei
              require ext_call.success
              call caller with:
                 value buy_bounty wei
                   gas 2300 * is_zero(value) wei

def activate_kill_switch(string password): # not payable
  mem[128 len password.length] = password[all]
  if developerAddress != caller:
      mem[ceil32(password.length) + 128 len floor32(password.length)] = call.data[password + 36 len floor32(password.length)]
      mem[ceil32(password.length) + floor32(password.length) + -(password.length % 32) + 160 len password.length % 32] = mem[floor32(password.length) + -(password.length % 32) + 160 len password.length % 32]
      require sha3(call.data[password + 36 len floor32(password.length)], mem[ceil32(password.length) + floor32(password.length) + 128 len password.length % 32]) == stor6
  buy_bounty = 0
  kill_switch = 1
  call caller with:
     value buy_bounty wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def withdraw(address _asset): # not payable
  if not bought_tokens:
      require block.timestamp > earliest_buy_time + 3600
  if balances[address(_asset)]:
      if not bought_tokens:
          balances[address(_asset)] = 0
          call _asset with:
             value balances[address(_asset)] wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          withdraw_bounty -= withdraw_bounty / 100
          call caller with:
             value withdraw_bounty / 100 wei
               gas 2300 * is_zero(value) wei
      else:
          require ext_code.size(tokenAddress)
          call tokenAddress.balanceOf(address account) with:
               gas gas_remaining - 710 wei
              args this.address
          require ext_call.success
          require ext_call.return_data[0]
          require contract_eth_value
          contract_eth_value -= balances[address(_asset)]
          balances[address(_asset)] = 0
          require ext_code.size(tokenAddress)
          call tokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args developerAddress, ext_call.return_data[0] * balances[address(_asset)] / contract_eth_value / 100
          require ext_call.success
          require ext_call.return_data[0]
          require ext_code.size(tokenAddress)
          call tokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args address(_asset), (ext_call.return_data[0] * balances[address(_asset)] / contract_eth_value) - (ext_call.return_data[0] * balances[address(_asset)] / contract_eth_value / 100)
          require ext_call.success
          require ext_call.return_data[0]
          withdraw_bounty -= withdraw_bounty / 100
          call caller with:
             value withdraw_bounty / 100 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success


