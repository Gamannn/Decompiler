# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint256 at storage 2
  _totalSupply is uint256 at storage 3
  tokens is uint256 at storage 4
  oneEth is uint256 at storage 5
  icoEndDate is uint256 at storage 6
  stopped is uint8 at storage 7 offset 160
  stor7 is uint128 at storage 7 offset 160
  owner is address at storage 7
  ethFundMainAddress is address at storage 8
  balanceOf is mapping of uint256 at storage 9
  allowance is mapping of uint256 at storage 10

def name(): # not payable
  return name[0 len name.length]

def oneEth(): # not payable
  return oneEth

def totalSupply(): # not payable
  return _totalSupply

def icoEndDate(): # not payable
  return icoEndDate

def decimals(): # not payable
  return decimals

def _totalSupply(): # not payable
  return _totalSupply

def ethFundMain(): # not payable
  return ethFundMainAddress

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def stopped(): # not payable
  return bool(stopped)

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def tokens(): # not payable
  return tokens

def allowance(address owner, address spender): # not payable
  require owner
  require spender
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def PauseICO(): # not payable
  require caller == owner
  Mask(96, 0, stor7.field_160) = 1

def ResumeICO(): # not payable
  require caller == owner
  Mask(96, 0, stor7.field_160) = 0

def drain(): # not payable
  require caller == owner
  call ethFundMainAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  require spender
  tokens = amount * 10^decimals
  allowance[caller][address(spender)] = tokens
  log Approval(
        address owner=tokens,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require recipient != owner
  tokens = amount * 10^decimals
  balanceOf[address(recipient)] += tokens
  balanceOf[address(stor7.field_0)] -= tokens
  log Transfer(
        address from=tokens,
        address to=owner,
        uint256 value=recipient)
  return 0

def _fallback(?) payable: # default function
  require owner != caller
  require call.value >= 2 * 10^16
  require block.timestamp <= icoEndDate
  require not stopped
  require 10^decimals
  tokens = call.value / 10^decimals * oneEth
  balanceOf[caller] += tokens
  balanceOf[address(stor7.field_0)] -= tokens
  log Transfer(
        address from=tokens,
        address to=owner,
        uint256 value=caller)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require recipient
  tokens = amount * 10^decimals
  require balanceOf[address(sender)] >= tokens
  require allowance[address(sender)][caller] >= tokens
  require tokens >= 0
  balanceOf[address(sender)] -= tokens
  allowance[address(sender)][caller] -= tokens
  balanceOf[address(recipient)] += tokens
  log Transfer(
        address from=tokens,
        address to=sender,
        uint256 value=recipient)
  return 1


