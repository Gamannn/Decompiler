# Palkeoramix decompiler. 

def storage:
  typeTokenAddress is address at storage 0
  owner is address at storage 1
  burnAddress is address at storage 2
  tokenDecimals is uint256 at storage 3
  unburnedTypeTokens is uint256 at storage 4
  weiPerWholeToken is uint256 at storage 5

def unburnedTypeTokens(): # not payable
  return unburnedTypeTokens

def tokenDecimals(): # not payable
  return tokenDecimals

def burnAddress(): # not payable
  return burnAddress

def weiPerWholeToken(): # not payable
  return weiPerWholeToken

def owner(): # not payable
  return owner

def typeToken(): # not payable
  return typeTokenAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def changeOwner(address _newOwner): # not payable
  require caller == owner
  owner = _newOwner

def updateWeiPerWholeToken(uint256 _newRate): # not payable
  require caller == owner
  weiPerWholeToken = _newRate

def exchangeTokens(uint256 _param1): # not payable
  require ext_code.size(typeTokenAddress)
  call typeTokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), _param1
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  if not _param1:
      require unburnedTypeTokens
      if not eth.balance(this.address) / 100 * 10^6:
          call caller with:
               gas 2300 wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(typeTokenAddress)
          call typeTokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args burnAddress, _param1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require _param1 <= unburnedTypeTokens
          unburnedTypeTokens -= _param1
          log LogLiquidation(
                address _to=_param1,
                uint256 _typeTokenAmount=0,
                uint256 _ethAmount=unburnedTypeTokens,
                uint256 _newTotalSupply=caller)
      else:
          require eth.balance(this.address) / 100 * 10^6
          require eth.balance(this.address) / 100 * 10^6 * (0 / unburnedTypeTokens) + 5 / 10 / eth.balance(this.address) / 100 * 10^6 == (0 / unburnedTypeTokens) + 5 / 10
          call caller with:
             value eth.balance(this.address) / 100 * 10^6 * (0 / unburnedTypeTokens) + 5 / 10 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(typeTokenAddress)
          call typeTokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args burnAddress, _param1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require _param1 <= unburnedTypeTokens
          unburnedTypeTokens -= _param1
          log LogLiquidation(
                address _to=_param1,
                uint256 _typeTokenAmount=eth.balance(this.address) / 100 * 10^6 * (0 / unburnedTypeTokens) + 5 / 10,
                uint256 _ethAmount=unburnedTypeTokens,
                uint256 _newTotalSupply=caller)
  else:
      require _param1
      require 10^9 * _param1 / _param1 == 10^9
      require unburnedTypeTokens
      if not eth.balance(this.address) / 100 * 10^6:
          call caller with:
               gas 2300 wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(typeTokenAddress)
          call typeTokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args burnAddress, _param1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require _param1 <= unburnedTypeTokens
          unburnedTypeTokens -= _param1
          log LogLiquidation(
                address _to=_param1,
                uint256 _typeTokenAmount=0,
                uint256 _ethAmount=unburnedTypeTokens,
                uint256 _newTotalSupply=caller)
      else:
          require eth.balance(this.address) / 100 * 10^6
          require eth.balance(this.address) / 100 * 10^6 * (10^9 * _param1 / unburnedTypeTokens) + 5 / 10 / eth.balance(this.address) / 100 * 10^6 == (10^9 * _param1 / unburnedTypeTokens) + 5 / 10
          call caller with:
             value eth.balance(this.address) / 100 * 10^6 * (10^9 * _param1 / unburnedTypeTokens) + 5 / 10 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(typeTokenAddress)
          call typeTokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args burnAddress, _param1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require _param1 <= unburnedTypeTokens
          unburnedTypeTokens -= _param1
          log LogLiquidation(
                address _to=_param1,
                uint256 _typeTokenAmount=eth.balance(this.address) / 100 * 10^6 * (10^9 * _param1 / unburnedTypeTokens) + 5 / 10,
                uint256 _ethAmount=unburnedTypeTokens,
                uint256 _newTotalSupply=caller)


