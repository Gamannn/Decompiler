# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  totalSupply is uint256 at storage 1
  balanceOf is mapping of uint256 at storage 2
  name is array of uint256 at storage 3
  symbol is array of uint256 at storage 4
  standard is array of uint256 at storage 5
  decimals is uint8 at storage 6

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def standard(): # not payable
  return standard[0 len standard.length]

def balanceOf(address account): # not payable
  return balanceOf[account]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

#
#  Regular functions
#

def killMe(): # not payable
  require owner == caller
  selfdestruct(owner)

def changeOwner(address _newOwner): # not payable
  require owner == caller
  owner = _newOwner

def withdraw(): # not payable
  require owner == caller
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)

def _fallback(?) payable: # default function
  require balanceOf[address(this.address)] > 0
  if 16375 * 10^11 * 3600 * 24 * 3600 * call.value / 10^18 <= balanceOf[address(this.address)]:
      require 16375 * 10^11 * 3600 * 24 * 3600 * call.value / 10^18 > 0
      balanceOf[caller] += 16375 * 10^11 * 3600 * 24 * 3600 * call.value / 10^18
      balanceOf[this.address] -= 16375 * 10^11 * 3600 * 24 * 3600 * call.value / 10^18
      log Transfer(
            address from=(16375 * 10^11 * 3600 * 24 * 3600 * call.value / 10^18),
            address to=this.address,
            uint256 value=caller)
  else:
      call caller with:
         value call.value - (10^18 * balanceOf[address(this.address)] / 16375 * 10^11 * 3600 * 24 * 3600) wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      require balanceOf[address(this.address)] > 0
      balanceOf[caller] += balanceOf[address(this.address)]
      balanceOf[this.address] -= balanceOf[address(this.address)]
      log Transfer(
            address from=balanceOf[address(this.address)],
            address to=this.address,
            uint256 value=caller)


