# Palkeoramix decompiler. 

def storage:
  totalSupply is uint256 at storage 0
  targerAddress is address at storage 1
  balanceOf is mapping of uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  name is array of uint256 at storage 4
  decimals is uint8 at storage 5
  symbol is array of uint256 at storage 6
  version is array of uint256 at storage 7

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def version(): # not payable
  return version[0 len version.length]

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def targer(): # not payable
  return targerAddress

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  require call.value >= 10^14
  balanceOf[caller] = 1000

def withdrawEther(uint256 amount): # not payable
  require caller == targerAddress
  call targerAddress with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require balanceOf[address(sender)] >= amount
  require allowance[address(sender)][caller] >= amount
  balanceOf[address(recipient)] += amount
  balanceOf[address(sender)] -= amount
  if allowance[address(sender)][caller] < -1:
      allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


