# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is address at storage 1
  tokenAddress is address at storage 2
  totalRise is uint256 at storage 3

def totalRise(): # not payable
  return totalRise

def owner(): # not payable
  return owner

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def price(): # not payable
  require ext_code.size(stor1)
  call stor1.getPrice() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  return ext_call.return_data[0]

def priceWithBonus(): # not payable
  require ext_code.size(stor1)
  call stor1.getPriceWithBonus() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  return ext_call.return_data[0]

def withdraw(): # not payable
  require owner == caller
  call stor1 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  return bool(ext_call.success)

def tokensToSale(): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  return ext_call.return_data[0]

def transferOwnership(address newOwner): # not payable
  require owner == caller
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def burnUnsold(): # not payable
  require owner == caller
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.burn(uint256 _value) with:
       gas gas_remaining - 710 wei
      args ext_call.return_data[0]
  require ext_call.success
  return ext_call.return_data[0]

def sendTokens(address _to, uint256 _amount): # not payable
  require owner == caller
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > _amount
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args address(_to), _amount
  require ext_call.success
  require ext_code.size(stor1)
  call stor1.getPriceWithBonus() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  if not _amount:
      require totalRise >= totalRise
      stop
  require ext_call.return_data[0] * _amount / _amount == ext_call.return_data[0]
  require (ext_call.return_data[0] * _amount) + totalRise >= totalRise
  totalRise += ext_call.return_data[0] * _amount

def _fallback(?) payable: # default function
  require ext_code.size(stor1)
  call stor1.getPriceWithBonus() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  if not call.value:
      require ext_call.return_data[0]
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining - 710 wei
          args this.address
      require ext_call.success
      require ext_call.return_data[0] > 0 / ext_call.return_data[0]
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, 0 / ext_call.return_data[0]
  else:
      require 10^18 * call.value / call.value == 10^18
      require ext_call.return_data[0]
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining - 710 wei
          args this.address
      require ext_call.success
      require ext_call.return_data[0] > 10^18 * call.value / ext_call.return_data[0]
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, 10^18 * call.value / ext_call.return_data[0]
  require ext_call.success
  require call.value + totalRise >= totalRise
  totalRise += call.value


