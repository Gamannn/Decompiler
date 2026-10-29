# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  totalSupply is uint256 at storage 3
  minInvestment is uint256 at storage 4
  loanSize is uint256 at storage 5
  withdrawalSize is uint256 at storage 6
  rate is uint256 at storage 7
  totalInvested is uint256 at storage 8
  loanerAddress is address at storage 9
  name is array of uint256 at storage 10
  symbol is array of uint256 at storage 11
  decimals is uint8 at storage 12

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def rate(): # not payable
  return rate

def decimals(): # not payable
  return decimals

def totalInvested(): # not payable
  return totalInvested

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def loaner(): # not payable
  return loanerAddress

def withdrawalSize(): # not payable
  return withdrawalSize

def minInvestment(): # not payable
  return minInvestment

def loanSize(): # not payable
  return loanSize

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def getLoanSize(): # not payable
  return loanSize

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def isOwner(): # not payable
  return (caller == owner)

def returnDebt() payable: 
  withdrawalSize += call.value
  log DebtReturned(
        address addr=call.value,
        uint256 amount=caller)

def setLoaner(address _newLoaner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'Ownable: caller is not the owner'
  loanerAddress = _newLoaner

def renounceOwnership(): # not payable
  if owner != caller:
      revert with 0, 'Ownable: caller is not the owner'
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=0)
  owner = 0

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0, 'Ownable: caller is not the owner'
  if not newOwner:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Ownable: new owner is the zero address'
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve from the zero address'
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve to the zero address'
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def loan(uint256 amount): # not payable
  require calldata.size - 4 >= 32
  if loanerAddress != caller:
      revert with 0, '', mem[164]
  if amount > loanSize:
      revert with 0, '', mem[164]
  call loanerAddress with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if amount > loanSize:
      revert with 0, 'SafeMath: subtraction overflow'
  loanSize -= amount
  log Loan(
        address _receive=amount,
        uint256 _value=loanerAddress)

def decreaseAllowance(address spender, uint256 subtractedValue): # not payable
  require calldata.size - 4 >= 64
  if subtractedValue > allowance[caller][address(spender)]:
      revert with 0, 'SafeMath: subtraction overflow'
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve from the zero address'
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve to the zero address'
  allowance[caller][address(spender)] = allowance[caller][address(spender)] - subtractedValue
  log Approval(
        address owner=(allowance[caller][address(spender)] - subtractedValue),
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: transfer from the zero address'
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: transfer to the zero address'
  if amount > balanceOf[caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[caller] -= amount
  if amount + balanceOf[recipient] < balanceOf[recipient]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def increaseAllowance(address spender, uint256 addedValue): # not payable
  require calldata.size - 4 >= 64
  if addedValue + allowance[caller][address(spender)] < allowance[caller][address(spender)]:
      revert with 0, 'SafeMath: addition overflow'
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve from the zero address'
  if not spender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve to the zero address'
  allowance[caller][address(spender)] = addedValue + allowance[caller][address(spender)]
  log Approval(
        address owner=(addedValue + allowance[caller][address(spender)]),
        address spender=caller,
        uint256 value=spender)
  return 1

def buyTokens() payable: 
  if call.value <= minInvestment:
      revert with 0, '', mem[164]
  if not call.value:
      if not caller:
          revert with 0, 'ERC20: mint to the zero address'
      if totalSupply < totalSupply:
          revert with 0, 'SafeMath: addition overflow'
      if balanceOf[caller] < balanceOf[caller]:
          revert with 0, 'SafeMath: addition overflow'
      log Transfer(
            address from=0,
            address to=0,
            uint256 value=caller)
  else:
      if rate * call.value / call.value != rate:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'SafeMath: multiplication overflow'
      if not caller:
          revert with 0, 'ERC20: mint to the zero address'
      if (rate * call.value) + totalSupply < totalSupply:
          revert with 0, 'SafeMath: addition overflow'
      totalSupply += rate * call.value
      if (rate * call.value) + balanceOf[caller] < balanceOf[caller]:
          revert with 0, 'SafeMath: addition overflow'
      balanceOf[caller] += rate * call.value
      log Transfer(
            address from=(rate * call.value),
            address to=0,
            uint256 value=caller)
  if call.value + loanSize < loanSize:
      revert with 0, 'SafeMath: addition overflow'
  loanSize += call.value
  if call.value + totalInvested < totalInvested:
      revert with 0, 'SafeMath: addition overflow'
  totalInvested += call.value

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  if not sender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: transfer from the zero address'
  if not recipient:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: transfer to the zero address'
  if amount > balanceOf[address(sender)]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[address(sender)] -= amount
  if amount + balanceOf[recipient] < balanceOf[recipient]:
      revert with 0, 'SafeMath: addition overflow'
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  if amount > allowance[address(sender)][caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  if not sender:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve from the zero address'
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: approve to the zero address'
  allowance[address(sender)][caller] = allowance[address(sender)][caller] - amount
  log Approval(
        address owner=(allowance[address(sender)][caller] - amount),
        address spender=sender,
        uint256 value=caller)
  return 1

def withdraw(uint256 amount): # not payable
  require calldata.size - 4 >= 32
  if rate <= 0:
      revert with 0, 'SafeMath: division by zero'
  require rate
  if not amount / rate:
      if 0 > withdrawalSize:
          revert with 0, '', mem[164]
      if balanceOf[caller] < amount:
          revert with 0, '', mem[164]
      call caller with:
           gas 2300 wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if 0 > withdrawalSize:
          revert with 0, 'SafeMath: subtraction overflow'
  else:
      if 2 * amount / rate / amount / rate != 2:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'SafeMath: multiplication overflow'
      if 2 * amount / rate > withdrawalSize:
          revert with 0, '', mem[164]
      if balanceOf[caller] < amount:
          revert with 0, '', mem[164]
      call caller with:
         value 2 * amount / rate wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if 2 * amount / rate > withdrawalSize:
          revert with 0, 'SafeMath: subtraction overflow'
      withdrawalSize -= 2 * amount / rate
  if not caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'ERC20: burn from the zero address'
  require amount <= balanceOf[caller]
  if amount > totalSupply:
      revert with 0, 'SafeMath: subtraction overflow'
  totalSupply -= amount
  if amount > balanceOf[caller]:
      revert with 0, 'SafeMath: subtraction overflow'
  balanceOf[caller] -= amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=0)
  log TokenWithdrawn(
        address recipient=amount,
        uint256 tokenAmount=caller)


