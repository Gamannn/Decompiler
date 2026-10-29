# Palkeoramix decompiler. 

const name = 'dasabi.io DSBC'
const decimals = 18
const symbol = 'DSBC'

def storage:
  owner is address at storage 1
  totalSupply is uint256 at storage 2
  totalRemainSupply is uint256 at storage 3
  exchangeRate is uint256 at storage 4
  candyRate is uint256 at storage 5
  crowdsaleIsOpen is uint8 at storage 6
  candyDropIsOpen is uint8 at storage 6 offset 8
  stor6 is uint256 at storage 6 offset 8
  balanceOf is mapping of uint256 at storage 7
  allowance is mapping of uint256 at storage 8
  stor9 is mapping of uint8 at storage 9
  multisigAddress is address at storage 10

def totalSupply(): # not payable
  return totalSupply

def CandyDropIsOpen(): # not payable
  return bool(candyDropIsOpen)

def totalRemainSupply(): # not payable
  return totalRemainSupply

def ExchangeRate(): # not payable
  return exchangeRate

def multisigAddress(): # not payable
  return multisigAddress

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def crowdsaleIsOpen(): # not payable
  return bool(crowdsaleIsOpen)

def owner(): # not payable
  return owner

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def CandyRate(): # not payable
  return candyRate

def blacklist(address _param1): # not payable
  return bool(stor9[_param1])

#
#  Regular functions
#

def totalDistributed(): # not payable
  return (totalSupply - totalRemainSupply)

def changeOwner(address _newOwner): # not payable
  require caller == owner
  owner = _newOwner

def setExchangeRate(uint256 _exchangeRate): # not payable
  require caller == owner
  exchangeRate = _exchangeRate

def CandyDropOpen(bool _CandyDropIsOpen): # not payable
  require caller == owner
  stor6 = Mask(248, 0, _CandyDropIsOpen)

def crowdsaleOpen(bool _crowdsaleIsOpen): # not payable
  require caller == owner
  crowdsaleIsOpen = uint8(_crowdsaleIsOpen)

def withdraw(address _asset): # not payable
  require caller == owner
  require _asset
  multisigAddress = _asset
  call multisigAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burnTokens(uint256 _value): # not payable
  require caller == owner
  require balanceOf[caller] > _value
  totalRemainSupply += _value
  balanceOf[caller] -= _value
  log burnToken(
        address _from=_value,
        uint256 _value=caller)

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def mintTokens(address _to, uint256 _amount): # not payable
  require caller == owner
  require balanceOf[address(_to)] + _amount > balanceOf[address(_to)]
  require totalRemainSupply > _amount
  totalRemainSupply -= _amount
  balanceOf[address(_to)] += _amount
  log mintToken(
        address target=_amount,
        uint256 mintedAmount=_to)
  log Transfer(
        address from=_amount,
        address to=0,
        uint256 value=_to)

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  allowance[caller][address(_spender)] = _value
  log Approval(
        address owner=_value,
        address spender=caller,
        uint256 value=_spender)
  require ext_code.size(_spender)
  call _spender.receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) with:
       gas gas_remaining - 710 wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require balanceOf[address(sender)] > amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  require amount <= allowance[address(sender)][caller]
  balanceOf[address(sender)] -= amount
  balanceOf[address(recipient)] += amount
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require bool(crowdsaleIsOpen) == 1
  if call.value > 0:
      require balanceOf[caller] + (10^18 * call.value * exchangeRate / 10^18) > balanceOf[caller]
      require totalRemainSupply > 10^18 * call.value * exchangeRate / 10^18
      totalRemainSupply -= 10^18 * call.value * exchangeRate / 10^18
      balanceOf[caller] += 10^18 * call.value * exchangeRate / 10^18
      log mintToken(
            address target=(10^18 * call.value * exchangeRate / 10^18),
            uint256 mintedAmount=caller)
      log Transfer(
            address from=(10^18 * call.value * exchangeRate / 10^18),
            address to=0,
            uint256 value=caller)
  if candyDropIsOpen:
      if not stor9[caller]:
          require balanceOf[caller] + (10^18 * candyRate) > balanceOf[caller]
          require totalRemainSupply > 10^18 * candyRate
          totalRemainSupply += -1 * 10^18 * candyRate
          balanceOf[caller] += 10^18 * candyRate
          log mintToken(
                address target=(10^18 * candyRate),
                uint256 mintedAmount=caller)
          log Transfer(
                address from=(10^18 * candyRate),
                address to=0,
                uint256 value=caller)
          stor9[caller] = 1


