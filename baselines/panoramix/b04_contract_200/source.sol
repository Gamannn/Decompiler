# Palkeoramix decompiler. 

const name = 'empowr orange'
const decimals = 18
const symbol = 'EMPRO'

def storage:
  isTradeable is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  stor0 is address at storage 0
  totalSupply is uint256 at storage 1
  balanceOf is mapping of uint256 at storage 2
  allowance is mapping of uint256 at storage 3
  stor4 is mapping of uint8 at storage 4

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def IsTradeable(): # not payable
  return bool(isTradeable)

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def Terminate(): # not payable
  require address(stor0.field_0) == caller
  selfdestruct(address(stor0.field_0))

def IsOwner(address addr): # not payable
  return (address(stor0.field_0) == addr)

def _fallback(?) payable: # default function
  log ReceivedEth(
        address _from=call.value,
        uint256 _value=caller)

def SetTradeable(bool t): # not payable
  require address(stor0.field_0) == caller
  Mask(96, 0, stor0.field_160) = Mask(96, 0, t)

def LockAccount(address toLock): # not payable
  require address(stor0.field_0) == caller
  stor4[address(toLock)] = 1

def TransferOwner(address newOwner): # not payable
  require address(stor0.field_0) == caller
  address(stor0.field_0) = newOwner

def UnlockAccount(address toUnlock): # not payable
  require address(stor0.field_0) == caller
  stor4[address(toUnlock)] = 0

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def DestroyToken(uint256 amt): # not payable
  require address(stor0.field_0) == caller
  require balanceOf[address(this.address)] >= amt
  totalSupply -= amt
  balanceOf[address(this.address)] -= amt
  log Transfer(
        address from=amt,
        address to=this.address,
        uint256 value=0)

def MintToken(uint256 amt): # not payable
  require address(stor0.field_0) == caller
  require balanceOf[address(this.address)] + amt >= balanceOf[address(this.address)]
  totalSupply += amt
  balanceOf[address(this.address)] += amt
  log Transfer(
        address from=amt,
        address to=0,
        uint256 value=this.address)

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require _addedValue + allowance[caller][address(_spender)] >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=(_addedValue + allowance[caller][address(_spender)]),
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
  require not stor4[caller]
  require isTradeable
  if balanceOf[caller] < amount:
      return 0
  if balanceOf[address(recipient)] + amount <= balanceOf[address(recipient)]:
      return 0
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  return 1

def BuyToken(address _buyer, uint256 _value, string note): # not payable
  require address(stor0.field_0) == caller
  require balanceOf[address(this.address)] >= _value
  require balanceOf[address(_buyer)] + _value > balanceOf[address(_buyer)]
  log SoldToken(
        address _buyer=address(_buyer),
        uint256 _value=_value,
        string note=Array(len=note.length, data=note[all]))
  balanceOf[address(this.address)] -= _value
  balanceOf[_buyer] += _value
  log Transfer(
        address from=_value,
        address to=this.address,
        uint256 value=_buyer)

def FoundationTransfer(address _to, uint256 amtEth, uint256 amtToken): # not payable
  require address(stor0.field_0) == caller
  require eth.balance(this.address) >= amtEth
  require balanceOf[address(this.address)] >= amtToken
  if amtEth > 0:
      call _to with:
         value amtEth wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log TransferredEth(
            address _to=amtEth,
            uint256 _value=_to)
  if amtToken > 0:
      require balanceOf[address(_to)] + amtToken > balanceOf[address(_to)]
      balanceOf[address(this.address)] -= amtToken
      balanceOf[_to] += amtToken
      log Transfer(
            address from=amtToken,
            address to=this.address,
            uint256 value=_to)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require not stor4[caller]
  require not stor4[address(sender)]
  require not stor4[address(recipient)]
  require isTradeable
  if balanceOf[address(sender)] < amount:
      return 0
  if allowance[address(sender)][caller] < amount:
      return 0
  if balanceOf[address(recipient)] + amount <= balanceOf[address(recipient)]:
      return 0
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  balanceOf[address(recipient)] += amount
  return 1


