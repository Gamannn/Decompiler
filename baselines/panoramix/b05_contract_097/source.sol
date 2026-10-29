# Palkeoramix decompiler. 

const weiBalance = eth.balance(this.address)

def storage:
  owner is address at storage 0
  newOwner is address at storage 1
  symbol is array of uint256 at storage 2
  name is array of uint256 at storage 3
  decimals is uint8 at storage 4
  _totalSupply is uint256 at storage 5
  _maxSupply is uint256 at storage 6
  _ratio is uint256 at storage 7
  balanceOf is mapping of uint256 at storage 8
  allowance is mapping of uint256 at storage 9

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return _totalSupply

def _maxSupply(): # not payable
  return _maxSupply

def decimals(): # not payable
  return decimals

def _totalSupply(): # not payable
  return _totalSupply

def _ratio(): # not payable
  return _ratio

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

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
       gas gas_remaining - 710 wei
      args owner, tokens
  require ext_call.success
  return bool(ext_call.return_data[0])

def weiToOwner(address _address, uint256 amount): # not payable
  require caller == owner
  require amount <= eth.balance(this.address)
  call _address with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log WeiSent(
        address to=amount,
        uint256 _wei=_address)

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require call.value >= 10^12
  require _totalSupply + (call.value * _ratio) <= _maxSupply
  balanceOf[caller] += call.value * _ratio
  _totalSupply += call.value * _ratio
  log Transfer(
        address from=(call.value * _ratio),
        address to=0,
        uint256 value=caller)

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require balanceOf[address(sender)] > amount
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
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
       gas gas_remaining - 710 wei
      args caller, _value, address(this.address), Array(len=_extraData.length, data=_extraData[all])
  require ext_call.success
  return 1


