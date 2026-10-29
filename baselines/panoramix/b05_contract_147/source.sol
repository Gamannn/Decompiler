# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  totalSupply is uint256 at storage 1
  decimals is uint8 at storage 2
  name is array of uint256 at storage 3
  symbol is array of uint256 at storage 4
  tokenIsFrozen is uint8 at storage 5
  tokenMintingEnabled is uint8 at storage 5 offset 8
  contractLaunched is uint8 at storage 5 offset 16
  stakingStatus is uint8 at storage 5 offset 24
  stor5 is uint256 at storage 5 offset 16
  stor5 is uint256 at storage 5 offset 8
  allowance is mapping of uint256 at storage 6
  balances is mapping of uint256 at storage 7
  sellPrice is uint256 at storage 8
  buyPrice is uint256 at storage 9

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def balances(address _param1): # not payable
  return balances[_param1]

def decimals(): # not payable
  return decimals

def stakingStatus(): # not payable
  return bool(stakingStatus)

def sellPrice(): # not payable
  return sellPrice

def balanceOf(address account): # not payable
  return balances[address(account)]

def buyPrice(): # not payable
  return buyPrice

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def contractLaunched(): # not payable
  return bool(contractLaunched)

def tokenIsFrozen(): # not payable
  return bool(tokenIsFrozen)

def tokenMintingEnabled(): # not payable
  return bool(tokenMintingEnabled)

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner
  return 1

def setPrices(uint256 newSellPrice, uint256 newBuyPrice): # not payable
  require caller == owner
  sellPrice = newSellPrice
  buyPrice = newBuyPrice

def withdrawAll(): # not payable
  require caller == owner
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def launchContract(): # not payable
  require caller == owner
  require not contractLaunched
  tokenIsFrozen = 0
  Mask(248, 0, stor5.field_8) = 1
  Mask(240, 0, stor5.field_16) = 1
  log LaunchContract(
        address _launcher=1,
        bool _launched=caller)

def buy() payable: 
  require buyPrice
  require balances[caller] + (call.value / buyPrice) >= balances[caller]
  balances[caller] += call.value / buyPrice
  require call.value / buyPrice <= balances[stor0]
  balances[stor0] -= call.value / buyPrice
  log Transfer(
        address from=(call.value / buyPrice),
        address to=owner,
        uint256 value=caller)
  return (call.value / buyPrice)

def tokenBurner(uint256 _amount): # not payable
  require caller == owner
  require _amount > 0
  require _amount <= totalSupply
  require totalSupply - _amount > 0
  require balances[caller] > _amount
  require _amount <= balances[caller]
  require balances[caller] - _amount > 0
  require _amount <= totalSupply
  totalSupply -= _amount
  require _amount <= balances[caller]
  balances[caller] -= _amount
  log Transfer(
        address from=_amount,
        address to=caller,
        uint256 value=0)
  return 1

def tokenFactory(uint256 _amount): # not payable
  require caller == owner
  require tokenMintingEnabled
  require _amount > 0
  require totalSupply + _amount >= totalSupply
  require totalSupply + _amount > 0
  require totalSupply + _amount >= totalSupply
  require totalSupply + _amount > totalSupply
  require totalSupply + _amount >= totalSupply
  totalSupply += _amount
  require balances[caller] + _amount >= balances[caller]
  balances[caller] += _amount
  log Transfer(
        address from=_amount,
        address to=0,
        uint256 value=caller)
  return 1

def sell(uint256 amount): # not payable
  require balances[caller] >= amount
  require balances[stor0] + amount >= balances[stor0]
  balances[stor0] += amount
  require amount <= balances[caller]
  balances[caller] -= amount
  if not amount:
      call caller with:
           gas 2300 wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log Transfer(
            address from=amount,
            address to=caller,
            uint256 value=owner)
      return 0
  require amount
  require amount * sellPrice / amount == sellPrice
  call caller with:
     value amount * sellPrice wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=owner)
  return (amount * sellPrice)

def transfer(address recipient, uint256 amount): # not payable
  require not tokenIsFrozen
  require amount > 0
  require recipient
  require amount <= balances[caller]
  require balances[caller] - amount >= 0
  require balances[address(recipient)] + amount >= balances[address(recipient)]
  require balances[address(recipient)] + amount > 0
  require balances[address(recipient)] + amount >= balances[address(recipient)]
  require balances[address(recipient)] + amount > balances[address(recipient)]
  require amount <= balances[caller]
  balances[caller] -= amount
  require balances[address(recipient)] + amount >= balances[address(recipient)]
  balances[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1


