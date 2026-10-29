# Palkeoramix decompiler. 

def storage:
  owner is address at storage 1
  balances is mapping of uint256 at storage 2
  allowed is mapping of uint256 at storage 3
  name is array of uint256 at storage 4
  decimals is uint8 at storage 5
  symbol is array of uint256 at storage 6
  totalSupply is uint256 at storage 7
  tokenDecimal is uint256 at storage 8
  foundersTeam is uint256 at storage 9
  bountyProgam is uint256 at storage 10
  minerEdgeCommunity is uint256 at storage 11
  researchAndDevelopment is uint256 at storage 12

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def balances(address _param1): # not payable
  return balances[_param1]

def ResearchAndDevelopment(): # not payable
  return researchAndDevelopment

def decimals(): # not payable
  return decimals

def MinerEdgeCommunity(): # not payable
  return minerEdgeCommunity

def allowed(address _param1, address _param2): # not payable
  return allowed[_param1][_param2]

def tokenDecimal(): # not payable
  return tokenDecimal

def balanceOf(address account): # not payable
  return balances[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def bountyProgam(): # not payable
  return bountyProgam

def foundersTeam(): # not payable
  return foundersTeam

def allowance(address owner, address spender): # not payable
  return allowed[address(owner)][address(spender)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  balances[caller] += call.value

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def approve(address spender, uint256 amount): # not payable
  allowed[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  require balances[caller] >= amount
  balances[caller] -= amount
  balances[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require caller == owner
  require balances[address(sender)] >= amount
  balances[address(recipient)] += amount
  balances[address(sender)] -= amount
  allowed[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


