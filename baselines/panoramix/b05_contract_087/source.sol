# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  airSwapAddress is address at storage 1
  wethAddress is address at storage 2
  totleAddress is address at storage 3

def airSwap(): # not payable
  return airSwapAddress

def weth(): # not payable
  return wethAddress

def owner(): # not payable
  return owner

def totle(): # not payable
  return totleAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def setTotle(address _totlePrimary): # not payable
  require caller == owner
  require _totlePrimary
  totleAddress = _totlePrimary

def getAvailableAmount(address[8] orderAddresses, uint256[6] orderValues, uint256 exchangeFee, uint8 v, bytes32 r, bytes32 s): # not payable
  return cd[292]

def withdrawETH(uint256 amount): # not payable
  require caller == owner
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  return 0

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def approveToken(address token, uint256 amount): # not payable
  require caller == owner
  require ext_code.size(token)
  call token.approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args airSwapAddress, amount
  require ext_call.success
  require ext_call.return_data[0]

def withdrawToken(address token, uint256 amount): # not payable
  require caller == owner
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, amount
  require ext_call.success
  return bool(ext_call.return_data[0])

def validateOrder(address makerAddress, uint256 makerAmount, address makerToken, address takerAddress, uint256 takerAmount, address takerToken, uint256 expiration, uint256 nonce): # not payable
  require ext_code.size(airSwapAddress)
  call airSwapAddress.fills(bytes32 ) with:
       gas gas_remaining wei
      args sha3(address(makerAddress), address(makerAmount), makerToken, takerAddress, takerAmount, takerToken, expiration, nonce)
  require ext_call.success
  return bool(ext_call.return_data[0])

def performBuy(address[8] orderAddresses, uint256[6] orderValues, uint256 exchangeFee, uint256 amountToFill, uint8 v, bytes32 r, bytes32 s) payable: 
  require caller == totleAddress
  require ext_code.size(airSwapAddress)
  call airSwapAddress.fill(address makerAddress, uint256 makerAmount, address makerToken, address takerAddress, uint256 takerAmount, address takerToken, uint256 expiration, uint256 nonce, uint8 v, bytes32 r, bytes32 s) with:
     value call.value wei
       gas gas_remaining wei
      args address(call.data[4]), call.data[260], address(call.data[36]), address(this.address), call.data[292], address(call.data[100]), call.data[324], call.data[356], cd[516] << 248, cd[548], cd[580]
  require ext_call.success
  require ext_code.size(airSwapAddress)
  call airSwapAddress.fills(bytes32 ) with:
       gas gas_remaining wei
      args sha3(address(call.data[4]), call.data[260], address(call.data[36]), this.address, call.data[292], address(call.data[100]), call.data[324], call.data[356])
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(address(call.data[36]))
  call address(call.data[36]).transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(call.data[68]), call.data[260]
  require ext_call.success
  require ext_call.return_data[0]
  return call.data[260]

def performSell(address[8] orderAddresses, uint256[6] orderValues, uint256 exchangeFee, uint256 amountToFill, uint8 v, bytes32 r, bytes32 s): # not payable
  require caller == totleAddress
  require address(call.data[36]) == wethAddress
  require ext_code.size(address(call.data[100]))
  call address(call.data[100]).allowance(address owner, address spender) with:
       gas gas_remaining wei
      args address(this.address), airSwapAddress
  require ext_call.success
  if not ext_call.return_data[0]:
      require ext_code.size(address(call.data[100]))
      call address(call.data[100]).approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args airSwapAddress, -1
      require ext_call.success
      require ext_call.return_data[0]
  require ext_code.size(airSwapAddress)
  call airSwapAddress.fill(address makerAddress, uint256 makerAmount, address makerToken, address takerAddress, uint256 takerAmount, address takerToken, uint256 expiration, uint256 nonce, uint8 v, bytes32 r, bytes32 s) with:
       gas gas_remaining wei
      args address(call.data[4]), call.data[260], address(call.data[36]), address(this.address), call.data[292], address(call.data[100]), call.data[324], call.data[356], cd[516] << 248, cd[548], cd[580]
  require ext_call.success
  require ext_code.size(airSwapAddress)
  call airSwapAddress.fills(bytes32 ) with:
       gas gas_remaining wei
      args sha3(address(call.data[4]), call.data[260], address(call.data[36]), this.address, call.data[292], address(call.data[100]), call.data[324], call.data[356])
  require ext_call.success
  require ext_call.return_data[0]
  require ext_code.size(wethAddress)
  call wethAddress.withdraw(uint256 amount) with:
       gas gas_remaining wei
      args call.data[260]
  require ext_call.success
  call caller with:
     value call.data[260] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  return call.data[260]


