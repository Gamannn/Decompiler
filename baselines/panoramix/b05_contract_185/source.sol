# Palkeoramix decompiler. 

const contractBalance = eth.balance(this.address)

def storage:
  totalSupply is uint256 at storage 0
  maxSupply is uint256 at storage 1
  optionsSet is uint8 at storage 2
  owner is address at storage 2 offset 8
  symbol is array of uint256 at storage 3
  name is array of uint256 at storage 4
  decimals is uint8 at storage 5
  RATE is uint256 at storage 6
  open is uint8 at storage 7
  e93ContractAddress is address at storage 7 offset 8
  balanceOf is mapping of uint256 at storage 8
  allowance is mapping of uint256 at storage 9

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def e93Contract(): # not payable
  return e93ContractAddress

def decimals(): # not payable
  return decimals

def optionsSet(): # not payable
  return bool(optionsSet)

def RATE(): # not payable
  return RATE

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def maxSupply(): # not payable
  return maxSupply

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

def open(): # not payable
  return bool(open)

#
#  Regular functions
#

def topup() payable: 
  stop

def close(): # not payable
  if 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb != caller:
      require caller == 0x44fc32c2a5d18700284cc9e0e2da3ad83e9a6c5d
  open = 0

def setE93ContractAddress(address _e93Contract): # not payable
  if 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb != caller:
      require caller == 0x44fc32c2a5d18700284cc9e0e2da3ad83e9a6c5d
  e93ContractAddress = _e93Contract

def start(uint256 lcPot, uint256 lcNextRound): # not payable
  if 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb != caller:
      require caller == 0x44fc32c2a5d18700284cc9e0e2da3ad83e9a6c5d
  if not optionsSet:
      maxSupply = lcPot
      RATE = lcNextRound
      optionsSet = 1
  open = 1

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def checkPayout(): # not payable
  if not balanceOf[caller]:
      if maxSupply:
          return (balanceOf[caller] * eth.balance(this.address) / maxSupply)
  else:
      if balanceOf[caller]:
          if balanceOf[caller] * eth.balance(this.address) / balanceOf[caller] == eth.balance(this.address):
              if maxSupply:
                  return (balanceOf[caller] * eth.balance(this.address) / maxSupply)
  revert

def withdraw(): # not payable
  if balanceOf[caller]:
      require balanceOf[caller]
      require balanceOf[caller] * eth.balance(this.address) / balanceOf[caller] == eth.balance(this.address)
  require maxSupply
  require balanceOf[caller] <= totalSupply
  totalSupply -= balanceOf[caller]
  balanceOf[caller] = 0
  call caller with:
     value balanceOf[caller] * eth.balance(this.address) / maxSupply wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transfer(address recipient, uint256 amount): # not payable
  require balanceOf[caller] >= amount
  require amount > 0
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require allowance[address(sender)][caller] >= amount
  require balanceOf[address(sender)] >= amount
  require amount > 0
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require balanceOf[address(recipient)] + amount >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def createTokens() payable: 
  require call.value > 0
  require bool(open) == 1
  if call.value:
      require call.value
      require call.value * RATE / call.value == RATE
  require totalSupply + (call.value * RATE) >= totalSupply
  require totalSupply + (call.value * RATE) >= totalSupply
  if totalSupply + (call.value * RATE) <= maxSupply:
      totalSupply += call.value * RATE
      require balanceOf[caller] + (call.value * RATE) >= balanceOf[caller]
      balanceOf[caller] += call.value * RATE
      call owner with:
         value call.value wei
           gas 2300 * is_zero(value) wei
  else:
      require maxSupply <= totalSupply + (call.value * RATE)
      require balanceOf[caller] + maxSupply - totalSupply >= balanceOf[caller]
      balanceOf[caller] = balanceOf[caller] + maxSupply - totalSupply
      totalSupply = maxSupply
      require RATE
      call caller with:
         value totalSupply + (call.value * RATE) - maxSupply / RATE wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      require RATE
      require totalSupply + (call.value * RATE) - maxSupply / RATE <= call.value
      call owner with:
         value call.value - (totalSupply + (call.value * RATE) - maxSupply / RATE) wei
           gas 2300 * is_zero(value) wei
  require ext_call.success

def _fallback(?) payable: # default function
  if e93ContractAddress != caller:
      require call.value > 0
      require bool(open) == 1
      if call.value:
          require call.value
          require call.value * RATE / call.value == RATE
      require totalSupply + (call.value * RATE) >= totalSupply
      require totalSupply + (call.value * RATE) >= totalSupply
      if totalSupply + (call.value * RATE) <= maxSupply:
          totalSupply += call.value * RATE
          require balanceOf[caller] + (call.value * RATE) >= balanceOf[caller]
          balanceOf[caller] += call.value * RATE
          call owner with:
             value call.value wei
               gas 2300 * is_zero(value) wei
      else:
          require maxSupply <= totalSupply + (call.value * RATE)
          require balanceOf[caller] + maxSupply - totalSupply >= balanceOf[caller]
          balanceOf[caller] = balanceOf[caller] + maxSupply - totalSupply
          totalSupply = maxSupply
          require RATE
          call caller with:
             value totalSupply + (call.value * RATE) - maxSupply / RATE wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          require RATE
          require totalSupply + (call.value * RATE) - maxSupply / RATE <= call.value
          call owner with:
             value call.value - (totalSupply + (call.value * RATE) - maxSupply / RATE) wei
               gas 2300 * is_zero(value) wei
      require ext_call.success


