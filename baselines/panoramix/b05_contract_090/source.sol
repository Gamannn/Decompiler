# Palkeoramix decompiler. 

const name = 'Mondo Token'
const decimals = 18
const tokenCreationCap = 12500000 * 10^18
const owner = 0x77da9df6507655cdb3ab9277a347ede759f93f
const symbol = 'MND'

def storage:
  totalSupply is uint256 at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2
  stor3 is uint256 at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  currentPhase is uint8 at storage 6

def currentPhase(): # not payable
  require currentPhase <= 2
  return currentPhase

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def changePhaseToICO(): # not payable
  require 0x77da9df6507655cdb3ab9277a347ede759f93f == caller
  currentPhase = 2
  return 1

def changePhaseToPreICO2(): # not payable
  require 0x77da9df6507655cdb3ab9277a347ede759f93f == caller
  currentPhase = 1
  return 1

def changeTokenPrice(uint256 tpico1, uint256 tpico2, uint256 tpico): # not payable
  require 0x77da9df6507655cdb3ab9277a347ede759f93f == caller
  stor3 = tpico1
  stor4 = tpico2
  stor5 = tpico
  return 1

def finalize(): # not payable
  require 0x77da9df6507655cdb3ab9277a347ede759f93f == caller
  call 0x0077da9df6507655cdb3ab9277a347ede759f93f with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  return 1

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transfer(address recipient, uint256 amount): # not payable
  if balanceOf[caller] < amount:
      return 0
  if amount <= 0:
      return 0
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if balanceOf[address(sender)] < amount:
      return 0
  if allowance[address(sender)][caller] < amount:
      return 0
  if amount <= 0:
      return 0
  balanceOf[address(recipient)] += amount
  balanceOf[address(sender)] -= amount
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  require call.value > 0
  require currentPhase <= 2
  if not currentPhase:
      if totalSupply <= 5000000 * 10^18:
          require stor3 > 0
          require stor3
          require call.value == (stor3 * call.value / stor3) + (call.value % stor3)
          require totalSupply + (10^18 * call.value / stor3) >= totalSupply
          require totalSupply + (10^18 * call.value / stor3) >= 10^18 * call.value / stor3
          require 12500000 * 10^18 > totalSupply + (10^18 * call.value / stor3)
          balanceOf[caller] += 10^18 * call.value / stor3
          require totalSupply + (10^18 * call.value / stor3) >= totalSupply
          require totalSupply + (10^18 * call.value / stor3) >= 10^18 * call.value / stor3
          totalSupply += 10^18 * call.value / stor3
          log CreateMND(
                address _to=(10^18 * call.value / stor3),
                uint256 _value=caller)
  else:
      require currentPhase <= 2
      if currentPhase == 1:
          if totalSupply > 5000000 * 10^18:
              if totalSupply <= 6000000 * 10^18:
                  require stor4 > 0
                  require stor4
                  require call.value == (stor4 * call.value / stor4) + (call.value % stor4)
                  require totalSupply + (10^18 * call.value / stor4) >= totalSupply
                  require totalSupply + (10^18 * call.value / stor4) >= 10^18 * call.value / stor4
                  require 12500000 * 10^18 > totalSupply + (10^18 * call.value / stor4)
                  balanceOf[caller] += 10^18 * call.value / stor4
                  require totalSupply + (10^18 * call.value / stor4) >= totalSupply
                  require totalSupply + (10^18 * call.value / stor4) >= 10^18 * call.value / stor4
                  totalSupply += 10^18 * call.value / stor4
                  log CreateMND(
                        address _to=(10^18 * call.value / stor4),
                        uint256 _value=caller)
      else:
          require currentPhase <= 2
          require currentPhase == 2
          if totalSupply > 6000000 * 10^18:
              if totalSupply <= 12500000 * 10^18:
                  require stor5 > 0
                  require stor5
                  require call.value == (stor5 * call.value / stor5) + (call.value % stor5)
                  require totalSupply + (10^18 * call.value / stor5) >= totalSupply
                  require totalSupply + (10^18 * call.value / stor5) >= 10^18 * call.value / stor5
                  require 12500000 * 10^18 > totalSupply + (10^18 * call.value / stor5)
                  balanceOf[caller] += 10^18 * call.value / stor5
                  require totalSupply + (10^18 * call.value / stor5) >= totalSupply
                  require totalSupply + (10^18 * call.value / stor5) >= 10^18 * call.value / stor5
                  totalSupply += 10^18 * call.value / stor5
                  log CreateMND(
                        address _to=(10^18 * call.value / stor5),
                        uint256 _value=caller)


