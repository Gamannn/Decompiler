# Palkeoramix decompiler. 

const name = 'AIgatha Token'
const decimals = 18
const symbol = 'ATH'

def storage:
  totalSupply is uint256 at storage 0
  transferable is uint8 at storage 1
  balances is mapping of uint256 at storage 2
  allowed is mapping of uint256 at storage 3
  owner is address at storage 4
  startDate is uint256 at storage 5
  endDate is uint256 at storage 6
  saleCap is uint256 at storage 7
  walletAddress is address at storage 8
  weiRaised is uint256 at storage 9
  threshold is uint256 at storage 10
  extended is uint8 at storage 11

def saleCap(): # not payable
  return saleCap

def startDate(): # not payable
  return startDate

def totalSupply(): # not payable
  return totalSupply

def balances(address _param1): # not payable
  return balances[_param1]

def weiRaised(): # not payable
  return weiRaised

def threshold(): # not payable
  return threshold

def wallet(): # not payable
  return walletAddress

def allowed(address _param1, address _param2): # not payable
  return allowed[_param1][_param2]

def extended(): # not payable
  return bool(extended)

def balanceOf(address account): # not payable
  return balances[address(account)]

def owner(): # not payable
  return owner

def transferable(): # not payable
  return bool(transferable)

def endDate(): # not payable
  return endDate

def allowance(address owner, address spender): # not payable
  return allowed[address(owner)][address(spender)]

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require caller == owner
  if newOwner:
      owner = newOwner

def getRateAt(uint256 at): # not payable
  if at < startDate:
      return 0
  if at >= startDate + (360 * 24 * 3600):
      return 10000
  return 10500

def withdraw(): # not payable
  require caller == owner
  call walletAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def saleActive(): # not payable
  if block.timestamp < startDate:
      return block.timestamp >= startDate
  if block.timestamp > endDate:
      return block.timestamp <= endDate
  return (balances[48879] > 0)

def burn(uint256 _value): # not payable
  require _value <= balances[caller]
  balances[caller] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def extendSaleTime(): # not payable
  require caller == owner
  if block.timestamp >= startDate:
      if block.timestamp <= endDate:
          require balances[48879] <= 0
  require not extended
  require saleCap - balances[48879] < threshold
  extended = 1
  endDate += 1440 * 24 * 3600

def approve(address spender, uint256 amount): # not payable
  if amount:
      require not allowed[caller][address(spender)]
  allowed[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def finalize(): # not payable
  require caller == owner
  if block.timestamp >= startDate:
      if block.timestamp <= endDate:
          require balances[48879] <= 0
  require balances[stor8] + balances[48879] >= balances[stor8]
  balances[stor8] += balances[48879]
  balances[48879] = 0
  transferable = 1

def transfer(address recipient, uint256 amount): # not payable
  require transferable
  require amount <= balances[caller]
  balances[caller] -= amount
  require balances[address(recipient)] + amount >= balances[address(recipient)]
  balances[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def push(address dst, uint256 wad): # not payable
  require caller == owner
  require balances[stor8] >= wad
  require wad <= balances[stor8]
  balances[stor8] -= wad
  require balances[address(dst)] + wad >= balances[address(dst)]
  balances[address(dst)] += wad
  log PreICOTokenPushed(
        address buyer=wad,
        uint256 amount=dst)

def burnFrom(address _from, uint256 _value): # not payable
  require _value <= allowed[address(_from)][caller]
  allowed[address(_from)][caller] -= _value
  require _value <= balances[address(_from)]
  balances[address(_from)] -= _value
  require _value <= totalSupply
  totalSupply -= _value
  log Burn(
        address from=_value,
        uint256 value=_from)
  return 1

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  if _value:
      require not allowed[caller][address(_spender)]
  allowed[caller][address(_spender)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=_spender)
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowed[address(sender)][caller]
  allowed[address(sender)][caller] -= amount
  require transferable
  require amount <= balances[address(sender)]
  balances[address(sender)] -= amount
  require balances[address(recipient)] + amount >= balances[address(recipient)]
  balances[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require block.timestamp >= startDate
  require block.timestamp <= endDate
  require balances[48879] > 0
  require weiRaised + call.value >= weiRaised
  if block.timestamp < startDate:
      if call.value:
          require call.value
          require not 0 / call.value
      require balances[48879] >= 0
      require 0 <= balances[48879]
      require balances[caller] >= balances[caller]
      log TokenPurchase(
            address beneficiary=call.value,
            uint256 value=0,
            uint256 amount=caller)
  else:
      if block.timestamp >= startDate + (360 * 24 * 3600):
          if call.value:
              require call.value
              require 10000 * call.value / call.value == 10000
          require balances[48879] >= 10000 * call.value
          require 10000 * call.value <= balances[48879]
          balances[48879] += -10000 * call.value
          require balances[caller] + (10000 * call.value) >= balances[caller]
          balances[caller] += 10000 * call.value
          log TokenPurchase(
                address beneficiary=call.value,
                uint256 value=10000 * call.value,
                uint256 amount=caller)
      else:
          if call.value:
              require call.value
              require 10500 * call.value / call.value == 10500
          require balances[48879] >= 10500 * call.value
          require 10500 * call.value <= balances[48879]
          balances[48879] += -10500 * call.value
          require balances[caller] + (10500 * call.value) >= balances[caller]
          balances[caller] += 10500 * call.value
          log TokenPurchase(
                address beneficiary=call.value,
                uint256 value=10500 * call.value,
                uint256 amount=caller)
  weiRaised += call.value


