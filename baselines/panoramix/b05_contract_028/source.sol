# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenReward is uint256 at storage 1
  saleFee is uint256 at storage 2
  relayContractAddress is address at storage 3
  tokenContractAddress is address at storage 4
  version is uint256 at storage 5
  stor6 is address at storage 6

def saleFee(): # not payable
  return saleFee

def version(): # not payable
  return version

def tokenReward(): # not payable
  return tokenReward

def tokenContractAddress(): # not payable
  return tokenContractAddress

def owner(): # not payable
  return owner

def relayContractAddress(): # not payable
  return relayContractAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setSaleFee(uint256 val): # not payable
  require caller == owner
  saleFee = val

def setTokenReward(uint256 _tokenReward): # not payable
  require caller == owner
  tokenReward = _tokenReward

def setTokenContractAddress(address newAddress): # not payable
  require caller == owner
  require newAddress
  tokenContractAddress = newAddress

def setRelayContractAddress(address _newAddress): # not payable
  require caller == owner
  require _newAddress
  relayContractAddress = _newAddress

def setWithdrawAddress(address newWithdrawAddress): # not payable
  require caller == owner
  require newWithdrawAddress
  stor6 = newWithdrawAddress

def withdrawEther(): # not payable
  require caller == stor6
  call stor6 with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def transferAnyERC20Token(address tokenAddress, uint256 tokens): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, tokens
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])

def makeSale(uint256 moduleId) payable: 
  require moduleId
  require ext_code.size(relayContractAddress)
  call relayContractAddress.registryContractAddress() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  call address(ext_call.return_data[0]).getModuleById(uint256 moduleId) with:
       gas gas_remaining wei
      args moduleId
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 160
  require call.value >= ext_call.return_data[0]
  require ext_call.return_data[32]
  require ext_call.return_data[64]
  require ext_call.return_data[108 len 20]
  require Mask(32, 224, ext_call.return_data[128])
  if not call.value:
      require 0 <= call.value
      log LicenseSale(
            bytes32 moduleName=ext_call.return_data[64],
            bytes32 sellerUsername=ext_call.return_data[32],
            address sellerAddress=ext_call.return_data[0],
            address buyerAddress=block.timestamp,
            uint256 price=tokenReward,
            uint256 soldAt=0,
            uint256 rewardedTokens=Mask(32, 224, ext_call.return_data[128]),
            uint256 networkFee=address(ext_call.return_data[96]),
            bytes4 licenseId=caller)
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.owner() with:
           gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.allowance(address owner, address spender) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0]), this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0] >= tokenReward:
          if ext_call.return_data[0] >= tokenReward:
              require ext_code.size(tokenContractAddress)
              call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(ext_call.return_data[0]), address(ext_call.return_data[96]), tokenReward
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
      call address(ext_call.return_data[96]) with:
         value call.value wei
           gas 2300 * is_zero(value) wei
  else:
      require call.value
      require call.value * saleFee / call.value == saleFee
      require call.value * saleFee / 100 <= call.value
      log LicenseSale(
            bytes32 moduleName=ext_call.return_data[64],
            bytes32 sellerUsername=ext_call.return_data[32],
            address sellerAddress=ext_call.return_data[0],
            address buyerAddress=block.timestamp,
            uint256 price=tokenReward,
            uint256 soldAt=call.value * saleFee / 100,
            uint256 rewardedTokens=Mask(32, 224, ext_call.return_data[128]),
            uint256 networkFee=address(ext_call.return_data[96]),
            bytes4 licenseId=caller)
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.owner() with:
           gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.balanceOf(address account) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(tokenContractAddress)
      call tokenContractAddress.allowance(address owner, address spender) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0]), this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0] >= tokenReward:
          if ext_call.return_data[0] >= tokenReward:
              require ext_code.size(tokenContractAddress)
              call tokenContractAddress.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(ext_call.return_data[0]), address(ext_call.return_data[96]), tokenReward
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
      call address(ext_call.return_data[96]) with:
         value call.value - (call.value * saleFee / 100) wei
           gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


