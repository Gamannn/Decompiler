# Palkeoramix decompiler. 

def storage:
  stor0 is uint64 at storage 0
  owner is address at storage 0 offset 64
  stor0 is uint256 at storage 0 offset 64
  stor1 is address at storage 1
  createTime is uint256 at storage 2
  gameState is uint256 at storage 3
  gameCount is uint256 at storage 4
  minEth is uint256 at storage 5
  maxEth is uint256 at storage 6
  cut is uint256 at storage 7
  ethQuantity is uint256 at storage 8
  opponentAddress is address at storage 9
  opponentAmount is uint256 at storage 10
  tokenContractAddress is address at storage 11

def gameCount(): # not payable
  return gameCount

def maxEth(): # not payable
  return maxEth

def tokenContract(): # not payable
  return tokenContractAddress

def createTime(): # not payable
  return createTime

def ethQuantity(): # not payable
  return ethQuantity

def owner(): # not payable
  return owner

def opponent(): # not payable
  return opponentAddress

def opponentAmount(): # not payable
  return opponentAmount

def gameState(): # not payable
  return gameState

def cut(): # not payable
  return cut

def minEth(): # not payable
  return minEth

#
#  Regular functions
#

def setRunning(): # not payable
  require owner == caller
  gameState = 0

def setFinished(): # not payable
  require owner == caller
  gameState = 2

def transferOwnership(address newOwner): # not payable
  require owner == caller
  stor1 = newOwner

def acceptOwnership(): # not payable
  require caller == stor1
  Mask(192, 0, stor0.field_64) = stor1

def setTokenAddress(address input): # not payable
  require owner == caller
  tokenContractAddress = input

def setMaxEth(uint256 newMaxEth): # not payable
  require owner == caller
  require newMaxEth >= 10^17
  maxEth = newMaxEth

def setMinEth(uint256 newMinEth): # not payable
  require owner == caller
  require newMinEth >= 10^16
  minEth = newMinEth

def setCut(uint256 newCut): # not payable
  require owner == caller
  require newCut > 0
  require newCut <= 20
  cut = newCut

def random(uint64 upper): # not payable
  uint64(stor0.field_0) = uint64(sha3(sha3(block.hash(block.number), uint64(stor0.field_0)), block.timestamp))
  require upper
  return uint64(uint64(stor0.field_0) % upper)

def withdraw(uint256 amount): # not payable
  require owner == caller
  if not opponentAddress:
      require eth.balance(this.address) >= amount
  else:
      require eth.balance(this.address) - opponentAmount >= amount
  call caller with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def bet() payable: 
  require not gameState
  require call.value >= minEth
  require call.value <= maxEth
  require ethQuantity + call.value >= ethQuantity
  require ethQuantity + call.value >= call.value
  ethQuantity += call.value
  if not opponentAddress:
      opponentAddress = caller
      opponentAmount = call.value
  else:
      require opponentAmount + call.value >= opponentAmount
      require opponentAmount + call.value >= call.value
      require opponentAmount + call.value
      uint64(stor0.field_0) = uint64(sha3(sha3(block.hash(block.number), uint64(stor0.field_0)), block.timestamp))
      if uint64(uint64(stor0.field_0) % 100) > 100 * opponentAmount / opponentAmount + call.value:
          log Bet(
                address a=opponentAddress,
                uint256 av=opponentAmount,
                address b=caller,
                uint256 bv=call.value,
                uint256 apercent=100 * opponentAmount / opponentAmount + call.value,
                uint256 rand=uint64(stor0.field_0) % 100 << 192,
                address winner=caller,
                uint256 _now=block.timestamp)
          require ext_code.size(tokenContractAddress)
          if caller != caller:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 10000 * call.value / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require call.value * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (call.value * cut / 100)
              call caller with:
                 value opponentAmount + call.value - (call.value * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (call.value * cut / 100)),
                    address to=this.address,
                    uint256 value=caller)
          else:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args opponentAddress, 10000 * opponentAmount / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require opponentAmount * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (opponentAmount * cut / 100)
              call caller with:
                 value opponentAmount + call.value - (opponentAmount * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (opponentAmount * cut / 100)),
                    address to=this.address,
                    uint256 value=caller)
      else:
          log Bet(
                address a=opponentAddress,
                uint256 av=opponentAmount,
                address b=caller,
                uint256 bv=call.value,
                uint256 apercent=100 * opponentAmount / opponentAmount + call.value,
                uint256 rand=uint64(stor0.field_0) % 100 << 192,
                address winner=opponentAddress,
                uint256 _now=block.timestamp)
          require ext_code.size(tokenContractAddress)
          if opponentAddress != caller:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 10000 * call.value / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require call.value * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (call.value * cut / 100)
              call opponentAddress with:
                 value opponentAmount + call.value - (call.value * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (call.value * cut / 100)),
                    address to=this.address,
                    uint256 value=opponentAddress)
          else:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args opponentAddress, 10000 * opponentAmount / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require opponentAmount * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (opponentAmount * cut / 100)
              call opponentAddress with:
                 value opponentAmount + call.value - (opponentAmount * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (opponentAmount * cut / 100)),
                    address to=this.address,
                    uint256 value=opponentAddress)
      opponentAddress = 0
      opponentAmount = 0

def _fallback(?) payable: # default function
  require not gameState
  require call.value >= minEth
  require call.value <= maxEth
  require ethQuantity + call.value >= ethQuantity
  require ethQuantity + call.value >= call.value
  ethQuantity += call.value
  if not opponentAddress:
      opponentAddress = caller
      opponentAmount = call.value
  else:
      require opponentAmount + call.value >= opponentAmount
      require opponentAmount + call.value >= call.value
      require opponentAmount + call.value
      uint64(stor0.field_0) = uint64(sha3(sha3(block.hash(block.number), uint64(stor0.field_0)), block.timestamp))
      if uint64(uint64(stor0.field_0) % 100) > 100 * opponentAmount / opponentAmount + call.value:
          log Bet(
                address a=opponentAddress,
                uint256 av=opponentAmount,
                address b=caller,
                uint256 bv=call.value,
                uint256 apercent=100 * opponentAmount / opponentAmount + call.value,
                uint256 rand=uint64(stor0.field_0) % 100 << 192,
                address winner=caller,
                uint256 _now=block.timestamp)
          require ext_code.size(tokenContractAddress)
          if caller != caller:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 10000 * call.value / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require call.value * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (call.value * cut / 100)
              call caller with:
                 value opponentAmount + call.value - (call.value * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (call.value * cut / 100)),
                    address to=this.address,
                    uint256 value=caller)
          else:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args opponentAddress, 10000 * opponentAmount / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require opponentAmount * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (opponentAmount * cut / 100)
              call caller with:
                 value opponentAmount + call.value - (opponentAmount * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (opponentAmount * cut / 100)),
                    address to=this.address,
                    uint256 value=caller)
      else:
          log Bet(
                address a=opponentAddress,
                uint256 av=opponentAmount,
                address b=caller,
                uint256 bv=call.value,
                uint256 apercent=100 * opponentAmount / opponentAmount + call.value,
                uint256 rand=uint64(stor0.field_0) % 100 << 192,
                address winner=opponentAddress,
                uint256 _now=block.timestamp)
          require ext_code.size(tokenContractAddress)
          if opponentAddress != caller:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 10000 * call.value / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require call.value * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (call.value * cut / 100)
              call opponentAddress with:
                 value opponentAmount + call.value - (call.value * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (call.value * cut / 100)),
                    address to=this.address,
                    uint256 value=opponentAddress)
          else:
              call tokenContractAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args opponentAddress, 10000 * opponentAmount / 10^10
              require ext_call.success
              require gameCount + 1 >= gameCount
              require gameCount + 1 >= 1
              gameCount++
              require opponentAmount + call.value >= opponentAmount
              require opponentAmount + call.value >= call.value
              require opponentAmount * cut / 100 <= opponentAmount + call.value
              require eth.balance(this.address) >= opponentAmount + call.value - (opponentAmount * cut / 100)
              call opponentAddress with:
                 value opponentAmount + call.value - (opponentAmount * cut / 100) wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              log Transfer(
                    address from=(opponentAmount + call.value - (opponentAmount * cut / 100)),
                    address to=this.address,
                    uint256 value=opponentAddress)
      opponentAddress = 0
      opponentAmount = 0


