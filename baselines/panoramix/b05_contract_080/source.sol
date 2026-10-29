# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  stor3 is uint256 at storage 3 offset 1
  totalSupply is uint256 at storage 3
  balanceOf is mapping of uint256 at storage 4
  allowance is mapping of uint256 at storage 5
  owner is address at storage 6
  earnedEthWei is uint256 at storage 7
  soldShitWei is uint256 at storage 8
  nextRoundReserve is uint256 at storage 9
  bank1Address is address at storage 10
  bank2Address is address at storage 11
  bank1Val is uint256 at storage 12
  bank2Val is uint256 at storage 13
  bankValReserve is uint256 at storage 14
  icoState is uint8 at storage 15

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def bankValReserve(): # not payable
  return bankValReserve

def bank1Val(): # not payable
  return bank1Val

def icoState(): # not payable
  require icoState <= 2
  return icoState

def soldShitWei(): # not payable
  return soldShitWei

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def earnedEthWei(): # not payable
  return earnedEthWei

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def nextRoundReserve(): # not payable
  return nextRoundReserve

def bank2(): # not payable
  return bank2Address

def bank1(): # not payable
  return bank1Address

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def bank2Val(): # not payable
  return bank2Val

#
#  Regular functions
#

def stopIco(): # not payable
  require caller == owner
  icoState = 2

def startIco(): # not payable
  require caller == owner
  icoState = 1

def setBank(address _bank1, address _bank2): # not payable
  require caller == owner
  require not bank1Address
  require not bank2Address
  require _bank1
  require _bank2
  bank1Address = _bank1
  bank2Address = _bank2
  balanceOf[address(_bank1)] = 25627 * 10^18
  balanceOf[stor11] = 25627 * 10^18

def approve(address spender, uint256 amount): # not payable
  if amount:
      require not allowance[caller][address(spender)]
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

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

def increaseApproval(address _spender, uint256 _addedValue): # not payable
  require _addedValue + allowance[caller][address(_spender)] >= allowance[caller][address(_spender)]
  allowance[caller][address(_spender)] += _addedValue
  log Approval(
        address owner=(_addedValue + allowance[caller][address(_spender)]),
        address spender=caller,
        uint256 value=_spender)
  return 1

def _fallback(?) payable: # default function
  require icoState <= 2
  require icoState == 1
  require soldShitWei < stor3
  balanceOf[caller] += call.value
  soldShitWei += call.value
  log Transfer(
        address from=call.value,
        address to=caller,
        uint256 value=0)
  earnedEthWei += call.value
  bank1Val += call.value + bankValReserve / 2
  bank2Val += call.value + bankValReserve / 2
  bankValReserve = call.value + bankValReserve - Mask(255, 1, call.value + bankValReserve)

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

def withdrawEther(): # not payable
  if caller == bank1Address:
      call bank1Address with:
         value bank1Val wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      bank1Val = 0
  else:
      require caller == bank2Address
      if caller == bank1Address:
          call bank1Address with:
             value bank1Val wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          bank1Val = 0
  if caller == bank2Address:
      call bank2Address with:
         value bank2Val wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      bank2Val = 0

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


