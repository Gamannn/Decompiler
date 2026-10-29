# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  buyPrice is uint256 at storage 1
  sellPrice is uint256 at storage 2
  tokenAddress is address at storage 3

def sellPrice(): # not payable
  return sellPrice

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def tokenAddress(): # not payable
  return tokenAddress

#
#  Regular functions
#

def killMe(): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  selfdestruct(owner)

def changeToken(address _token): # not payable
  require caller == owner
  tokenAddress = _token

def setBuyPrice(uint256 newBuyPrice): # not payable
  require caller == owner
  buyPrice = newBuyPrice

def setSellPrice(uint256 priceInWei): # not payable
  require caller == owner
  sellPrice = priceInWei

def getBalance(uint256 _tokenId): # not payable
  require caller == owner
  call caller with:
     value _tokenId wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def getTokens(uint256 amount): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def sellTokens() payable: 
  if not call.value:
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] >= 0
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, 0
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      log SellTransaction(
            uint256 ethAmount=call.value,
            uint256 tokenAmount=0)
  else:
      require call.value
      require call.value * sellPrice / call.value == sellPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] >= call.value * sellPrice / 100
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, call.value * sellPrice / 100
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      log SellTransaction(
            uint256 ethAmount=call.value,
            uint256 tokenAmount=call.value * sellPrice / 100)

def _fallback(?) payable: # default function
  if not call.value:
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] >= 0
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, 0
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      log SellTransaction(
            uint256 ethAmount=call.value,
            uint256 tokenAmount=0)
  else:
      require call.value
      require call.value * sellPrice / call.value == sellPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] >= call.value * sellPrice / 100
      require ext_code.size(tokenAddress)
      call tokenAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, call.value * sellPrice / 100
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      log SellTransaction(
            uint256 ethAmount=call.value,
            uint256 tokenAmount=call.value * sellPrice / 100)

def buyTokens(uint256 _numberOfTokens): # not payable
  require buyPrice
  if not _numberOfTokens / buyPrice:
      require eth.balance(this.address) >= 0
      require ext_code.size(tokenAddress)
      call tokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, address(this.address), _numberOfTokens
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
      call caller with:
           gas 2300 wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log BuyTransaction(
            uint256 ethAmount=0,
            uint256 tokenAmount=_numberOfTokens)
  else:
      require _numberOfTokens / buyPrice
      require 100 * _numberOfTokens / buyPrice / _numberOfTokens / buyPrice == 100
      require eth.balance(this.address) >= 100 * _numberOfTokens / buyPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, address(this.address), _numberOfTokens
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
      call caller with:
         value 100 * _numberOfTokens / buyPrice wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log BuyTransaction(
            uint256 ethAmount=100 * _numberOfTokens / buyPrice,
            uint256 tokenAmount=_numberOfTokens)


