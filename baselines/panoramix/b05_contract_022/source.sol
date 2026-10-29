# Palkeoramix decompiler. 

const decimals = 18

def storage:
  stor1 is address at storage 1
  balanceOf is mapping of uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  stor4 is mapping of uint8 at storage 4
  name is array of uint256 at storage 5
  symbol is array of uint256 at storage 6
  totalSupply is uint256 at storage 7
  totalDistributed is uint256 at storage 8
  totalRemaining is uint256 at storage 9
  value is uint256 at storage 10
  distributionFinished is uint8 at storage 11

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def value(): # not payable
  return value

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def distributionFinished(): # not payable
  return bool(distributionFinished)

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
  require caller == stor1
  if newOwner:
      stor1 = newOwner

def finishDistribution(): # not payable
  require caller == stor1
  require not distributionFinished
  distributionFinished = 1
  log DistrFinished()
  return 1

def withdraw(): # not payable
  require caller == stor1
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
  require caller == stor1
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] = balanceOf[caller] - _value
  require _value <= totalSupply
  totalSupply -= _value
  require _value <= totalDistributed
  totalDistributed -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)

def withdrawForeignTokens(address _tokenContract): # not payable
  require caller == stor1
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

def getTokens() payable: 
  require not distributionFinished
  require not stor4[caller]
  if value > totalRemaining:
      value = totalRemaining
      revert
  require not distributionFinished
  require value + totalDistributed >= totalDistributed
  totalDistributed += value
  require value <= totalRemaining
  totalRemaining -= value
  require value + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += value
  log Distr(
        address to=value,
        uint256 amount=caller)
  log Transfer(
        address from=value,
        address to=0,
        uint256 value=caller)
  if value > 0:
      stor4[caller] = 1
  if totalDistributed >= totalSupply:
      distributionFinished = 1
  if value / 100000:
      require value / 100000
      require 99999 * value / 100000 / value / 100000 == 99999
  value = 99999 * value / 100000

def _fallback(?) payable: # default function
  require not distributionFinished
  require not stor4[caller]
  if value > totalRemaining:
      value = totalRemaining
      revert
  require not distributionFinished
  require value + totalDistributed >= totalDistributed
  totalDistributed += value
  require value <= totalRemaining
  totalRemaining -= value
  require value + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += value
  log Distr(
        address to=value,
        uint256 amount=caller)
  log Transfer(
        address from=value,
        address to=0,
        uint256 value=caller)
  if value > 0:
      stor4[caller] = 1
  if totalDistributed >= totalSupply:
      distributionFinished = 1
  if value / 100000:
      require value / 100000
      require 99999 * value / 100000 / value / 100000 == 99999
  value = 99999 * value / 100000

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


