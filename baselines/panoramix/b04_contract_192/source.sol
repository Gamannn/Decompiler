# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  decimals is uint8 at storage 3
  stor4 is uint256 at storage 4
  isAllowedToPurchase is uint8 at storage 5
  stor6 is uint256 at storage 6
  balanceOf is mapping of uint256 at storage 7

def isAllowedToPurchase(): # not payable
  return bool(isAllowedToPurchase)

def name(): # not payable
  return name[0 len name.length]

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[account]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def getBalance(address _address): # not payable
  return balanceOf[address(_address)]

#
#  Regular functions
#

def enablePurchasing(): # not payable
  require caller == stor0
  isAllowedToPurchase = 1

def disablePurchasing(): # not payable
  require caller == stor0
  isAllowedToPurchase = 0

def transferOwnership(address newOwner): # not payable
  require caller == stor0
  stor0 = newOwner

def setMinTokensRequiredForMessage(uint256 _newValue): # not payable
  require caller == stor0
  stor6 = _newValue

def setSymbol(string _symbol): # not payable
  require caller == stor0
  symbol[] = Array(len=_symbol.length, data=_symbol[all])

def sendFundsTo(address _to, uint256 _amount): # not payable
  require caller == stor0
  call _to with:
     value _amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def setMessage(string message): # not payable
  require balanceOf[caller] >= stor6
  log MessageAdded(
        address from=Array(len=message.length, data=message[all]),
        string message=balanceOf[caller],
        uint256 contributed=caller)

def _fallback(?) payable: # default function
  require isAllowedToPurchase
  require stor4
  balanceOf[caller] += call.value / stor4
  log Transfer(
        address from=10,
        address to=this.address,
        uint256 value=caller)

def transfer(address recipient, uint256 amount): # not payable
  if not amount:
      return 0
  if balanceOf[caller] < amount:
      return 0
  if balanceOf[address(recipient)] + amount < balanceOf[address(recipient)]:
      return 0
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1


