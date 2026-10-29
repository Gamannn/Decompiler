# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  totalSupply is uint256 at storage 3
  minted is uint256 at storage 4
  minReward is uint256 at storage 5
  fee is uint256 at storage 6
  reducer is uint256 at storage 7
  stor8 is uint256 at storage 8
  owner is address at storage 9
  stor10 is uint256 at storage 10
  balanceOf is mapping of uint256 at storage 11
  successesOf is mapping of uint256 at storage 12
  failsOf is mapping of uint256 at storage 13
  allowance is mapping of uint256 at storage 14

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def minted(): # not payable
  return minted

def reducer(): # not payable
  return reducer

def balanceOf(address account): # not payable
  return balanceOf[account]

def failsOf(address _param1): # not payable
  return failsOf[_param1]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def minReward(): # not payable
  return minReward

def successesOf(address _param1): # not payable
  return successesOf[_param1]

def allowance(address owner, address spender): # not payable
  return allowance[owner][spender]

def fee(): # not payable
  return fee

#
#  Regular functions
#

def transferOwnership(address newOwner): # not payable
  require owner == caller
  owner = newOwner

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  return 1

def withdrawEther(): # not payable
  require owner == caller
  call owner with:
     value stor10 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  stor10 = 0

def transfer(address recipient, uint256 amount): # not payable
  require recipient
  require balanceOf[caller] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  require balanceOf[address(recipient)] + balanceOf[caller] == balanceOf[caller] + balanceOf[address(recipient)]

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require balanceOf[address(sender)] >= amount
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[sender] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  require balanceOf[address(recipient)] + balanceOf[sender] == balanceOf[sender] + balanceOf[address(recipient)]
  return 1

def _fallback(?) payable: # default function
  require call.value == fee
  stor8 = stor8 + caller + block.timestamp
  hash = sha256hash(block.hash(block.number - 1) + stor8 + (2 * address(caller)) + block.timestamp) # precompiled
  require sha256hash.result
  require minted
  require 1000 * balanceOf[caller] / minted >= 1
  if 1000 * balanceOf[caller] / minted > 255:
      if hash % 10 * 10^6 >= 5 * 10^6:
          log Transfer(
                address from=0,
                address to=this.address,
                uint256 value=caller)
          failsOf[caller]++
      else:
          require reducer
          require caller
          require balanceOf[address(this.address)] >= minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer)
          require balanceOf[caller] + minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) > balanceOf[caller]
          balanceOf[this.address] = balanceOf[this.address] - minReward - (10^14 * 1000 * hash % 10 * 10^6 / reducer)
          balanceOf[caller] = minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) + balanceOf[caller]
          log Transfer(
                address from=(minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer)),
                address to=this.address,
                uint256 value=caller)
          require balanceOf[caller] + balanceOf[this.address] == balanceOf[this.address] + balanceOf[caller]
          minted = minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) + minted
          successesOf[caller]++
  else:
      require 2^(1000 * balanceOf[caller] / minted)
      if hash % 10 * 10^6 >= -(5 * 10^6 / 2^(1000 * balanceOf[caller] / minted)) + 5 * 10^6:
          log Transfer(
                address from=0,
                address to=this.address,
                uint256 value=caller)
          failsOf[caller]++
      else:
          require reducer
          require caller
          require balanceOf[address(this.address)] >= minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer)
          require balanceOf[caller] + minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) > balanceOf[caller]
          balanceOf[this.address] = balanceOf[this.address] - minReward - (10^14 * 1000 * hash % 10 * 10^6 / reducer)
          balanceOf[caller] = minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) + balanceOf[caller]
          log Transfer(
                address from=(minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer)),
                address to=this.address,
                uint256 value=caller)
          require balanceOf[caller] + balanceOf[this.address] == balanceOf[this.address] + balanceOf[caller]
          minted = minReward + (10^14 * 1000 * hash % 10 * 10^6 / reducer) + minted
          successesOf[caller]++
  stor10 += fee
  reducer++


