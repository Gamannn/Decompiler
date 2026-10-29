# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  totalSupply is uint256 at storage 3
  balanceOf is mapping of uint256 at storage 4
  allowance is mapping of uint256 at storage 5
  airAmount is uint256 at storage 6
  airBegintime is uint256 at storage 7
  airEndtime is uint256 at storage 8
  airLimitCount is uint32 at storage 9 offset 160
  airSenderAddress is address at storage 9
  airCountOf is mapping of uint32 at storage 10
  icoRatio is uint256 at storage 11
  icoBegintime is uint256 at storage 12
  icoEndtime is uint256 at storage 13
  icoSenderAddress is address at storage 14
  icoHolderAddress is address at storage 15

def name(): # not payable
  return name[0 len name.length]

def airAmount(): # not payable
  return airAmount

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[account]

def airSender(): # not payable
  return airSenderAddress

def symbol(): # not payable
  return symbol[0 len symbol.length]

def icoHolder(): # not payable
  return icoHolderAddress

def airCountOf(address _param1): # not payable
  return airCountOf[_param1]

def airEndtime(): # not payable
  return airEndtime

def icoRatio(): # not payable
  return icoRatio

def icoEndtime(): # not payable
  return icoEndtime

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

def icoSender(): # not payable
  return icoSenderAddress

def icoBegintime(): # not payable
  return icoBegintime

def airBegintime(): # not payable
  return airBegintime

def airLimitCount(): # not payable
  return airLimitCount

#
#  Regular functions
#

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def withdraw(): # not payable
  call icoHolderAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Withdraw(
        address from=eth.balance(this.address),
        address holder=caller,
        uint256 value=icoHolderAddress)

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  require balanceOf[address(recipient)] + balanceOf[caller] == balanceOf[caller] + amount + balanceOf[address(recipient)]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def airdrop() payable: 
  require block.timestamp >= airBegintime
  require block.timestamp <= airEndtime
  require not call.value
  if airLimitCount > 0:
      require airCountOf[caller] < airLimitCount
  require caller
  require airAmount <= balanceOf[stor9]
  require balanceOf[caller] + airAmount > balanceOf[caller]
  balanceOf[stor9] -= airAmount
  balanceOf[caller] += airAmount
  require balanceOf[caller] + balanceOf[stor9] == balanceOf[stor9] + airAmount + balanceOf[caller]
  log Transfer(
        address from=airAmount,
        address to=airSenderAddress,
        uint256 value=caller)
  airCountOf[caller] = uint32(airCountOf[caller] + 1)
  log Airdrop(
        address from=airAmount,
        uint32 count=caller,
        uint256 tokenValue=uint32(airCountOf[caller] + 1))

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require amount <= balanceOf[address(sender)]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[sender] -= amount
  balanceOf[address(recipient)] += amount
  require balanceOf[address(recipient)] + balanceOf[sender] == balanceOf[sender] + amount + balanceOf[address(recipient)]
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def ico() payable: 
  require block.timestamp >= icoBegintime
  require block.timestamp <= icoEndtime
  require icoRatio * call.value * 10^decimals / 10^18
  require icoRatio * call.value * 10^decimals / 10^18 <= balanceOf[stor14]
  require caller
  require icoRatio * call.value * 10^decimals / 10^18 <= balanceOf[stor14]
  require balanceOf[caller] + (icoRatio * call.value * 10^decimals / 10^18) > balanceOf[caller]
  balanceOf[stor14] -= icoRatio * call.value * 10^decimals / 10^18
  balanceOf[caller] += icoRatio * call.value * 10^decimals / 10^18
  require balanceOf[caller] + balanceOf[stor14] == balanceOf[stor14] + (icoRatio * call.value * 10^decimals / 10^18) + balanceOf[caller]
  log Transfer(
        address from=(icoRatio * call.value * 10^decimals / 10^18),
        address to=icoSenderAddress,
        uint256 value=caller)
  log ICO(
        address from=(icoRatio * call.value * 10^decimals / 10^18),
        uint256 value=caller,
        uint256 tokenValue=call.value)

def _fallback(?) payable: # default function
  if call.value:
      require block.timestamp >= icoBegintime
      require block.timestamp <= icoEndtime
      require icoRatio * call.value * 10^decimals / 10^18
      require icoRatio * call.value * 10^decimals / 10^18 <= balanceOf[stor14]
      require caller
      require icoRatio * call.value * 10^decimals / 10^18 <= balanceOf[stor14]
      require balanceOf[caller] + (icoRatio * call.value * 10^decimals / 10^18) > balanceOf[caller]
      balanceOf[stor14] -= icoRatio * call.value * 10^decimals / 10^18
      balanceOf[caller] += icoRatio * call.value * 10^decimals / 10^18
      require balanceOf[caller] + balanceOf[stor14] == balanceOf[stor14] + (icoRatio * call.value * 10^decimals / 10^18) + balanceOf[caller]
      log Transfer(
            address from=(icoRatio * call.value * 10^decimals / 10^18),
            address to=icoSenderAddress,
            uint256 value=caller)
      log ICO(
            address from=(icoRatio * call.value * 10^decimals / 10^18),
            uint256 value=caller,
            uint256 tokenValue=call.value)
  else:
      require block.timestamp >= airBegintime
      require block.timestamp <= airEndtime
      require not call.value
      if airLimitCount > 0:
          require airCountOf[caller] < airLimitCount
      require caller
      require airAmount <= balanceOf[stor9]
      require balanceOf[caller] + airAmount > balanceOf[caller]
      balanceOf[stor9] -= airAmount
      balanceOf[caller] += airAmount
      require balanceOf[caller] + balanceOf[stor9] == balanceOf[stor9] + airAmount + balanceOf[caller]
      log Transfer(
            address from=airAmount,
            address to=airSenderAddress,
            uint256 value=caller)
      airCountOf[caller] = uint32(airCountOf[caller] + 1)
      log Airdrop(
            address from=airAmount,
            uint32 count=caller,
            uint256 tokenValue=uint32(airCountOf[caller] + 1))


