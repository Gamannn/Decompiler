# Palkeoramix decompiler. 

const name = 'SuperToken'
const decimals = 18
const symbol = 'STK'

def storage:
  balanceOf is mapping of uint256 at storage 0
  totalSupply is uint256 at storage 1
  stor2 is uint256 at storage 2

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def mint(uint256 _mintAmount) payable: 
  require calldata.size - 4 >= 32
  require call.value >= stor2 * _mintAmount
  totalSupply += _mintAmount
  balanceOf[caller] += _mintAmount

def burn(uint256 _value): # not payable
  require calldata.size - 4 >= 32
  require balanceOf[caller] >= _value
  balanceOf[caller] -= _value
  totalSupply -= _value
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require balanceOf[caller] >= amount
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1


