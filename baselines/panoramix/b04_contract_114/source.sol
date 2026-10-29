# Palkeoramix decompiler. 

const rate = block.number

def storage:
  stor0 is address at storage 0
  stor1 is address at storage 1
  totalSupply is uint256 at storage 2
  symbol is array of uint256 at storage 3
  name is array of uint256 at storage 4
  decimals is uint8 at storage 5
  balanceOf is mapping of uint256 at storage 6
  allowance is mapping of uint256 at storage 7

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def acceptOwnership(): # not payable
  if caller == stor1:
      stor0 = stor1

def changeOwner(address _newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == stor0
  stor1 = _newOwner

def _fallback(?) payable: # default function
  if call.value:
      require block.number
      totalSupply += call.value / block.number
      balanceOf[caller] += call.value / block.number

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require amount <= balanceOf[caller]
  require amount > 0
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def sell(uint256 amount): # not payable
  require calldata.size - 4 >= 32
  require amount > 0
  require amount <= balanceOf[caller]
  require amount * block.number <= eth.balance(this.address)
  balanceOf[caller] -= amount
  totalSupply -= amount
  call caller with:
     value (amount * block.number) - (amount * block.number / 100) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  call stor0 with:
     value amount * block.number / 100 wei
       gas 2300 * is_zero(value) wei
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require amount <= balanceOf[address(sender)]
  require amount <= allowance[address(sender)][caller]
  require amount > 0
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


