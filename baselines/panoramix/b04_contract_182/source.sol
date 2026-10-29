# Palkeoramix decompiler. 

const name = 'Vitalik2X'
const multiplier = 10^18
const decimals = 18
const symbol = 'V2X'

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  owner is address at storage 3
  creationBlock is uint256 at storage 4
  mainPotTokenBalance is uint256 at storage 5
  mainPotETHBalance is uint256 at storage 6
  blockLockOf is mapping of uint256 at storage 7

def creationBlock(): # not payable
  return creationBlock

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def mainPotETHBalance(): # not payable
  return mainPotETHBalance

def owner(): # not payable
  return owner

def blockLockOf(address _owner): # not payable
  return blockLockOf[address(_owner)]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def mainPotTokenBalance(): # not payable
  return mainPotTokenBalance

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def accountLocked(): # not payable
  return (block.number < blockLockOf[caller])

def ethSliceCap(): # not payable
  if not mainPotETHBalance:
      return 0
  require mainPotETHBalance
  require 30 * mainPotETHBalance / mainPotETHBalance == 30
  return (30 * mainPotETHBalance / 100)

def tokenSliceCap(): # not payable
  if not mainPotTokenBalance:
      return 0
  require mainPotTokenBalance
  require 30 * mainPotTokenBalance / mainPotTokenBalance == 30
  return (30 * mainPotTokenBalance / 100)

def donateETHToMainPot() payable: 
  require call.value > 0
  require mainPotETHBalance + call.value >= mainPotETHBalance
  mainPotETHBalance += call.value
  log DonatedETH(
        address donator=call.value,
        uint256 amount=caller)
  return 1

def withdrawETH(): # not payable
  require caller == owner
  require mainPotETHBalance <= eth.balance(this.address)
  call owner with:
     value eth.balance(this.address) - mainPotETHBalance wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  require spender
  if amount:
      require not allowance[caller][address(spender)]
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def withdrawToken(address _tokenAddress): # not payable
  require caller == owner
  require _tokenAddress != this.address
  require ext_code.size(_tokenAddress)
  call _tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(_tokenAddress)
  call _tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def donateTokensToMainPot(uint256 amount): # not payable
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
  balanceOf[address(this.address)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=this.address)
  require mainPotTokenBalance + amount >= mainPotTokenBalance
  mainPotTokenBalance += amount
  log DonatedTokens(
        address donator=amount,
        uint256 amount=caller)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if block.number < blockLockOf[address(sender)]:
      revert with 0, 'Address is still locked.'
  require sender
  require recipient
  require recipient != this.address
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  if block.number < blockLockOf[caller]:
      revert with 0, 'Address is still locked.'
  if recipient != this.address:
      require amount <= balanceOf[caller]
      balanceOf[caller] -= amount
      require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
      balanceOf[address(recipient)] += amount
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=recipient)
  else:
      if balanceOf[caller] < amount:
          revert with 0, 'Owner doesnt have enough tokens.'
      if block.number - creationBlock / 5 > 1337:
          blockLockOf[caller] = block.number + (block.number - creationBlock / 5)
      else:
          blockLockOf[caller] = block.number + 1337
      if blockLockOf[caller] >= block.number + 42000:
          blockLockOf[caller] = block.number + 42000
      require totalSupply + amount >= totalSupply
      totalSupply += amount
      require balanceOf[caller] + amount >= balanceOf[caller]
      balanceOf[caller] += amount
      log Transfer(
            address from=amount,
            address to=0,
            uint256 value=caller)
  return 1

def transfer(address _to, uint256 _value, bytes _data): # not payable
  require _to != this.address
  if block.number < blockLockOf[caller]:
      revert with 0, 'Address is still locked.'
  if _to != this.address:
      require _value <= balanceOf[caller]
      balanceOf[caller] -= _value
      require balanceOf[address(_to)] + _value >= balanceOf[address(_to)]
      balanceOf[address(_to)] += _value
      log Transfer(
            address from=_value,
            address to=caller,
            uint256 value=_to)
  else:
      if balanceOf[caller] < _value:
          revert with 0, 'Owner doesnt have enough tokens.'
      if block.number - creationBlock / 5 > 1337:
          blockLockOf[caller] = block.number + (block.number - creationBlock / 5)
      else:
          blockLockOf[caller] = block.number + 1337
      if blockLockOf[caller] >= block.number + 42000:
          blockLockOf[caller] = block.number + 42000
      require totalSupply + _value >= totalSupply
      totalSupply += _value
      require balanceOf[caller] + _value >= balanceOf[caller]
      balanceOf[caller] += _value
      log Transfer(
            address from=_value,
            address to=0,
            uint256 value=caller)
  if ext_code.size(_to) > 0:
      require ext_code.size(_to)
      call _to.tokenFallback(address _from, uint256 _value, bytes _data) with:
           gas gas_remaining wei
          args caller, _value, Array(len=_data.length, data=_data[all])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  return 1

def tokenSliceAmount(uint256 amountOfETH): # not payable
  if not mainPotTokenBalance:
      if mainPotETHBalance > 0:
          if mainPotETHBalance:
              if not 0 / mainPotETHBalance:
                  if mainPotETHBalance > 0:
                      if mainPotETHBalance:
                          if 0 / mainPotETHBalance <= 0 / mainPotETHBalance:
                              return 0
              else:
                  if 0 / mainPotETHBalance:
                      if 0 / mainPotETHBalance * amountOfETH / 0 / mainPotETHBalance == amountOfETH:
                          if mainPotETHBalance > 0:
                              if mainPotETHBalance:
                                  if 0 / mainPotETHBalance * amountOfETH / mainPotETHBalance <= 0 / mainPotETHBalance:
                                      return ((0 / mainPotETHBalance) - (0 / mainPotETHBalance * amountOfETH / mainPotETHBalance))
  else:
      if mainPotTokenBalance:
          if mainPotTokenBalance * amountOfETH / mainPotTokenBalance == amountOfETH:
              if mainPotETHBalance > 0:
                  if mainPotETHBalance:
                      if not mainPotTokenBalance * amountOfETH / mainPotETHBalance:
                          if mainPotETHBalance > 0:
                              if mainPotETHBalance:
                                  if 0 / mainPotETHBalance <= mainPotTokenBalance * amountOfETH / mainPotETHBalance:
                                      return ((mainPotTokenBalance * amountOfETH / mainPotETHBalance) - (0 / mainPotETHBalance))
                      else:
                          if mainPotTokenBalance * amountOfETH / mainPotETHBalance:
                              if mainPotTokenBalance * amountOfETH / mainPotETHBalance * amountOfETH / mainPotTokenBalance * amountOfETH / mainPotETHBalance == amountOfETH:
                                  if mainPotETHBalance > 0:
                                      if mainPotETHBalance:
                                          if mainPotTokenBalance * amountOfETH / mainPotETHBalance * amountOfETH / mainPotETHBalance <= mainPotTokenBalance * amountOfETH / mainPotETHBalance:
                                              return ((mainPotTokenBalance * amountOfETH / mainPotETHBalance) - (mainPotTokenBalance * amountOfETH / mainPotETHBalance * amountOfETH / mainPotETHBalance))
  revert

def ethSliceAmount(uint256 amountOfTokens): # not payable
  if not mainPotETHBalance:
      if mainPotTokenBalance > 0:
          if mainPotTokenBalance:
              if not 0 / mainPotTokenBalance:
                  if mainPotTokenBalance > 0:
                      if mainPotTokenBalance:
                          if 0 / mainPotTokenBalance <= 0 / mainPotTokenBalance:
                              return 0
              else:
                  if 0 / mainPotTokenBalance:
                      if 0 / mainPotTokenBalance * amountOfTokens / 0 / mainPotTokenBalance == amountOfTokens:
                          if mainPotTokenBalance > 0:
                              if mainPotTokenBalance:
                                  if 0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance <= 0 / mainPotTokenBalance:
                                      return ((0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance))
  else:
      if mainPotETHBalance:
          if mainPotETHBalance * amountOfTokens / mainPotETHBalance == amountOfTokens:
              if mainPotTokenBalance > 0:
                  if mainPotTokenBalance:
                      if not mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                          if mainPotTokenBalance > 0:
                              if mainPotTokenBalance:
                                  if 0 / mainPotTokenBalance <= mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                                      return ((mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (0 / mainPotTokenBalance))
                      else:
                          if mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                              if mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotETHBalance * amountOfTokens / mainPotTokenBalance == amountOfTokens:
                                  if mainPotTokenBalance > 0:
                                      if mainPotTokenBalance:
                                          if mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance <= mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                                              return ((mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance))
  revert

def tokenSlicePercentage(uint256 amountOfEth): # not payable
  if not mainPotTokenBalance:
      if mainPotETHBalance > 0:
          if mainPotETHBalance:
              if not 0 / mainPotETHBalance:
                  if mainPotETHBalance > 0:
                      if mainPotETHBalance:
                          if 0 / mainPotETHBalance <= 0 / mainPotETHBalance:
                              if mainPotTokenBalance > 0:
                                  if mainPotTokenBalance:
                                      return (0 / mainPotTokenBalance)
              else:
                  if 0 / mainPotETHBalance:
                      if 0 / mainPotETHBalance * amountOfEth / 0 / mainPotETHBalance == amountOfEth:
                          if mainPotETHBalance > 0:
                              if mainPotETHBalance:
                                  if 0 / mainPotETHBalance * amountOfEth / mainPotETHBalance <= 0 / mainPotETHBalance:
                                      if not (0 / mainPotETHBalance) - (0 / mainPotETHBalance * amountOfEth / mainPotETHBalance):
                                          if mainPotTokenBalance > 0:
                                              if mainPotTokenBalance:
                                                  return (0 / mainPotTokenBalance)
                                      else:
                                          if (0 / mainPotETHBalance) - (0 / mainPotETHBalance * amountOfEth / mainPotETHBalance):
                                              if (100 * 0 / mainPotETHBalance) - (100 * 0 / mainPotETHBalance * amountOfEth / mainPotETHBalance) / (0 / mainPotETHBalance) - (0 / mainPotETHBalance * amountOfEth / mainPotETHBalance) == 100:
                                                  if mainPotTokenBalance > 0:
                                                      if mainPotTokenBalance:
                                                          return ((100 * 0 / mainPotETHBalance) - (100 * 0 / mainPotETHBalance * amountOfEth / mainPotETHBalance) / mainPotTokenBalance)
  else:
      if mainPotTokenBalance:
          if mainPotTokenBalance * amountOfEth / mainPotTokenBalance == amountOfEth:
              if mainPotETHBalance > 0:
                  if mainPotETHBalance:
                      if not mainPotTokenBalance * amountOfEth / mainPotETHBalance:
                          if mainPotETHBalance > 0:
                              if mainPotETHBalance:
                                  if 0 / mainPotETHBalance <= mainPotTokenBalance * amountOfEth / mainPotETHBalance:
                                      if not (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (0 / mainPotETHBalance):
                                          if mainPotTokenBalance > 0:
                                              if mainPotTokenBalance:
                                                  return (0 / mainPotTokenBalance)
                                      else:
                                          if (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (0 / mainPotETHBalance):
                                              if (100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (100 * 0 / mainPotETHBalance) / (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (0 / mainPotETHBalance) == 100:
                                                  if mainPotTokenBalance > 0:
                                                      if mainPotTokenBalance:
                                                          return ((100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (100 * 0 / mainPotETHBalance) / mainPotTokenBalance)
                      else:
                          if mainPotTokenBalance * amountOfEth / mainPotETHBalance:
                              if mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotTokenBalance * amountOfEth / mainPotETHBalance == amountOfEth:
                                  if mainPotETHBalance > 0:
                                      if mainPotETHBalance:
                                          if mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance <= mainPotTokenBalance * amountOfEth / mainPotETHBalance:
                                              if not (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance):
                                                  if mainPotTokenBalance > 0:
                                                      if mainPotTokenBalance:
                                                          return (0 / mainPotTokenBalance)
                                              else:
                                                  if (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance):
                                                      if (100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance) / (mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance) == 100:
                                                          if mainPotTokenBalance > 0:
                                                              if mainPotTokenBalance:
                                                                  return ((100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance) - (100 * mainPotTokenBalance * amountOfEth / mainPotETHBalance * amountOfEth / mainPotETHBalance) / mainPotTokenBalance)
  revert

def ethSlicePercentage(uint256 amountOfTokens): # not payable
  if not mainPotETHBalance:
      if mainPotTokenBalance > 0:
          if mainPotTokenBalance:
              if not 0 / mainPotTokenBalance:
                  if mainPotTokenBalance > 0:
                      if mainPotTokenBalance:
                          if 0 / mainPotTokenBalance <= 0 / mainPotTokenBalance:
                              if mainPotETHBalance > 0:
                                  if mainPotETHBalance:
                                      return (0 / mainPotETHBalance)
              else:
                  if 0 / mainPotTokenBalance:
                      if 0 / mainPotTokenBalance * amountOfTokens / 0 / mainPotTokenBalance == amountOfTokens:
                          if mainPotTokenBalance > 0:
                              if mainPotTokenBalance:
                                  if 0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance <= 0 / mainPotTokenBalance:
                                      if not (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance):
                                          if mainPotETHBalance > 0:
                                              if mainPotETHBalance:
                                                  return (0 / mainPotETHBalance)
                                      else:
                                          if (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance):
                                              if (100 * 0 / mainPotTokenBalance) - (100 * 0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) / (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) == 100:
                                                  if mainPotETHBalance > 0:
                                                      if mainPotETHBalance:
                                                          return ((100 * 0 / mainPotTokenBalance) - (100 * 0 / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) / mainPotETHBalance)
  else:
      if mainPotETHBalance:
          if mainPotETHBalance * amountOfTokens / mainPotETHBalance == amountOfTokens:
              if mainPotTokenBalance > 0:
                  if mainPotTokenBalance:
                      if not mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                          if mainPotTokenBalance > 0:
                              if mainPotTokenBalance:
                                  if 0 / mainPotTokenBalance <= mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                                      if not (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (0 / mainPotTokenBalance):
                                          if mainPotETHBalance > 0:
                                              if mainPotETHBalance:
                                                  return (0 / mainPotETHBalance)
                                      else:
                                          if (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (0 / mainPotTokenBalance):
                                              if (100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (100 * 0 / mainPotTokenBalance) / (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (0 / mainPotTokenBalance) == 100:
                                                  if mainPotETHBalance > 0:
                                                      if mainPotETHBalance:
                                                          return ((100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (100 * 0 / mainPotTokenBalance) / mainPotETHBalance)
                      else:
                          if mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                              if mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotETHBalance * amountOfTokens / mainPotTokenBalance == amountOfTokens:
                                  if mainPotTokenBalance > 0:
                                      if mainPotTokenBalance:
                                          if mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance <= mainPotETHBalance * amountOfTokens / mainPotTokenBalance:
                                              if not (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance):
                                                  if mainPotETHBalance > 0:
                                                      if mainPotETHBalance:
                                                          return (0 / mainPotETHBalance)
                                              else:
                                                  if (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance):
                                                      if (100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) / (mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) == 100:
                                                          if mainPotETHBalance > 0:
                                                              if mainPotETHBalance:
                                                                  return ((100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance) - (100 * mainPotETHBalance * amountOfTokens / mainPotTokenBalance * amountOfTokens / mainPotTokenBalance) / mainPotETHBalance)
  revert

def sellTokensToPot(uint256 amount): # not payable
  if not mainPotETHBalance:
      require mainPotTokenBalance > 0
      require mainPotTokenBalance
      if not 0 / mainPotTokenBalance:
          require mainPotTokenBalance > 0
          require mainPotTokenBalance
          require 0 / mainPotTokenBalance <= 0 / mainPotTokenBalance
          if mainPotETHBalance:
              require mainPotETHBalance
              require 30 * mainPotETHBalance / mainPotETHBalance == 30
              if 0 > 30 * mainPotETHBalance / 100:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
          balanceOf[address(this.address)] += amount
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=this.address)
          require mainPotTokenBalance + amount >= mainPotTokenBalance
          mainPotTokenBalance += amount
          require 0 <= mainPotETHBalance
          call caller with:
               gas 2300 wei
      else:
          require 0 / mainPotTokenBalance
          require 0 / mainPotTokenBalance * amount / 0 / mainPotTokenBalance == amount
          require mainPotTokenBalance > 0
          require mainPotTokenBalance
          require 0 / mainPotTokenBalance * amount / mainPotTokenBalance <= 0 / mainPotTokenBalance
          if not mainPotETHBalance:
              if (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amount / mainPotTokenBalance) > 0:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          else:
              require mainPotETHBalance
              require 30 * mainPotETHBalance / mainPotETHBalance == 30
              if (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amount / mainPotTokenBalance) > 30 * mainPotETHBalance / 100:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
          balanceOf[address(this.address)] += amount
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=this.address)
          require mainPotTokenBalance + amount >= mainPotTokenBalance
          mainPotTokenBalance += amount
          require (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amount / mainPotTokenBalance) <= mainPotETHBalance
          mainPotETHBalance = mainPotETHBalance - (0 / mainPotTokenBalance) + (0 / mainPotTokenBalance * amount / mainPotTokenBalance)
          call caller with:
             value (0 / mainPotTokenBalance) - (0 / mainPotTokenBalance * amount / mainPotTokenBalance) wei
               gas 2300 * is_zero(value) wei
  else:
      require mainPotETHBalance
      require mainPotETHBalance * amount / mainPotETHBalance == amount
      require mainPotTokenBalance > 0
      require mainPotTokenBalance
      if not mainPotETHBalance * amount / mainPotTokenBalance:
          require mainPotTokenBalance > 0
          require mainPotTokenBalance
          require 0 / mainPotTokenBalance <= mainPotETHBalance * amount / mainPotTokenBalance
          if not mainPotETHBalance:
              if (mainPotETHBalance * amount / mainPotTokenBalance) - (0 / mainPotTokenBalance) > 0:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          else:
              require mainPotETHBalance
              require 30 * mainPotETHBalance / mainPotETHBalance == 30
              if (mainPotETHBalance * amount / mainPotTokenBalance) - (0 / mainPotTokenBalance) > 30 * mainPotETHBalance / 100:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
          balanceOf[address(this.address)] += amount
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=this.address)
          require mainPotTokenBalance + amount >= mainPotTokenBalance
          mainPotTokenBalance += amount
          require (mainPotETHBalance * amount / mainPotTokenBalance) - (0 / mainPotTokenBalance) <= mainPotETHBalance
          mainPotETHBalance = mainPotETHBalance - (mainPotETHBalance * amount / mainPotTokenBalance) + (0 / mainPotTokenBalance)
          call caller with:
             value (mainPotETHBalance * amount / mainPotTokenBalance) - (0 / mainPotTokenBalance) wei
               gas 2300 * is_zero(value) wei
      else:
          require mainPotETHBalance * amount / mainPotTokenBalance
          require mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotETHBalance * amount / mainPotTokenBalance == amount
          require mainPotTokenBalance > 0
          require mainPotTokenBalance
          require mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance <= mainPotETHBalance * amount / mainPotTokenBalance
          if not mainPotETHBalance:
              if (mainPotETHBalance * amount / mainPotTokenBalance) - (mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance) > 0:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          else:
              require mainPotETHBalance
              require 30 * mainPotETHBalance / mainPotETHBalance == 30
              if (mainPotETHBalance * amount / mainPotTokenBalance) - (mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance) > 30 * mainPotETHBalance / 100:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Token amount sent is above the cap.'
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require balanceOf[address(this.address)] + amount >= balanceOf[address(this.address)]
          balanceOf[address(this.address)] += amount
          log Transfer(
                address from=amount,
                address to=caller,
                uint256 value=this.address)
          require mainPotTokenBalance + amount >= mainPotTokenBalance
          mainPotTokenBalance += amount
          require (mainPotETHBalance * amount / mainPotTokenBalance) - (mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance) <= mainPotETHBalance
          mainPotETHBalance = mainPotETHBalance - (mainPotETHBalance * amount / mainPotTokenBalance) + (mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance)
          call caller with:
             value (mainPotETHBalance * amount / mainPotTokenBalance) - (mainPotETHBalance * amount / mainPotTokenBalance * amount / mainPotTokenBalance) wei
               gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log SoldTokensFromPot(
        address seller=amount,
        uint256 amount=caller)
  return 1

def buyTokensFromPot() payable: 
  require call.value > 0
  if not mainPotTokenBalance:
      require mainPotETHBalance > 0
      require mainPotETHBalance
      if not 0 / mainPotETHBalance:
          require mainPotETHBalance > 0
          require mainPotETHBalance
          require 0 / mainPotETHBalance <= 0 / mainPotETHBalance
          if mainPotTokenBalance:
              require mainPotTokenBalance
              require 30 * mainPotTokenBalance / mainPotTokenBalance == 30
              if 0 > 30 * mainPotTokenBalance / 100:
                  revert with 0, 'Msg.value is above the cap.'
          if mainPotTokenBalance < 10^15:
              revert with 0, 'Pot does not have enough tokens.'
          require mainPotETHBalance + call.value >= mainPotETHBalance
          mainPotETHBalance += call.value
          require 0 <= mainPotTokenBalance
          require 0 <= balanceOf[address(this.address)]
          require balanceOf[caller] >= balanceOf[caller]
          log Transfer(
                address from=0,
                address to=this.address,
                uint256 value=caller)
          log BoughtTokensFromPot(
                address buyer=0,
                uint256 amount=caller)
          return 0
      require 0 / mainPotETHBalance
      require 0 / mainPotETHBalance * call.value / 0 / mainPotETHBalance == call.value
      require mainPotETHBalance > 0
      require mainPotETHBalance
      require 0 / mainPotETHBalance * call.value / mainPotETHBalance <= 0 / mainPotETHBalance
      if not mainPotTokenBalance:
          if (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance) > 0:
              revert with 0, 'Msg.value is above the cap.'
      else:
          require mainPotTokenBalance
          require 30 * mainPotTokenBalance / mainPotTokenBalance == 30
          if (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance) > 30 * mainPotTokenBalance / 100:
              revert with 0, 'Msg.value is above the cap.'
      if mainPotTokenBalance < 10^15:
          revert with 0, 'Pot does not have enough tokens.'
      require mainPotETHBalance + call.value >= mainPotETHBalance
      mainPotETHBalance += call.value
      require (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance) <= mainPotTokenBalance
      mainPotTokenBalance = mainPotTokenBalance - (0 / mainPotETHBalance) + (0 / mainPotETHBalance * call.value / mainPotETHBalance)
      require (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance) <= balanceOf[address(this.address)]
      balanceOf[address(this.address)] = balanceOf[address(this.address)] - (0 / mainPotETHBalance) + (0 / mainPotETHBalance * call.value / mainPotETHBalance)
      require balanceOf[caller] + (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance) >= balanceOf[caller]
      balanceOf[caller] = balanceOf[caller] + (0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance)
      log Transfer(
            address from=((0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance)),
            address to=this.address,
            uint256 value=caller)
      log BoughtTokensFromPot(
            address buyer=((0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance)),
            uint256 amount=caller)
      return ((0 / mainPotETHBalance) - (0 / mainPotETHBalance * call.value / mainPotETHBalance))
  require mainPotTokenBalance
  require mainPotTokenBalance * call.value / mainPotTokenBalance == call.value
  require mainPotETHBalance > 0
  require mainPotETHBalance
  if not mainPotTokenBalance * call.value / mainPotETHBalance:
      require mainPotETHBalance > 0
      require mainPotETHBalance
      require 0 / mainPotETHBalance <= mainPotTokenBalance * call.value / mainPotETHBalance
      if not mainPotTokenBalance:
          if (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance) > 0:
              revert with 0, 'Msg.value is above the cap.'
      else:
          require mainPotTokenBalance
          require 30 * mainPotTokenBalance / mainPotTokenBalance == 30
          if (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance) > 30 * mainPotTokenBalance / 100:
              revert with 0, 'Msg.value is above the cap.'
      if mainPotTokenBalance < 10^15:
          revert with 0, 'Pot does not have enough tokens.'
      require mainPotETHBalance + call.value >= mainPotETHBalance
      mainPotETHBalance += call.value
      require (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance) <= mainPotTokenBalance
      mainPotTokenBalance = mainPotTokenBalance - (mainPotTokenBalance * call.value / mainPotETHBalance) + (0 / mainPotETHBalance)
      require (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance) <= balanceOf[address(this.address)]
      balanceOf[address(this.address)] = balanceOf[address(this.address)] - (mainPotTokenBalance * call.value / mainPotETHBalance) + (0 / mainPotETHBalance)
      require balanceOf[caller] + (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance) >= balanceOf[caller]
      balanceOf[caller] = balanceOf[caller] + (mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance)
      log Transfer(
            address from=((mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance)),
            address to=this.address,
            uint256 value=caller)
      log BoughtTokensFromPot(
            address buyer=((mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance)),
            uint256 amount=caller)
      return ((mainPotTokenBalance * call.value / mainPotETHBalance) - (0 / mainPotETHBalance))
  require mainPotTokenBalance * call.value / mainPotETHBalance
  require mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotTokenBalance * call.value / mainPotETHBalance == call.value
  require mainPotETHBalance > 0
  require mainPotETHBalance
  require mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance <= mainPotTokenBalance * call.value / mainPotETHBalance
  if not mainPotTokenBalance:
      if (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance) > 0:
          revert with 0, 'Msg.value is above the cap.'
  else:
      require mainPotTokenBalance
      require 30 * mainPotTokenBalance / mainPotTokenBalance == 30
      if (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance) > 30 * mainPotTokenBalance / 100:
          revert with 0, 'Msg.value is above the cap.'
  if mainPotTokenBalance < 10^15:
      revert with 0, 'Pot does not have enough tokens.'
  require mainPotETHBalance + call.value >= mainPotETHBalance
  mainPotETHBalance += call.value
  require (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance) <= mainPotTokenBalance
  mainPotTokenBalance = mainPotTokenBalance - (mainPotTokenBalance * call.value / mainPotETHBalance) + (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance)
  require (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance) <= balanceOf[address(this.address)]
  balanceOf[address(this.address)] = balanceOf[address(this.address)] - (mainPotTokenBalance * call.value / mainPotETHBalance) + (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance)
  require balanceOf[caller] + (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance) >= balanceOf[caller]
  balanceOf[caller] = balanceOf[caller] + (mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance)
  log Transfer(
        address from=((mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance)),
        address to=this.address,
        uint256 value=caller)
  log BoughtTokensFromPot(
        address buyer=((mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance)),
        uint256 amount=caller)
  return ((mainPotTokenBalance * call.value / mainPotETHBalance) - (mainPotTokenBalance * call.value / mainPotETHBalance * call.value / mainPotETHBalance))


