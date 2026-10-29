# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  newOwner is address at storage 1
  symbol is array of uint256 at storage 2
  name is array of uint256 at storage 3
  decimals is uint8 at storage 4
  amount_eth is uint256 at storage 5
  token_price is uint8 at storage 6
  stor7 is uint256 at storage 7
  balanceOf is mapping of uint256 at storage 8
  allowance is mapping of uint256 at storage 9

def name(): # not payable
  return name[0 len name.length]

def decimals(): # not payable
  return decimals

def amount_eth(): # not payable
  return amount_eth

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def token_price(): # not payable
  return token_price

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def newOwner(): # not payable
  return newOwner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require caller == owner
  newOwner = newOwner

def totalSupply(): # not payable
  require balanceOf[0] <= stor7
  return (stor7 - balanceOf[0])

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

def _fallback(?) payable: # default function
  require 0 < call.value
  require call.value * token_price < balanceOf[this.address]
  amount_eth += call.value
  balanceOf[this.address] += -1 * call.value * token_price
  balanceOf[caller] += call.value * token_price
  log Transfer(
        address from=(call.value * token_price),
        address to=this.address,
        uint256 value=caller)

def transfer(address recipient, uint256 amount): # not payable
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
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
      args caller, _value, this.address, Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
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


