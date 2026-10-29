# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  newOwner is address at storage 1
  symbol is array of uint256 at storage 2
  name is array of uint256 at storage 3
  decimals is uint8 at storage 4
  stor5 is uint256 at storage 5
  crowdsaleEnabled is uint8 at storage 6
  ethPerToken is uint256 at storage 7
  bonusMinEth is uint256 at storage 8
  bonusPct is uint256 at storage 9
  balanceOf is mapping of uint256 at storage 10
  allowance is mapping of uint256 at storage 11

def name(): # not payable
  return name[0 len name.length]

def crowdsaleEnabled(): # not payable
  return bool(crowdsaleEnabled)

def decimals(): # not payable
  return decimals

def bonusPct(): # not payable
  return bonusPct

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def bonusMinEth(): # not payable
  return bonusMinEth

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def ethPerToken(): # not payable
  return ethPerToken

def newOwner(): # not payable
  return newOwner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def enableCrowdsale(): # not payable
  require caller == owner
  crowdsaleEnabled = 1

def disableCrowdsale(): # not payable
  require caller == owner
  crowdsaleEnabled = 0

def setTokenPrice(uint256 newPrice): # not payable
  require caller == owner
  ethPerToken = newPrice

def transferOwnership(address newOwner): # not payable
  require caller == owner
  newOwner = newOwner

def totalSupply(): # not payable
  require balanceOf[0] <= stor5
  return (stor5 - balanceOf[0])

def setBonus(uint256 _maxBonus, uint256 _bonusDuration): # not payable
  require caller == owner
  bonusMinEth = _bonusDuration
  bonusPct = _maxBonus

def acceptOwnership(): # not payable
  require caller == newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner
  newOwner = 0

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def withdraw(uint256 amount): # not payable
  require caller == owner
  require amount > 0
  require amount <= eth.balance(this.address)
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def transferAnyERC20Token(address tokenAddress, uint256 tokens): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, tokens
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])

def burn(uint256 _value): # not payable
  require caller == owner
  require _value > 0
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= stor5
  stor5 -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)

def transfer(address recipient, uint256 amount): # not payable
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=_spender)
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require crowdsaleEnabled
  if not call.value:
      if bonusPct > 0:
          if call.value >= bonusMinEth:
              log Bonus(
                    address =0,
                    uint256 =caller)
      require 0 <= balanceOf[stor0]
      require balanceOf[caller] >= balanceOf[caller]
      log Transfer(
            address from=0,
            address to=owner,
            uint256 value=caller)
  else:
      require call.value
      require call.value * ethPerToken / call.value == ethPerToken
      if bonusPct <= 0:
          require call.value * ethPerToken <= balanceOf[stor0]
          balanceOf[stor0] += -1 * call.value * ethPerToken
          require balanceOf[caller] + (call.value * ethPerToken) >= balanceOf[caller]
          balanceOf[caller] += call.value * ethPerToken
          log Transfer(
                address from=(call.value * ethPerToken),
                address to=owner,
                uint256 value=caller)
      else:
          if call.value < bonusMinEth:
              require call.value * ethPerToken <= balanceOf[stor0]
              balanceOf[stor0] += -1 * call.value * ethPerToken
              require balanceOf[caller] + (call.value * ethPerToken) >= balanceOf[caller]
              balanceOf[caller] += call.value * ethPerToken
              log Transfer(
                    address from=(call.value * ethPerToken),
                    address to=owner,
                    uint256 value=caller)
          else:
              if not call.value * ethPerToken / 100:
                  log Bonus(
                        address =0,
                        uint256 =caller)
                  require call.value * ethPerToken >= call.value * ethPerToken
                  require call.value * ethPerToken <= balanceOf[stor0]
                  balanceOf[stor0] += -1 * call.value * ethPerToken
                  require balanceOf[caller] + (call.value * ethPerToken) >= balanceOf[caller]
                  balanceOf[caller] += call.value * ethPerToken
                  log Transfer(
                        address from=(call.value * ethPerToken),
                        address to=owner,
                        uint256 value=caller)
              else:
                  require call.value * ethPerToken / 100
                  require call.value * ethPerToken / 100 * bonusPct / call.value * ethPerToken / 100 == bonusPct
                  log Bonus(
                        address =(call.value * ethPerToken / 100 * bonusPct),
                        uint256 =caller)
                  require (call.value * ethPerToken) + (call.value * ethPerToken / 100 * bonusPct) >= call.value * ethPerToken
                  require (call.value * ethPerToken) + (call.value * ethPerToken / 100 * bonusPct) <= balanceOf[stor0]
                  balanceOf[stor0] = balanceOf[stor0] - (call.value * ethPerToken) - (call.value * ethPerToken / 100 * bonusPct)
                  require balanceOf[caller] + (call.value * ethPerToken) + (call.value * ethPerToken / 100 * bonusPct) >= balanceOf[caller]
                  balanceOf[caller] = balanceOf[caller] + (call.value * ethPerToken) + (call.value * ethPerToken / 100 * bonusPct)
                  log Transfer(
                        address from=((call.value * ethPerToken) + (call.value * ethPerToken / 100 * bonusPct)),
                        address to=owner,
                        uint256 value=caller)


