# Palkeoramix decompiler. 

def storage:
  priceInWei is uint256 at storage 0
  creatorAddress is address at storage 1
  exchangeState is uint8 at storage 2 offset 160
  stor2 is uint128 at storage 2 offset 160
  tokenExchangedAddress is address at storage 2
  multiplier is uint256 at storage 3

def creator(): # not payable
  return creatorAddress

def exchangeState(): # not payable
  return bool(exchangeState)

def multiplier(): # not payable
  return multiplier

def priceInWei(): # not payable
  return priceInWei

def tokenExchanged(): # not payable
  return tokenExchangedAddress

#
#  Regular functions
#

def removeContract(): # not payable
  require caller == creatorAddress
  require not exchangeState
  selfdestruct(caller)

def stopExchange(): # not payable
  require caller == creatorAddress
  stor2 = 0
  return 1

def startExchange(): # not payable
  require caller == creatorAddress
  stor2 = 1
  return 1

def setTokenPriceInWei(uint256 _oneTokenInWei): # not payable
  require caller == creatorAddress
  require not exchangeState
  priceInWei = _oneTokenInWei
  return 1

def safeMul(uint256 a, uint256 b): # not payable
  if not a:
      return 0
  require a
  require a * b / a == b
  return (a * b)

def safeDiv(uint256 a, uint256 b): # not payable
  require b > 0
  require b
  require a == (b * a / b) + (a % b)
  return (a / b)

def drainEther(): # not payable
  require caller == creatorAddress
  require not exchangeState
  call creatorAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      return 0
  log EthFundTransfer(uint256 _ethAmount=eth.balance(this.address))
  return 1

def drainTokens(): # not payable
  require caller == creatorAddress
  require not exchangeState
  require ext_code.size(tokenExchangedAddress)
  call tokenExchangedAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenExchangedAddress)
  call tokenExchangedAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args creatorAddress, ext_call.return_data[0]
  require ext_call.success
  if not ext_call.return_data[0]:
      return 0
  log TokenFundTransfer(uint256 _tokenAmount=eth.balance(this.address))
  return 1

def _fallback(?) payable: # default function
  require exchangeState
  if not call.value:
      require priceInWei > 0
      require priceInWei
      require not priceInWei * 0 / priceInWei
      require ext_code.size(tokenExchangedAddress)
      call tokenExchangedAddress.balanceOf(address account) with:
           gas gas_remaining - 710 wei
          args this.address
      require ext_call.success
      if 0 / priceInWei > ext_call.return_data[0]:
          log TokenExchangeFailed(
                address _sender=caller,
                uint256 _tokenAmount=0 / priceInWei)
          revert
      require ext_code.size(tokenExchangedAddress)
      call tokenExchangedAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, 0 / priceInWei
      require ext_call.success
      log TokenTransfer(
            address beneficiary=caller,
            uint256 amount=0 / priceInWei)
  else:
      require call.value
      require call.value * multiplier / call.value == multiplier
      require priceInWei > 0
      require priceInWei
      require call.value * multiplier == (priceInWei * call.value * multiplier / priceInWei) + (call.value * multiplier % priceInWei)
      require ext_code.size(tokenExchangedAddress)
      call tokenExchangedAddress.balanceOf(address account) with:
           gas gas_remaining - 710 wei
          args this.address
      require ext_call.success
      if call.value * multiplier / priceInWei > ext_call.return_data[0]:
          log TokenExchangeFailed(
                address _sender=caller,
                uint256 _tokenAmount=call.value * multiplier / priceInWei)
          revert
      require ext_code.size(tokenExchangedAddress)
      call tokenExchangedAddress.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, call.value * multiplier / priceInWei
      require ext_call.success
      log TokenTransfer(
            address beneficiary=caller,
            uint256 amount=call.value * multiplier / priceInWei)


