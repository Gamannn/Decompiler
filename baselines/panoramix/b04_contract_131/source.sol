# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenAddress is address at storage 1
  inRate is uint256 at storage 2
  outRate is uint256 at storage 3
  minRate is uint256 at storage 4
  minLot is uint256 at storage 5
  leveRage is uint256 at storage 6

def minRate(): # not payable
  return minRate

def outRate(): # not payable
  return outRate

def inRate(): # not payable
  return inRate

def owner(): # not payable
  return owner

def minLot(): # not payable
  return minLot

def leveRage(): # not payable
  return leveRage

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def SetInRate(uint256 newrate): # not payable
  require caller == owner
  inRate = newrate

def SetOutRate(uint256 newrate): # not payable
  require caller == owner
  outRate = newrate

def SetLot(uint256 newlot): # not payable
  require caller == owner
  require newlot > 0
  minLot = newlot

def ChangeToken(address newtoken): # not payable
  require caller == owner
  require newtoken
  tokenAddress = newtoken

def transferOwnership(address newOwner): # not payable
  require caller == owner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def WithdrawEther(uint256 ethers): # not payable
  require caller == owner
  require eth.balance(this.address) >= ethers
  call owner with:
     value ethers wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def WithdrawToken(address tokenOperator, uint256 amount): # not payable
  require caller == owner
  require ext_code.size(tokenOperator)
  call tokenOperator.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args owner, amount
  require ext_call.success
  require ext_call.return_data[0]

def TokensOut() payable: 
  require outRate
  require outRate
  require call.value / outRate >= minLot
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > 0
  if call.value > ext_call.return_data[0] * outRate:
      if call.value - (ext_call.return_data[0] * outRate) > 0:
          call caller with:
             value call.value - (ext_call.return_data[0] * outRate) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, call.value / outRate
  require ext_call.success
  require ext_call.return_data[0]
  outRate += call.value / outRate * leveRage
  inRate += call.value / outRate * leveRage
  log Sent(
        address payee=call.value,
        uint256 amount=call.value / outRate,
        uint256 balance=caller)

def _fallback(?) payable: # default function
  require outRate
  require outRate
  require call.value / outRate >= minLot
  require ext_code.size(tokenAddress)
  call tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > 0
  if call.value > ext_call.return_data[0] * outRate:
      if call.value - (ext_call.return_data[0] * outRate) > 0:
          call caller with:
             value call.value - (ext_call.return_data[0] * outRate) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, call.value / outRate
  require ext_call.success
  require ext_call.return_data[0]
  outRate += call.value / outRate * leveRage
  inRate += call.value / outRate * leveRage
  log Sent(
        address payee=call.value,
        uint256 amount=call.value / outRate,
        uint256 balance=caller)

def TokensIn(uint256 tokens): # not payable
  require inRate
  require inRate
  if tokens <= eth.balance(this.address) / inRate:
      require tokens >= minLot
      require ext_code.size(tokenAddress)
      call tokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, address(this.address), tokens
      require ext_call.success
      require ext_call.return_data[0]
      call caller with:
         value tokens * inRate wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      if inRate - (tokens * leveRage) >= minRate:
          inRate += -1 * tokens * leveRage
          outRate += -1 * tokens * leveRage
      log Received(
            address user=tokens * inRate,
            uint256 ethers=tokens,
            uint256 tokens=caller)
  else:
      require eth.balance(this.address) / inRate >= minLot
      require ext_code.size(tokenAddress)
      call tokenAddress.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, address(this.address), eth.balance(this.address) / inRate
      require ext_call.success
      require ext_call.return_data[0]
      call caller with:
         value eth.balance(this.address) / inRate * inRate wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      if inRate - (eth.balance(this.address) / inRate * leveRage) >= minRate:
          inRate += -1 * eth.balance(this.address) / inRate * leveRage
          outRate += -1 * eth.balance(this.address) / inRate * leveRage
      log Received(
            address user=eth.balance(this.address) / inRate * inRate,
            uint256 ethers=eth.balance(this.address) / inRate,
            uint256 tokens=caller)


