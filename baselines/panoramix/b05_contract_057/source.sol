# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  name is array of uint256 at storage 0
  decimals is uint8 at storage 1
  symbol is array of uint256 at storage 2
  _owner is address at storage 3
  _premineAddress is address at storage 4
  _devAddress is address at storage 5
  _devFeesAddr is address at storage 6
  _tokePerEth is uint256 at storage 7
  _coldStorage is uint8 at storage 8
  _receiveEth is uint8 at storage 8 offset 8
  stor8 is uint8 at storage 8 offset 16
  stor8 is uint8 at storage 8 offset 24
  stor8 is uint256 at storage 8 offset 24
  stor8 is uint256 at storage 8 offset 8
  stor9 is uint256 at storage 9
  stor10 is uint256 at storage 10
  stor11 is uint256 at storage 11
  stor12 is uint256 at storage 12
  _totalSupply is uint256 at storage 13
  _circulatingSupply is uint256 at storage 14
  _frozenTokens is uint256 at storage 15
  balances is mapping of uint256 at storage 16
  stor17 is mapping of uint8 at storage 17
  exchangeRates is mapping of uint256 at storage 18

def name(): # not payable
  return name[0 len name.length]

def _devFeesAddr(): # not payable
  return _devFeesAddr

def _premine(): # not payable
  return _premineAddress

def _coldStorage(): # not payable
  return bool(_coldStorage)

def totalSupply(): # not payable
  return _totalSupply

def balances(address _param1): # not payable
  return balances[_param1]

def getCirculatingSupply(): # not payable
  return _circulatingSupply

def decimals(): # not payable
  return decimals

def _totalSupply(): # not payable
  return _totalSupply

def balanceOf(address account): # not payable
  return balances[address(account)]

def _frozenTokens(): # not payable
  return _frozenTokens

def exchangeRates(address _param1): # not payable
  return exchangeRates[_param1]

def _receiveEth(): # not payable
  return bool(_receiveEth)

def symbol(): # not payable
  return symbol[0 len symbol.length]

def _circulatingSupply(): # not payable
  return _circulatingSupply

def _owner(): # not payable
  return _owner

def contractExchangeRate(address _exchangingContract): # not payable
  return exchangeRates[address(_exchangingContract)]

def _tokePerEth(): # not payable
  return _tokePerEth

def canExchange(address _targetContract): # not payable
  return bool(stor17[address(_targetContract)])

def _dev(): # not payable
  return _devAddress

def exchangePartners(address _param1): # not payable
  return bool(stor17[_param1])

#
#  Regular functions
#

def getLifeVal(): # not payable
  if _owner != caller:
      require caller == _devAddress
  return stor10

def changeDev(address _receiver): # not payable
  require caller == _devAddress
  _owner = _receiver

def changeOwner(address _newOwner): # not payable
  require caller == _owner
  _devAddress = _newOwner

def changeDevFeesAddr(address _receiver): # not payable
  require caller == _devAddress
  _devFeesAddr = _receiver

def toggleFreezeTokensFlag(): # not payable
  if _devAddress != caller:
      require caller == _owner
  if _coldStorage:
      _coldStorage = 0
  else:
      _coldStorage = 1

def changePayRate(uint256 _newRate): # not payable
  if _owner != caller:
      require caller == _devAddress
  require _newRate >= 0
  _tokePerEth = _newRate

def addExchangePartnerTargetAddress(address _partner): # not payable
  if _devAddress != caller:
      require caller == _owner
  stor17[address(_partner)] = 1

def removeExchangePartnerTargetAddress(address _partner): # not payable
  if _devAddress != caller:
      require caller == _owner
  stor17[address(_partner)] = 0

def toggleReceiveEth(): # not payable
  if _devAddress != caller:
      require caller == _owner
  if _receiveEth:
      Mask(248, 0, stor8.field_8) = 0
  else:
      Mask(248, 0, stor8.field_8) = 1

def updateFeeAmount(uint256 _newFee): # not payable
  if _devAddress != caller:
      require caller == _owner
  require _newFee >= 0
  require _newFee <= 100
  stor9 = 100 * _newFee

def defrostFrozenTokens(): # not payable
  if _devAddress != caller:
      require caller == _owner
  require _totalSupply + _frozenTokens >= _totalSupply
  _totalSupply += _frozenTokens
  _frozenTokens = 0

def payFeesToggle(): # not payable
  if _devAddress != caller:
      require caller == _owner
  if not uint8(stor8.field_24):
      Mask(232, 0, stor8.field_24) = 1
  else:
      Mask(232, 0, stor8.field_24) = 0

def withdrawDevFees(): # not payable
  require uint8(stor8.field_24)
  call _devFeesAddr with:
     value stor12 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  stor12 = 0

def addExchangePartnerAddressAndRate(address _partner, uint256 _rate): # not payable
  if _devAddress != caller:
      require caller == _owner
  require ext_code.size(_partner) > 0
  exchangeRates[address(_partner)] = _rate

def safeWithdrawal(address _receiver, uint256 _value): # not payable
  require caller == _owner
  if _value:
      require _value
      require 10^18 * _value / _value == 10^18
  if uint8(stor8.field_16):
      if uint8(stor8.field_24):
          call _devFeesAddr with:
             value stor12 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      stor12 = 0
  require 10^18 * _value <= eth.balance(this.address)
  call _receiver with:
     value 10^18 * _value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def _fallback(?) payable: # default function
  require call.value > 0
  require _receiveEth
  if call.value:
      require call.value
      require call.value * _tokePerEth / call.value == _tokePerEth
  require _totalSupply >= call.value * _tokePerEth / 10^18
  require call.value * _tokePerEth / 10^18 <= _totalSupply
  _totalSupply -= call.value * _tokePerEth / 10^18
  require balances[caller] + (call.value * _tokePerEth / 10^18) >= balances[caller]
  balances[caller] += call.value * _tokePerEth / 10^18
  require _circulatingSupply + (call.value * _tokePerEth / 10^18) >= _circulatingSupply
  _circulatingSupply += call.value * _tokePerEth / 10^18
  log Transfer(
        address from=(call.value * _tokePerEth / 10^18),
        address to=this.address,
        uint256 value=caller)
  require stor10 + call.value >= stor10
  stor10 += call.value
  if uint8(stor8.field_16):
      if uint8(stor8.field_24):
          require stor12 + (call.value * stor9 / 10000) >= stor12
          stor12 += call.value * stor9 / 10000
      else:
          if stor10 >= stor11:
              Mask(232, 0, stor8.field_24) = 1
          if uint8(stor8.field_24):
              require stor12 + (call.value * stor9 / 10000) >= stor12
              stor12 += call.value * stor9 / 10000

def exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _RequestedTokens): # not payable
  require exchangeRates[caller] > 0
  if _RequestedTokens:
      require _RequestedTokens
      require _RequestedTokens * exchangeRates[address(_source)] / _RequestedTokens == exchangeRates[address(_source)]
  require _RequestedTokens * exchangeRates[address(_source)] <= _totalSupply
  require balances[address(_recipient)] + (_RequestedTokens * exchangeRates[address(_source)]) >= balances[address(_recipient)]
  balances[address(_recipient)] += _RequestedTokens * exchangeRates[address(_source)]
  require _RequestedTokens * exchangeRates[address(_source)] <= _totalSupply
  _totalSupply += -1 * _RequestedTokens * exchangeRates[address(_source)]
  require _circulatingSupply + (_RequestedTokens * exchangeRates[address(_source)]) >= _circulatingSupply
  _circulatingSupply += _RequestedTokens * exchangeRates[address(_source)]
  log Exchanged(
        address _from=(_RequestedTokens * exchangeRates[address(_source)]),
        address _to=_source,
        uint256 _value=_recipient)
  log Transfer(
        address from=(_RequestedTokens * exchangeRates[address(_source)]),
        address to=this.address,
        uint256 value=_recipient)

def transfer(address _to, uint256 _value, bytes _data): # not payable
  require balances[caller] >= _value
  if _to == this.address:
      require _totalSupply + _value >= _totalSupply
      _totalSupply += _value
      require _value <= balances[caller]
      balances[caller] -= _value
      log Transfer(
            address from=_value,
            address to=caller,
            uint256 value=_to)
  else:
      if not ext_code.size(_to):
          require _value <= balances[caller]
          balances[caller] -= _value
          require balances[address(_to)] + _value >= balances[address(_to)]
          balances[address(_to)] += _value
          log Transfer(
                address from=_value,
                address to=caller,
                uint256 value=_to)
      else:
          require stor17[address(_to)]
          require ext_code.size(_to)
          call _to.exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _RequestedTokens) with:
               gas gas_remaining wei
              args address(this.address), caller, _value
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          if not _coldStorage:
              require _totalSupply + _value >= _totalSupply
              _totalSupply += _value
          else:
              require _frozenTokens + _value >= _frozenTokens
              _frozenTokens += _value
          require _value <= balances[caller]
          balances[caller] -= _value
          require _value <= _circulatingSupply
          _circulatingSupply -= _value
          log Exchanged(
                address _from=_value,
                address _to=caller,
                uint256 _value=_to)
          log Transfer(
                address from=_value,
                address to=caller,
                uint256 value=this.address)

def transfer(address recipient, uint256 amount): # not payable
  require balances[caller] >= amount
  if recipient == this.address:
      require _totalSupply + amount >= _totalSupply
      _totalSupply += amount
      require amount <= balances[caller]
      balances[caller] -= amount
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=recipient)
  else:
      if not ext_code.size(recipient):
          require amount <= balances[caller]
          balances[caller] -= amount
          require balances[address(recipient)] + amount >= balances[address(recipient)]
          balances[address(recipient)] += amount
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=recipient)
      else:
          require stor17[address(recipient)]
          require ext_code.size(recipient)
          call recipient.exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _RequestedTokens) with:
               gas gas_remaining wei
              args address(this.address), caller, amount
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          if not _coldStorage:
              require _totalSupply + amount >= _totalSupply
              _totalSupply += amount
          else:
              require _frozenTokens + amount >= _frozenTokens
              _frozenTokens += amount
          require amount <= balances[caller]
          balances[caller] -= amount
          require amount <= _circulatingSupply
          _circulatingSupply -= amount
          log Exchanged(
                address _from=amount,
                address _to=caller,
                uint256 _value=recipient)
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=this.address)


