# Palkeoramix decompiler. 

def storage:
  paused is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  owner is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  totalSupply is uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  stor6 is uint256 at storage 6
  parentOf is mapping of address at storage 7
  stor8 is array of struct at storage 8
  stor9 is mapping of uint8 at storage 9
  whitelistCounter is uint256 at storage 10
  stor11 is array of uint8 at storage 11
  stor12 is uint256 at storage 12
  stor13 is uint256 at storage 13

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def whitelistCounter(): # not payable
  return whitelistCounter

def decimals(): # not payable
  return decimals

def paused(): # not payable
  return bool(paused)

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def parentOf(address _addr): # not payable
  require calldata.size - 4 >= 32
  return parentOf[address(_addr)]

#
#  Regular functions
#

def getScale(): # not payable
  return stor12, stor13

def renounceOwnership(): # not payable
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  log OwnershipRenounced(address previousOwner=owner)
  owner = 0

def pause(): # not payable
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if paused:
      revert with 0, 'Pausable: not paused'
  stor0 = 1
  log Pause()

def unpause(): # not payable
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if not paused:
      revert with 0, 'Pausable: paused'
  stor0 = 0
  log Unpause()

def setScale(uint256 i, uint256 scale): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  stor12 = i
  stor13 = scale

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if not newOwner:
      revert with 0, 'Ownable: _newOwner illegal'
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def whitelistRewards(): # not payable
  idx = 416
  s = 0
  while 736 > idx + 32:
      mem[idx + 32] = stor11[-(0.03125 / s + 1) + s + (-1 * 0.03125 / s + 1 * s) + 1]
      idx = idx + 32
      s = -(s + 1 / 32) + s + (-1 * s + 1 / 32 * s) + 1
      continue 
  return stor11.length, mem[448 len 288]

def mint(address _to, uint256 _amount): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if totalSupply + _amount < totalSupply:
      revert with 0, 'SafeMath: addition overflow'
  totalSupply += _amount
  if balanceOf[address(_to)] + _amount < balanceOf[address(_to)]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(_to)] += _amount
  log Mint(
        address to=_amount,
        uint256 amount=_to)
  log Transfer(
        address from=_amount,
        address to=0,
        uint256 value=_to)

def burn(uint256 _value): # not payable
  require calldata.size - 4 >= 32
  if _value > balanceOf[caller]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  40,
                  0x68436f696e4d696e65723a205b5f6275726e5d2076616c756520657863656564732062616c616e63,
                  mem[204 len 24]
  if _value > balanceOf[caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[caller] -= _value
  if _value > totalSupply:
      revert with 0, 'SafeMath: subtraction overflow'
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=0)

def withdrawEther(address _to, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if not _to:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  56,
                  0xfe436f696e4d696e65723a205b576974686472617745746865725d20726563697069656e7420697320746865207a65726f20616464726573,
                  mem[220 len 8]
  if eth.balance(this.address) < _value:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  49,
                  0x65436f696e4d696e65723a205b576974686472617745746865725d20616d6f756e7420657863656564732062616c616e63,
                  mem[213 len 15]
  call _to with:
     value _value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def burnByOwner(address _from, uint256 _amount): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'Ownable: [onlyOwner]'
  if _amount > balanceOf[address(_from)]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  40,
                  0x68436f696e4d696e65723a205b5f6275726e5d2076616c756520657863656564732062616c616e63,
                  mem[204 len 24]
  if _amount > balanceOf[address(_from)]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[address(_from)] -= _amount
  if _amount > totalSupply:
      revert with 0, 'SafeMath: subtraction overflow'
  totalSupply -= _amount
  log Burn(
        address from=_amount,
        uint256 value=_from)
  log Transfer(
        address from=_amount,
        address to=_from,
        uint256 value=0)

def _fallback(?) payable: # default function
  if paused:
      revert with 0, 'Pausable: not paused'
  if call.value < 10^18:
      revert with 0, 'CoinMiner: must greater 1 ether'
  if balanceOf[caller] > 0:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  39,
                  0x77436f696e4d696e65723a2062616c616e63652069732067726561746572207468616e207a6572,
                  mem[203 len 25]
  if parentOf[caller]:
      revert with 0, 'CoinMiner: already whitelisted'
  if stor9[caller]:
      revert with 0, 'CoinMiner: already register'
  if 1024 * 10^6 * stor13 / 1024 * 10^6 != stor13:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  33,
                  0x65536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                  mem[197 len 31]
  if stor12 <= 0:
      revert with 0, 'SafeMath: division by zero'
  require stor12
  if 1024 * 10^6 * stor13 / stor12 > call.value:
      revert with 0, 'SafeMath: subtraction overflow'
  stor9[caller] = 1
  call caller with:
     value call.value - (1024 * 10^6 * stor13 / stor12) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if totalSupply + 1024 * 10^6 < totalSupply:
      revert with 0, 'SafeMath: addition overflow'
  totalSupply += 1024 * 10^6
  if balanceOf[caller] + 1024 * 10^6 < balanceOf[caller]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[caller] += 1024 * 10^6
  log Mint(
        address to=1024 * 10^6,
        uint256 amount=caller)
  log Transfer(
        address from=1024 * 10^6,
        address to=0,
        uint256 value=caller)

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if amount == stor6:
      if parentOf[address(recipient)]:
          if not parentOf[caller]:
              parentOf[caller] = recipient
              stor8[address(recipient)].field_0++
              stor8[address(recipient)][stor8[address(recipient)].field_0].field_0 = caller
              if whitelistCounter + 1 < whitelistCounter:
                  revert with 0, 'SafeMath: addition overflow'
              whitelistCounter++
              log JoinWhiteList(
                    address parent=recipient,
                    address child=caller)
  if amount > balanceOf[caller]:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x73436f696e4d696e65723a205b5f6d6f76655d2062616c616e6365206e6f7420656e6f7567,
                  mem[201 len 27]
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x73436f696e4d696e65723a205b5f6d6f76655d2062616c616e6365206e6f7420656e6f7567,
                  mem[201 len 27]
  if amount > balanceOf[caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[caller] -= amount
  if balanceOf[address(recipient)] + amount < balanceOf[address(recipient)]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def whitelistOf(address who): # not payable
  require calldata.size - 4 >= 32
  if not stor8[address(who)].field_0:
      mem[(32 * stor8[address(who)].field_0) + 128] = 32
      mem[(32 * stor8[address(who)].field_0) + 160] = stor8[address(who)].field_0
      mem[(32 * stor8[address(who)].field_0) + 192 len floor32(stor8[address(who)].field_0)] = mem[128 len floor32(stor8[address(who)].field_0)]
      return memory
        from (32 * stor8[address(who)].field_0) + 128
         len (96 * stor8[address(who)].field_0) + 64
  mem[128] = stor8[address(who)].field_0
  idx = 128
  s = 0
  while (32 * stor8[address(who)].field_0) + 96 > idx:
      mem[idx + 32] = stor8[address(who)][s].field_256
      idx = idx + 32
      s = s + 1
      continue 
  mem[(32 * stor8[address(who)].field_0) + 192 len floor32(stor8[address(who)].field_0)] = mem[128 len floor32(stor8[address(who)].field_0)]
  return Array(len=stor8[address(who)].field_0, data=mem[128 len floor32(stor8[address(who)].field_0)], mem[(32 * stor8[address(who)].field_0) + floor32(stor8[address(who)].field_0) + 192 len (32 * stor8[address(who)].field_0) - floor32(stor8[address(who)].field_0)]), 


