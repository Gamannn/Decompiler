# Palkeoramix decompiler. 

def storage:
  creatorAddress is address at storage 0
  stor1 is mapping of uint8 at storage 1
  enabled is uint8 at storage 2
  tokenContractAddress is address at storage 2 offset 8
  stor3 is uint32 at storage 3
  weight is uint32 at storage 3 offset 160
  fee is uint32 at storage 3 offset 192
  issuedSupplyRatio is uint32 at storage 3 offset 224
  formulaContractAddress is address at storage 3
  collectedFees is uint256 at storage 4
  virtualReserveBalance is uint256 at storage 5

def creator(): # not payable
  return creatorAddress

def enabled(): # not payable
  return bool(enabled)

def admins(address _param1): # not payable
  return bool(stor1[_param1])

def tokenContract(): # not payable
  return tokenContractAddress

def formulaContract(): # not payable
  return formulaContractAddress

def virtualReserveBalance(): # not payable
  return virtualReserveBalance

def collectedFees(): # not payable
  return collectedFees

def weight(): # not payable
  return weight

def issuedSupplyRatio(): # not payable
  return issuedSupplyRatio

def fee(): # not payable
  return fee

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def depositEther() payable: 
  require creatorAddress == caller

def enable(): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  enabled = 1

def changeOwner(address _newOwner): # not payable
  require creatorAddress == caller
  creatorAddress = _newOwner

def disable(): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  enabled = 0

def revokeAdminStatus(address user): # not payable
  require creatorAddress == caller
  stor1[address(user)] = 0

def grantAdmin(address newAdmin): # not payable
  require creatorAddress == caller
  stor1[address(newAdmin)] = 1

def setVirtualReserveBalance(uint256 amountInWei): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  virtualReserveBalance = amountInWei

def setissuedSupplyRatio(uint256 newValue): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  require newValue > 0
  issuedSupplyRatio = uint32(newValue)

def setFee(uint256 _fee): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  require _fee >= 0
  require _fee <= 10^6
  fee = uint32(_fee)

def setReserveWeight(uint256 ppm): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  require ppm > 0
  require ppm <= 10^6
  weight = uint32(ppm)

def withdrawEther(uint256 amount): # not payable
  require creatorAddress == caller
  call caller with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def extractFees(uint256 amountInWei): # not payable
  if not stor1[caller]:
      require creatorAddress == caller
  require amountInWei <= collectedFees
  call caller with:
     value amountInWei wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def withdrawTokens(uint256 _amount): # not payable
  require creatorAddress == caller
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, _amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def getReserveBalances(): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0], eth.balance(this.address) + virtualReserveBalance

def depositTokens(uint256 amount): # not payable
  require creatorAddress == caller
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def getSalePrice(uint256 tokensToSell): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _sellAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance, stor3, tokensToSell
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) <= eth.balance(this.address):
      return (ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6))
  return eth.balance(this.address)

def getPurchasePrice(uint256 amountInWei): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculatePurchaseReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _depositAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance, stor3, amountInWei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) <= ext_call.return_data[0]:
      return (ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6))
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def buy(uint256 amount) payable: 
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculatePurchaseReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _depositAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance - call.value, stor3, call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require enabled
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) >= amount
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0] >= ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6)
  collectedFees += call.value * fee / 10^6
  log Buy(
        address sender=call.value,
        uint256 eth=ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6),
        uint256 fbt=caller)
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def sell(uint256 quantity, uint256 minSaleReturn): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _sellAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance, stor3, quantity
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require enabled
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) >= minSaleReturn
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) <= eth.balance(this.address)
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), quantity
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  collectedFees += (ext_call.return_data[0] * fee) - (ext_call.return_data[0] * fee / 10^6 * fee) / 10^6
  log Sell(
        address seller=quantity,
        uint256 amountInToken=ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6),
        uint256 amountInWei=caller)
  call caller with:
     value ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def receiveApproval(address _from, uint256 _value, address _token, bytes _extraData): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _sellAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance, stor3, _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require enabled
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) >= 0
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) <= eth.balance(this.address)
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_from), address(this.address), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  collectedFees += (ext_call.return_data[0] * fee) - (ext_call.return_data[0] * fee / 10^6 * fee) / 10^6
  log Sell(
        address seller=_value,
        uint256 amountInToken=ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6),
        uint256 amountInWei=_from)
  call _from with:
     value ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def sellOneStep(uint256 quantity, uint256 minSaleReturn, address seller): # not payable
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.totalSupply() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require issuedSupplyRatio
  require ext_code.size(formulaContractAddress)
  call formulaContractAddress.calculateSaleReturn(uint256 _supply, uint256 _reserveBalance, uint32 _reserveRatio, uint256 _sellAmount) with:
       gas gas_remaining wei
      args 0, uint32((ext_call.return_data[0] / issuedSupplyRatio) - ext_call.return_data[0]), eth.balance(this.address) + virtualReserveBalance, stor3, quantity
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require enabled
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) >= minSaleReturn
  require ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) <= eth.balance(this.address)
  require ext_code.size(tokenContractAddress)
  call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(seller), address(this.address), quantity
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  collectedFees += (ext_call.return_data[0] * fee) - (ext_call.return_data[0] * fee / 10^6 * fee) / 10^6
  log Sell(
        address seller=quantity,
        uint256 amountInToken=ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6),
        uint256 amountInWei=seller)
  call seller with:
     value ext_call.return_data[0] - (ext_call.return_data[0] * fee / 10^6) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


