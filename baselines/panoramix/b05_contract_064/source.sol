# Palkeoramix decompiler. 

const name = 'SOFIN'
const decimals = 18
const token_creation_cap = (125000 * 10^18 * 3600)
const symbol = 'SOFIN'

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  multiSigWalletAddress is address at storage 3
  active is uint8 at storage 4 offset 160
  stor4 is uint128 at storage 4 offset 160
  owner is address at storage 4
  oneTokenInWei is uint256 at storage 5

def active(): # not payable
  return bool(active)

def totalSupply(): # not payable
  return totalSupply

def multiSigWallet(): # not payable
  return multiSigWalletAddress

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def oneTokenInWei(): # not payable
  return oneTokenInWei

def owner(): # not payable
  return owner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def finalize(): # not payable
  require owner == caller
  stor4 = 0
  log MintFinished()

def setTokenPriceInWei(uint256 _oneTokenInWei): # not payable
  require owner == caller
  oneTokenInWei = _oneTokenInWei

def withdraw(): # not payable
  require owner == caller
  call multiSigWalletAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require _value > 0
  require _value <= balanceOf[caller]
  balanceOf[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)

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
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def mintTokens(address _to, uint256 _amount): # not payable
  require owner == caller
  if _amount:
      require _amount
      require 10^18 * _amount / _amount == 10^18
  require totalSupply + (10^18 * _amount) >= totalSupply
  require 125000 * 10^18 * 3600 >= totalSupply + (10^18 * _amount)
  balanceOf[address(_to)] += 10^18 * _amount
  totalSupply += 10^18 * _amount
  log Mint(
        address to=(10^18 * _amount),
        uint256 amount=_to)
  log Transfer(
        address from=(10^18 * _amount),
        address to=0,
        uint256 value=_to)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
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
  require active
  require call.value > 0
  if call.value:
      require call.value
      require 10^18 * call.value / call.value == 10^18
  require oneTokenInWei
  require totalSupply + (10^18 * call.value / oneTokenInWei) >= totalSupply
  require 125000 * 10^18 * 3600 >= totalSupply + (10^18 * call.value / oneTokenInWei)
  balanceOf[caller] += 10^18 * call.value / oneTokenInWei
  totalSupply += 10^18 * call.value / oneTokenInWei
  log Mint(
        address to=(10^18 * call.value / oneTokenInWei),
        uint256 amount=caller)
  log Transfer(
        address from=(10^18 * call.value / oneTokenInWei),
        address to=0,
        uint256 value=caller)
  log TokenPurchase(
        address purchaser=call.value,
        address beneficiary=10^18 * call.value / oneTokenInWei,
        uint256 value=caller,
        uint256 amount=caller)


