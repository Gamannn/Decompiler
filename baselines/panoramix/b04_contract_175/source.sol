# Palkeoramix decompiler. 

const INITIAL_SUPPLY = 20000 * 10^18
const MAX_SUPPLY = 20000000000 * 10^18

def storage:
  balanceOf is mapping of uint256 at storage 0
  allowance is mapping of uint256 at storage 1
  totalSupply is uint256 at storage 2
  name is array of uint256 at storage 3
  symbol is array of uint256 at storage 4
  decimals is uint8 at storage 5
  owner is address at storage 5 offset 8

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'CIPX: Not the owner'
  if newOwner:
      owner = newOwner

def withdrawETH(address to, uint256 amountOut): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'CIPX: Not the owner'
  if eth.balance(this.address) < amountOut:
      revert with 0, 'CIPX: Amount not enough'
  if not to:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x73434950583a207472616e7366657220746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  call to with:
     value amountOut wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  36,
                  0x7345524332303a20617070726f76652066726f6d20746865207a65726f20616464726573,
                  mem[200 len 28]
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x7345524332303a20617070726f766520746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def mintNew(uint256 numberOfTokens): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'CIPX: Not the owner'
  if totalSupply + numberOfTokens < totalSupply:
      revert with 0, 'SafeMath: addition overflow'
  if 20000000000 * 10^18 < totalSupply + numberOfTokens:
      revert with 0, 'CIPX: Can't have more token'
  if not caller:
      revert with 0, 'ERC20: mint to the zero address'
  if totalSupply + numberOfTokens < totalSupply:
      revert with 0, 'SafeMath: addition overflow'
  totalSupply += numberOfTokens
  if balanceOf[caller] + numberOfTokens < balanceOf[caller]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[caller] += numberOfTokens
  log Transfer(
        address from=numberOfTokens,
        address to=0,
        uint256 value=caller)

def decreaseAllowance(address spender, uint256 subtractedValue): # not payable
  require calldata.size - 4 >= 64
  if subtractedValue > allowance[caller][address(spender)]:
      revert with 0, 'SafeMath: subtraction overflow'
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  36,
                  0x7345524332303a20617070726f76652066726f6d20746865207a65726f20616464726573,
                  mem[200 len 28]
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x7345524332303a20617070726f766520746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  allowance[caller][address(spender)] -= subtractedValue
  log Approval(
        address owner=(allowance[caller][address(spender)] - subtractedValue),
        address spender=caller,
        uint256 value=spender)
  return 1

def increaseAllowance(address spender, uint256 addedValue): # not payable
  require calldata.size - 4 >= 64
  if allowance[caller][address(spender)] + addedValue < allowance[caller][address(spender)]:
      revert with 0, 'SafeMath: addition overflow'
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  36,
                  0x7345524332303a20617070726f76652066726f6d20746865207a65726f20616464726573,
                  mem[200 len 28]
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x7345524332303a20617070726f766520746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  allowance[caller][address(spender)] += addedValue
  log Approval(
        address owner=(allowance[caller][address(spender)] + addedValue),
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x7345524332303a207472616e736665722066726f6d20746865207a65726f20616464726573,
                  mem[201 len 27]
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  35,
                  0xfe45524332303a207472616e7366657220746f20746865207a65726f20616464726573,
                  mem[199 len 29]
  if amount > balanceOf[caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[caller] -= amount
  if balanceOf[address(recipient)] + amount < balanceOf[address(recipient)]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def withdrawToken(address token, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if owner != caller:
      revert with 0, 'CIPX: Not the owner'
  if balanceOf[address(this.address)] < amount:
      revert with 0, 'CIPX: Amount not enough'
  if not token:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x73434950583a207472616e7366657220746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  if not this.address:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x7345524332303a207472616e736665722066726f6d20746865207a65726f20616464726573,
                  mem[201 len 27]
  if not token:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  35,
                  0xfe45524332303a207472616e7366657220746f20746865207a65726f20616464726573,
                  mem[199 len 29]
  if amount > balanceOf[address(this.address)]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[address(this.address)] -= amount
  if balanceOf[address(token)] + amount < balanceOf[address(token)]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(token)] += amount
  log Transfer(
        address from=amount,
        address to=this.address,
        uint256 value=token)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  if not sender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  37,
                  0x7345524332303a207472616e736665722066726f6d20746865207a65726f20616464726573,
                  mem[201 len 27]
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  35,
                  0xfe45524332303a207472616e7366657220746f20746865207a65726f20616464726573,
                  mem[199 len 29]
  if amount > balanceOf[address(sender)]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[address(sender)] -= amount
  if balanceOf[address(recipient)] + amount < balanceOf[address(recipient)]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  if amount > allowance[address(sender)][caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  if not sender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  36,
                  0x7345524332303a20617070726f76652066726f6d20746865207a65726f20616464726573,
                  mem[200 len 28]
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x7345524332303a20617070726f766520746f20746865207a65726f20616464726573,
                  mem[198 len 30]
  allowance[address(sender)][caller] -= amount
  log Approval(
        address owner=(allowance[address(sender)][caller] - amount),
        address spender=sender,
        uint256 value=caller)
  return 1


