# Palkeoramix decompiler. 
#
#  I failed with these: 
#  - createToken(uint256 _initialAmount, string _name, uint8 _decimals, string _symbol)
#  All the rest is below.
#

def storage:
  owner is address at storage 0
  nsysAddress is address at storage 1
  walletAddress is address at storage 2

def nsys(): # not payable
  return nsysAddress

def wallet(): # not payable
  return walletAddress

def owner(): # not payable
  return owner

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setNameSys(address l): # not payable
  require caller == owner
  nsysAddress = l

def setOwner(address _newOwner): # not payable
  require caller == owner
  owner = _newOwner

def setWallet(address _wallet): # not payable
  require caller == owner
  walletAddress = _wallet


