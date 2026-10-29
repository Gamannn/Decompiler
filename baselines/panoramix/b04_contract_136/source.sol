# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenAddress is address at storage 1
  tokenHolderAddress is address at storage 2
  rate is uint256 at storage 3

def rate(): # not payable
  return rate

def tokenHolder(): # not payable
  return tokenHolderAddress

def owner(): # not payable
  return owner

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def isOwner(): # not payable
  return (caller == owner)

def setRate(uint256 _rate): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  rate = _rate

def setTokenHolder(address _tokenHolder): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  tokenHolderAddress = _tokenHolder

def renounceOwnership(): # not payable
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=0)
  owner = 0

def withdrawEther(address _to, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  require _to
  require _value <= eth.balance(this.address)
  call _to with:
     value _value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log WithdrawEther(
        address to=_value,
        uint256 value=_to)

def withdrawTokensTransfer(address _token, address _to, uint256 _value): # not payable
  require calldata.size - 4 >= 96
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  require ext_code.size(_token)
  call _token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_to), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]

def withdrawTokensApprove(address _token, address _spender, uint256 _value): # not payable
  require calldata.size - 4 >= 96
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  require ext_code.size(_token)
  call _token.approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args address(_spender), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  if not newOwner:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  38,
                  0xfe4f776e61626c653a206e6577206f776e657220697320746865207a65726f20616464726573,
                  mem[202 len 26]
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def withdrawTokensTransferFrom(address _token, address _from, address _to, uint256 _value): # not payable
  require calldata.size - 4 >= 128
  if owner != caller:
      revert with 0, 'wOwnable: caller is not the owne'
  require ext_code.size(_token)
  call _token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_from), address(_to), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]

def tokenFallback(address _from, uint256 _value, bytes _data): # not payable
  require calldata.size - 4 >= 96
  require _data <= unknown10000000()
  require _data + 36 <= calldata.size
  require _data.length <= unknown10000000() and _data + _data.length + 36 <= calldata.size
  if tokenAddress != caller:
      revert with 0, 'Invalid token'
  if not _value:
      if rate <= 0:
          revert with 0, 'SafeMath: division by zero'
      require rate
      if 0 / rate > eth.balance(this.address):
          revert with 0, 'Insufficient funds'
      call _from with:
         value 0 / rate wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not tokenHolderAddress:
          mem[ceil32(_data.length) + 128] = _value
          mem[ceil32(_data.length) + 160] = 0 / rate
          log Operation(
                address addr=Mask(8 * -ceil32(_data.length) + _data.length + 32, 0, 0),
                uint256 tokens=mem[_data.length + 160 len -_data.length + ceil32(_data.length) + 32],
                uint256 eth=_from)
      else:
          require ext_code.size(tokenAddress)
          call tokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args tokenHolderAddress, _value
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log Operation(address addr, uint256 tokens, uint256 eth):
                        0,
                        Mask(224, 0, _value),
                        0 / rate,
                        _from,
  else:
      if 10^14 * _value / _value != 10^14:
          revert with 0, 32, 33, 0x73536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, mem[ceil32(_data.length) + 229 len 31]
      if rate <= 0:
          revert with 0, 'SafeMath: division by zero'
      require rate
      if 10^14 * _value / rate > eth.balance(this.address):
          revert with 0, 'Insufficient funds'
      call _from with:
         value 10^14 * _value / rate wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not tokenHolderAddress:
          mem[ceil32(_data.length) + 128] = _value
          mem[ceil32(_data.length) + 160] = 10^14 * _value / rate
          log Operation(
                address addr=Mask(8 * -ceil32(_data.length) + _data.length + 32, 0, 0),
                uint256 tokens=mem[_data.length + 160 len -_data.length + ceil32(_data.length) + 32],
                uint256 eth=_from)
      else:
          require ext_code.size(tokenAddress)
          call tokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args tokenHolderAddress, _value
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log Operation(address addr, uint256 tokens, uint256 eth):
                        0,
                        Mask(224, 0, _value),
                        10^14 * _value / rate,
                        _from,


