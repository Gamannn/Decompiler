# Palkeoramix decompiler. 

const name = 'ETHER Chip'
const decimals = 18
const symbol = 'ECH'

def storage:
  stor1 is address at storage 1
  balanceOf is mapping of uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  stor4 is mapping of uint8 at storage 4
  totalSupply is uint256 at storage 5
  tokenPerETH is uint256 at storage 6
  valueToGive is uint256 at storage 7
  totalDistributed is uint256 at storage 8
  totalRemaining is uint256 at storage 9
  distributionFinished is uint8 at storage 10

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def distributionFinished(): # not payable
  return bool(distributionFinished)

def valueToGive(): # not payable
  return valueToGive

def tokenPerETH(): # not payable
  return tokenPerETH

def totalRemaining(): # not payable
  return totalRemaining

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def totalDistributed(): # not payable
  return totalDistributed

def blacklist(address _param1): # not payable
  return bool(stor4[_param1])

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require stor1 == caller
  if newOwner:
      stor1 = newOwner

def finishDistribution(): # not payable
  require stor1 == caller
  require not distributionFinished
  distributionFinished = 1
  log DistrFinished()
  return 1

def withdraw(): # not payable
  require stor1 == caller
  call stor1 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def getTokenBalance(address tokenAddress, address who): # not payable
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args who
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def approve(address spender, uint256 amount): # not payable
  if amount:
      if allowance[caller][address(spender)]:
          return 0
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require stor1 == caller
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  require _value <= totalDistributed
  totalDistributed -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)

def burnFrom(uint256 _value, address _burner): # not payable
  require stor1 == caller
  require _value <= balanceOf[address(_burner)]
  require _value <= balanceOf[address(_burner)]
  balanceOf[address(_burner)] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  require _value <= totalDistributed
  totalDistributed -= _value
  log Burn(
        address from=_value,
        uint256 value=_burner)

def HP(): # not payable
  stor1 = caller
  require not distributionFinished
  require totalDistributed + 2500000000 * 10^18 >= totalDistributed
  totalDistributed += 2500000000 * 10^18
  require 2500000000 * 10^18 <= totalRemaining
  totalRemaining -= 2500000000 * 10^18
  require balanceOf[caller] + 2500000000 * 10^18 >= balanceOf[caller]
  balanceOf[caller] += 2500000000 * 10^18
  log Distr(
        address to=2500000000 * 10^18,
        uint256 amount=caller)
  log Transfer(
        address from=2500000000 * 10^18,
        address to=0,
        uint256 value=caller)

def withdrawAltcoinTokens(address _tokenContract): # not payable
  require stor1 == caller
  require ext_code.size(_tokenContract)
  call _tokenContract.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(_tokenContract)
  call _tokenContract.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args stor1, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size >= 68
  require recipient
  require amount <= balanceOf[caller]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size >= 100
  require recipient
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require amount + balanceOf[address(recipient)] >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def buyToken(address _investor, uint256 _invest): # not payable
  require not distributionFinished
  if not tokenPerETH:
      if _invest >= 10^16:
          if _invest >= 10^17:
      require 0 <= totalRemaining
      require not distributionFinished
      require totalDistributed >= totalDistributed
      require 0 <= totalRemaining
      require balanceOf[address(_investor)] >= balanceOf[address(_investor)]
      log Distr(
            address to=0,
            uint256 amount=_investor)
      log Transfer(
            address from=0,
            address to=0,
            uint256 value=_investor)
  else:
      require _invest * tokenPerETH / tokenPerETH == _invest
      if _invest < 10^16:
          require _invest * tokenPerETH / 10^18 >= _invest * tokenPerETH / 10^18
          require _invest * tokenPerETH / 10^18 <= totalRemaining
          require not distributionFinished
          require (_invest * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
          totalDistributed += _invest * tokenPerETH / 10^18
          require _invest * tokenPerETH / 10^18 <= totalRemaining
          totalRemaining -= _invest * tokenPerETH / 10^18
          require (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)] >= balanceOf[address(_investor)]
          balanceOf[address(_investor)] += _invest * tokenPerETH / 10^18
          log Distr(
                address to=(_invest * tokenPerETH / 10^18),
                uint256 amount=_investor)
          log Transfer(
                address from=(_invest * tokenPerETH / 10^18),
                address to=0,
                uint256 value=_investor)
      else:
          if _invest < 10^17:
              require (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) >= _invest * tokenPerETH / 10^18
              require (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
              require not distributionFinished
              require (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
              totalDistributed = (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed
              require (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
              totalRemaining = totalRemaining - (10 * _invest * tokenPerETH / 10^18 / 100) - (_invest * tokenPerETH / 10^18)
              require (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)] >= balanceOf[address(_investor)]
              balanceOf[address(_investor)] = (10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)]
              log Distr(
                    address to=((10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                    uint256 amount=_investor)
              log Transfer(
                    address from=((10 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                    address to=0,
                    uint256 value=_investor)
          else:
              if _invest >= 10^18:
                  require (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) >= _invest * tokenPerETH / 10^18
                  require (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
                  require not distributionFinished
                  require (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
                  totalDistributed = (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed
                  require (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
                  totalRemaining = totalRemaining - (30 * _invest * tokenPerETH / 10^18 / 100) - (_invest * tokenPerETH / 10^18)
                  require (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)] >= balanceOf[address(_investor)]
                  balanceOf[address(_investor)] = (30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)]
                  log Distr(
                        address to=((30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                        uint256 amount=_investor)
                  log Transfer(
                        address from=((30 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                        address to=0,
                        uint256 value=_investor)
              else:
                  require (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) >= _invest * tokenPerETH / 10^18
                  require (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
                  require not distributionFinished
                  require (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
                  totalDistributed = (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + totalDistributed
                  require (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) <= totalRemaining
                  totalRemaining = totalRemaining - (20 * _invest * tokenPerETH / 10^18 / 100) - (_invest * tokenPerETH / 10^18)
                  require (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)] >= balanceOf[address(_investor)]
                  balanceOf[address(_investor)] = (20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18) + balanceOf[address(_investor)]
                  log Distr(
                        address to=((20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                        uint256 amount=_investor)
                  log Transfer(
                        address from=((20 * _invest * tokenPerETH / 10^18 / 100) + (_invest * tokenPerETH / 10^18)),
                        address to=0,
                        uint256 value=_investor)

def _fallback(?) payable: # default function
  if not call.value:
      require valueToGive <= totalRemaining
      require not stor4[caller]
      require not distributionFinished
      require valueToGive + totalDistributed >= totalDistributed
      totalDistributed += valueToGive
      require valueToGive <= totalRemaining
      totalRemaining -= valueToGive
      require valueToGive + balanceOf[caller] >= balanceOf[caller]
      balanceOf[caller] += valueToGive
      log Distr(
            address to=valueToGive,
            uint256 amount=caller)
      log Transfer(
            address from=valueToGive,
            address to=0,
            uint256 value=caller)
      stor4[caller] = 1
      if not valueToGive / 10^6:
          valueToGive = 0
      else:
          require 999999 * valueToGive / 10^6 / valueToGive / 10^6 == 999999
          valueToGive = 999999 * valueToGive / 10^6
  if call.value > 0:
      require not distributionFinished
      if not tokenPerETH:
          if call.value >= 10^16:
              if call.value >= 10^17:
          require 0 <= totalRemaining
          require not distributionFinished
          require totalDistributed >= totalDistributed
          require 0 <= totalRemaining
          require balanceOf[caller] >= balanceOf[caller]
          log Distr(
                address to=0,
                uint256 amount=caller)
          log Transfer(
                address from=0,
                address to=0,
                uint256 value=caller)
      else:
          require call.value * tokenPerETH / tokenPerETH == call.value
          if call.value < 10^16:
              require call.value * tokenPerETH / 10^18 >= call.value * tokenPerETH / 10^18
              require call.value * tokenPerETH / 10^18 <= totalRemaining
              require not distributionFinished
              require (call.value * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
              totalDistributed += call.value * tokenPerETH / 10^18
              require call.value * tokenPerETH / 10^18 <= totalRemaining
              totalRemaining -= call.value * tokenPerETH / 10^18
              require (call.value * tokenPerETH / 10^18) + balanceOf[caller] >= balanceOf[caller]
              balanceOf[caller] += call.value * tokenPerETH / 10^18
              log Distr(
                    address to=(call.value * tokenPerETH / 10^18),
                    uint256 amount=caller)
              log Transfer(
                    address from=(call.value * tokenPerETH / 10^18),
                    address to=0,
                    uint256 value=caller)
          else:
              if call.value < 10^17:
                  require (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) >= call.value * tokenPerETH / 10^18
                  require (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                  require not distributionFinished
                  require (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
                  totalDistributed = (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed
                  require (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                  totalRemaining = totalRemaining - (10 * call.value * tokenPerETH / 10^18 / 100) - (call.value * tokenPerETH / 10^18)
                  require (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller] >= balanceOf[caller]
                  balanceOf[caller] = (10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller]
                  log Distr(
                        address to=((10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                        uint256 amount=caller)
                  log Transfer(
                        address from=((10 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                        address to=0,
                        uint256 value=caller)
              else:
                  if call.value >= 10^18:
                      require (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) >= call.value * tokenPerETH / 10^18
                      require (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                      require not distributionFinished
                      require (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
                      totalDistributed = (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed
                      require (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                      totalRemaining = totalRemaining - (30 * call.value * tokenPerETH / 10^18 / 100) - (call.value * tokenPerETH / 10^18)
                      require (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller] >= balanceOf[caller]
                      balanceOf[caller] = (30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller]
                      log Distr(
                            address to=((30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                            uint256 amount=caller)
                      log Transfer(
                            address from=((30 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                            address to=0,
                            uint256 value=caller)
                  else:
                      require (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) >= call.value * tokenPerETH / 10^18
                      require (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                      require not distributionFinished
                      require (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed >= totalDistributed
                      totalDistributed = (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + totalDistributed
                      require (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) <= totalRemaining
                      totalRemaining = totalRemaining - (20 * call.value * tokenPerETH / 10^18 / 100) - (call.value * tokenPerETH / 10^18)
                      require (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller] >= balanceOf[caller]
                      balanceOf[caller] = (20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18) + balanceOf[caller]
                      log Distr(
                            address to=((20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                            uint256 amount=caller)
                      log Transfer(
                            address from=((20 * call.value * tokenPerETH / 10^18 / 100) + (call.value * tokenPerETH / 10^18)),
                            address to=0,
                            uint256 value=caller)


