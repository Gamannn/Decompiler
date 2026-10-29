# Palkeoramix decompiler. 

const name = 'One Metric That Matters'
const decimals = 18
const symbol = 'OMTM'
const INITIAL_SUPPLY = 500000000 * 10^18
const FREE_SUPPLY = 350000000 * 10^18

def storage:
  balanceOf is mapping of uint256 at storage 0
  totalSupply is uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  owner is address at storage 3
  stor4 is mapping of uint8 at storage 4
  stor5 is uint256 at storage 5

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def safeWithdrawal(): # not payable
  require caller == owner
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require _value <= balanceOf[caller]
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  log Transfer(
        address from=_value,
        address to=caller,
        uint256 value=0)

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require allowance[caller][address(_spender)] + _addedValue >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def decreaseApproval(address _spender, uint256 _subtractedValue): # not payable
  if _subtractedValue <= allowance[caller][address(_spender)]:
      allowance[caller][address(_spender)] -= _subtractedValue
  else:
      allowance[caller][address(_spender)] = 0
  log Approval(
        address owner=allowance[caller][address(_spender)],
        address spender=caller,
        uint256 value=_spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  if not stor4[caller]:
      stor4[caller] = 1
      require balanceOf[address(this.address)] >= 3500 * 10^18
      require balanceOf[caller] + 3500 * 10^18 > balanceOf[caller]
      require 3500 * 10^18 <= balanceOf[address(this.address)]
      balanceOf[address(this.address)] -= 3500 * 10^18
      require balanceOf[caller] + 3500 * 10^18 >= balanceOf[caller]
      balanceOf[caller] += 3500 * 10^18
      log Transfer(
            address from=3500 * 10^18,
            address to=this.address,
            uint256 value=caller)
  if block.timestamp - stor5 > 720 * 24 * 3600:
      if balanceOf[address(this.address)] > 0:
          require balanceOf[address(this.address)] <= totalSupply
          totalSupply -= balanceOf[address(this.address)]
          balanceOf[address(this.address)] = 0


