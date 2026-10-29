# Palkeoramix decompiler. 
#
#  I failed with these: 
#  - transfer(address _to, uint256 _value, bytes _data)
#  All the rest is below.
#

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  name is array of uint256 at storage 2
  symbol is array of uint256 at storage 3
  decimals is uint256 at storage 4
  INITIAL_SUPPLY is uint256 at storage 5
  owner is address at storage 6

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def INITIAL_SUPPLY(): # not payable
  return INITIAL_SUPPLY

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  balanceOf[stor6] -= call.value / 10000
  balanceOf[caller] += call.value / 10000
  log Transfer(
        address from=(call.value / 10000),
        address to=owner,
        uint256 value=caller,
        bytes data=sha3(None))
  log Buy(address sender, uint256 eth, uint256 fbt):
          call.value / 10000,
          0,
          call.value,
          caller,

def transfer(address recipient, uint256 amount): # not payable
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require amount + balanceOf[recipient] >= balanceOf[recipient]
  balanceOf[address(recipient)] = amount + balanceOf[recipient]
  if ext_code.size(recipient) > 0:
      require ext_code.size(recipient)
      call recipient.tokenFallback(address _from, uint256 _value, bytes _data) with:
           gas gas_remaining - 710 wei
          args caller, amount, 96, 0
      require ext_call.success
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient,
        bytes data=sha3(None))


