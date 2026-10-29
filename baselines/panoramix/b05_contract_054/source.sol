# Palkeoramix decompiler. 

def storage:
  stor0 is uint8 at storage 0
  stor0 is uint8 at storage 0 offset 8
  stor0 is uint256 at storage 0 offset 8
  stor51 is uint8 at storage 51
  stor51 is address at storage 51
  owner is address at storage 51 offset 8
  stor51 is uint256 at storage 51
  uniSwapFactoryAddress is address at storage 52
  oneSplitInterfaceAddress is address at storage 53
  NEWDAI_TOKEN_ADDRESS is address at storage 54
  stor55 is uint32 at storage 55
  COMPOUND_TOKEN_ADDRESS is address at storage 55
  stor55 is uint256 at storage 55
  DAI_TOKEN_ADDRESS is address at storage 56
  stor56 is uint256 at storage 56
  stor57 is uint32 at storage 57
  ETH_TOKEN_ADDRESS is address at storage 57
  stor57 is uint256 at storage 57
  stor57 is uint256 at storage 57
  ONESPLIT_ADDRESS is address at storage 58

def ETH_TOKEN_ADDRESS(): # not payable
  return address(ETH_TOKEN_ADDRESS)

def OneSplitInterfaceAddress(): # not payable
  return oneSplitInterfaceAddress

def COMPOUND_TOKEN_ADDRESS(): # not payable
  return address(COMPOUND_TOKEN_ADDRESS)

def ONESPLIT_ADDRESS(): # not payable
  return ONESPLIT_ADDRESS

def UniSwapFactoryAddress(): # not payable
  return uniSwapFactoryAddress

def DAI_TOKEN_ADDRESS(): # not payable
  return address(DAI_TOKEN_ADDRESS)

def owner(): # not payable
  return owner

def NEWDAI_TOKEN_ADDRESS(): # not payable
  return NEWDAI_TOKEN_ADDRESS

#
#  Regular functions
#

def destruct(): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  selfdestruct(owner)

def isOwner(): # not payable
  return (caller == owner)

def getEthBalance(address _addr): # not payable
  require calldata.size - 4 >= 32
  return eth.balance(_addr)

def getTotalShares(address _UniSwapExchangeContractAddress): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(_UniSwapExchangeContractAddress)
  static call _UniSwapExchangeContractAddress.totalSupply() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def set_new_UniSwapFactoryAddress(address _new_UniSwapFactoryAddress): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  uniSwapFactoryAddress = _new_UniSwapFactoryAddress

def getTokenReserves(address _UniSwapExchangeContractAddress, address _ERC20TokenAddress): # not payable
  require calldata.size - 4 >= 64
  require ext_code.size(_ERC20TokenAddress)
  static call _ERC20TokenAddress.balanceOf(address account) with:
          gas gas_remaining wei
         args _UniSwapExchangeContractAddress
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def withdraw(): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def set_new_cDAI_TokenContractAddress(address _new_cDAI_TokenContractAddress): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  address(COMPOUND_TOKEN_ADDRESS) = _new_cDAI_TokenContractAddress

def toggleContractActive(): # not payable
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  uint256(stor51.field_0) = not bool(uint8(stor51.field_0)) or Mask(248, 8, uint256(stor51.field_0))

def set_OneSplitInterfaceAddress(address _new_OneSplitInterfaceAddress): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  oneSplitInterfaceAddress = _new_OneSplitInterfaceAddress
  ONESPLIT_ADDRESS = _new_OneSplitInterfaceAddress

def set_new_DAI_TOKEN_ADDRESS(address _new_DAI_TOKEN_ADDRESS): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  NEWDAI_TOKEN_ADDRESS = _new_DAI_TOKEN_ADDRESS
  address(DAI_TOKEN_ADDRESS) = _new_DAI_TOKEN_ADDRESS

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  if not newOwner:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  38,
                  0xfe4f776e61626c653a206e6577206f776e657220697320746865207a65726f20616464726573,
                  mem[202 len 26]
  owner = newOwner

def inCaseTokengetsStuck(address _TokenAddress): # not payable
  require calldata.size - 4 >= 32
  if owner != caller:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  44,
                  0x73796f7520617265206e6f7420617574686f726973656420746f2063616c6c20746869732066756e6374696f,
                  mem[208 len 20]
  require ext_code.size(_TokenAddress)
  static call _TokenAddress.balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(_TokenAddress)
  call _TokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(stor51.field_0), ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def getMaxTokens(address _UniSwapExchangeContractAddress, address _ERC20TokenAddress, uint256 _value): # not payable
  require calldata.size - 4 >= 96
  if _value > eth.balance(_UniSwapExchangeContractAddress):
      revert with 0, 'SafeMath: subtraction overflow'
  require ext_code.size(_ERC20TokenAddress)
  static call _ERC20TokenAddress.balanceOf(address account) with:
          gas gas_remaining wei
         args _UniSwapExchangeContractAddress
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not _value:
      if eth.balance(_UniSwapExchangeContractAddress) - _value <= 0:
          revert with 0, 'SafeMath: division by zero'
      if eth.balance(_UniSwapExchangeContractAddress) - _value:
          return ((0 / eth.balance(_UniSwapExchangeContractAddress) - _value) + 1)
  else:
      if _value:
          if _value * ext_call.return_data[0] / _value != ext_call.return_data[0]:
              revert with 0, 32, 33, 0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, mem[261 len 31]
          if eth.balance(_UniSwapExchangeContractAddress) - _value <= 0:
              revert with 0, 'SafeMath: division by zero'
          if eth.balance(_UniSwapExchangeContractAddress) - _value:
              return ((_value * ext_call.return_data[0] / eth.balance(_UniSwapExchangeContractAddress) - _value) + 1)
  revert

def getExpectedReturn(uint256 eth): # not payable
  require calldata.size - 4 >= 32
  mem[96] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
  mem[100] = address(ETH_TOKEN_ADDRESS)
  mem[132] = address(DAI_TOKEN_ADDRESS)
  mem[164] = eth
  mem[196] = 1
  mem[228] = 0
  require ext_code.size(oneSplitInterfaceAddress)
  static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
          gas gas_remaining wei
         args 0, uint32(stor57), address(DAI_TOKEN_ADDRESS), eth, 1, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[96 len return_data.size] = ext_call.return_data[0 len return_data.size]
  mem[64] = ceil32(return_data.size) + 96
  require return_data.size >= 64
  require uint32(stor57), Mask(224, 0, stor56) <= unknown10000000()
  require uint32(stor57), Mask(224, 0, stor56) + 32 <= return_data.size
  require mem[uint32(stor57), Mask(224, 0, stor56) + 96] <= unknown10000000() and uint32(stor57), Mask(224, 0, stor56) + (32 * mem[uint32(stor57), Mask(224, 0, stor56) + 96]) + 32 <= return_data.size
  return mem[96 len 4], Mask(224, 0, stor57)

def initialize(): # not payable
  if uint8(stor0.field_8):
      uint8(stor51.field_0) = 0
      owner = caller
      uniSwapFactoryAddress = 0xc0a47dfe034b400b47bdad5fecda2621de6c4d95
      NEWDAI_TOKEN_ADDRESS = 0x6b175474e89094c44da98b954eedeac495271d0f
      address(COMPOUND_TOKEN_ADDRESS) = 0x5d3a536e4d6dbd6114cc1ead35777bab948e3643
      oneSplitInterfaceAddress = 0xd010b65120e027419586216d25bf86c2c24fcc4a
      ONESPLIT_ADDRESS = 0xd010b65120e027419586216d25bf86c2c24fcc4a
      address(DAI_TOKEN_ADDRESS) = 0x6b175474e89094c44da98b954eedeac495271d0f
      address(ETH_TOKEN_ADDRESS) = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
  else:
      if ext_code.size(this.address):
          if uint8(stor0.field_0):
              revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                          32,
                          46,
                          0x64436f6e747261637420696e7374616e63652068617320616c7265616479206265656e20696e697469616c697a65,
                          mem[210 len 18]
      if uint8(stor0.field_8):
          uint8(stor51.field_0) = 0
          owner = caller
          uniSwapFactoryAddress = 0xc0a47dfe034b400b47bdad5fecda2621de6c4d95
          NEWDAI_TOKEN_ADDRESS = 0x6b175474e89094c44da98b954eedeac495271d0f
          address(COMPOUND_TOKEN_ADDRESS) = 0x5d3a536e4d6dbd6114cc1ead35777bab948e3643
          oneSplitInterfaceAddress = 0xd010b65120e027419586216d25bf86c2c24fcc4a
          ONESPLIT_ADDRESS = 0xd010b65120e027419586216d25bf86c2c24fcc4a
          address(DAI_TOKEN_ADDRESS) = 0x6b175474e89094c44da98b954eedeac495271d0f
          address(ETH_TOKEN_ADDRESS) = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
      else:
          Mask(248, 0, stor0.field_8) = 1
          uint8(stor0.field_0) = 1
          uint8(stor51.field_0) = 0
          owner = caller
          uniSwapFactoryAddress = 0xc0a47dfe034b400b47bdad5fecda2621de6c4d95
          NEWDAI_TOKEN_ADDRESS = 0x6b175474e89094c44da98b954eedeac495271d0f
          address(COMPOUND_TOKEN_ADDRESS) = 0x5d3a536e4d6dbd6114cc1ead35777bab948e3643
          oneSplitInterfaceAddress = 0xd010b65120e027419586216d25bf86c2c24fcc4a
          ONESPLIT_ADDRESS = 0xd010b65120e027419586216d25bf86c2c24fcc4a
          address(DAI_TOKEN_ADDRESS) = 0x6b175474e89094c44da98b954eedeac495271d0f
          address(ETH_TOKEN_ADDRESS) = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
          Mask(248, 0, stor0.field_8) = 0

def getReturn(address src, address dst, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require ext_code.size(dst)
  static call dst.balanceOf(address account) with:
          gas gas_remaining wei
         args src
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(src)
  static call src.totalSupply() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not amount:
      if ext_call.return_data[0] <= 0:
          revert with 0, 'SafeMath: division by zero'
      require ext_call.return_data[0]
      if not amount:
          if ext_call.return_data[0] <= 0:
              revert with 0, 'SafeMath: division by zero'
          require ext_call.return_data[0]
          require ext_code.size(src)
          static call src.getTokenToEthInputPrice(uint256 tokens_sold) with:
                  gas gas_remaining wei
                 args (0 / ext_call.return_data[0])
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] + (0 / ext_call.return_data[0]) < ext_call.return_data[0]:
              revert with 0, 'SafeMath: addition overflow'
          return ext_call.return_data[0] + (0 / ext_call.return_data[0]), 0 / ext_call.return_data[0], 0 / ext_call.return_data[0]
      require amount
      if amount * ext_call.return_data[0] / amount != ext_call.return_data[0]:
          revert with 0, 32, 33, 0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, mem[261 len 31]
      if ext_call.return_data[0] <= 0:
          revert with 0, 'SafeMath: division by zero'
      require ext_call.return_data[0]
      require ext_code.size(src)
      static call src.getTokenToEthInputPrice(uint256 tokens_sold) with:
              gas gas_remaining wei
             args (amount * ext_call.return_data[0] / ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0] + (0 / ext_call.return_data[0]) < ext_call.return_data[0]:
          revert with 0, 'SafeMath: addition overflow'
      return ext_call.return_data[0] + (0 / ext_call.return_data[0]), 
             0 / ext_call.return_data[0],
             amount * ext_call.return_data[0] / ext_call.return_data[0]
  require amount
  if amount * eth.balance(src) / amount != eth.balance(src):
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  33,
                  0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                  mem[197 len 31]
  if ext_call.return_data[0] <= 0:
      revert with 0, 'SafeMath: division by zero'
  require ext_call.return_data[0]
  if not amount:
      if ext_call.return_data[0] <= 0:
          revert with 0, 'SafeMath: division by zero'
      require ext_call.return_data[0]
      require ext_code.size(src)
      static call src.getTokenToEthInputPrice(uint256 tokens_sold) with:
              gas gas_remaining wei
             args (0 / ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0] + (amount * eth.balance(src) / ext_call.return_data[0]) < ext_call.return_data[0]:
          revert with 0, 'SafeMath: addition overflow'
      return ext_call.return_data[0] + (amount * eth.balance(src) / ext_call.return_data[0]), 
             amount * eth.balance(src) / ext_call.return_data[0],
             0 / ext_call.return_data[0]
  require amount
  if amount * ext_call.return_data[0] / amount != ext_call.return_data[0]:
      revert with 0, 32, 33, 0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, mem[261 len 31]
  if ext_call.return_data[0] <= 0:
      revert with 0, 'SafeMath: division by zero'
  require ext_call.return_data[0]
  require ext_code.size(src)
  static call src.getTokenToEthInputPrice(uint256 tokens_sold) with:
          gas gas_remaining wei
         args (amount * ext_call.return_data[0] / ext_call.return_data[0])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] + (amount * eth.balance(src) / ext_call.return_data[0]) < ext_call.return_data[0]:
      revert with 0, 'SafeMath: addition overflow'
  return ext_call.return_data[0] + (amount * eth.balance(src) / ext_call.return_data[0]), 
         amount * eth.balance(src) / ext_call.return_data[0],
         amount * ext_call.return_data[0] / ext_call.return_data[0]

def Redeem(address _addr, uint256 _value): # not payable
  require calldata.size - 4 >= 64
  if uint8(stor51.field_0):
      return 0
  require ext_code.size(uniSwapFactoryAddress)
  static call uniSwapFactoryAddress.getExchange(address _token) with:
          gas gas_remaining wei
         args address(COMPOUND_TOKEN_ADDRESS)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).balanceOf(address account) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] < _value:
      revert with 0, 'insufficient balance'
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).allowance(address owner, address spender) with:
          gas gas_remaining wei
         args caller, this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] < _value:
      revert with 0, 'insufficient allowance'
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  call address(ext_call.return_data[0]).transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 'transfer of uni failed'
  if ext_call.return_data[0] <= ext_call.return_data[0]:
      revert with 0, 'insufficient uni balance'
  require ext_code.size(address(ext_call.return_data[0]))
  call address(ext_call.return_data[0]).approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args address(ext_call.return_data[0]), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if block.timestamp + 1800 < block.timestamp:
      revert with 0, 'SafeMath: addition overflow'
  require ext_code.size(address(ext_call.return_data[0]))
  call address(ext_call.return_data[0]).removeLiquidity(uint256 amount, uint256 min_eth, uint256 min_tokens, uint256 deadline) with:
       gas gas_remaining wei
      args 0, uint32(_value), 1, 1, block.timestamp + 1800
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
  call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args ONESPLIT_ADDRESS, ext_call.return_data[32]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  mem[96] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
  mem[100] = address(COMPOUND_TOKEN_ADDRESS)
  mem[132] = address(ETH_TOKEN_ADDRESS)
  mem[164] = ext_call.return_data[32]
  mem[196] = 1
  mem[228] = 0
  require ext_code.size(oneSplitInterfaceAddress)
  static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
          gas gas_remaining wei
         args 0, ext_call.return_data[32], uint32(stor57), ext_call.return_data[32], 1, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[96 len return_data.size] = ext_call.return_data[0 len return_data.size]
  mem[64] = ceil32(return_data.size) + 96
  require return_data.size >= 64
  require uint32(stor55), Mask(224, 0, stor57) <= unknown10000000()
  require uint32(stor55), Mask(224, 0, stor57) + 32 <= return_data.size
  require mem[uint32(stor55), Mask(224, 0, stor57) + 96] <= unknown10000000() and uint32(stor55), Mask(224, 0, stor57) + (32 * mem[uint32(stor55), Mask(224, 0, stor57) + 96]) + 32 <= return_data.size
  require ext_code.size(oneSplitInterfaceAddress)
  call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
       gas gas_remaining wei
      args address(COMPOUND_TOKEN_ADDRESS), address(ETH_TOKEN_ADDRESS), ext_call.return_data[32], mem[96 len 4], Mask(224, 0, stor55), 1, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
  call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args ONESPLIT_ADDRESS, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] + mem[96 len 4], Mask(224, 0, stor55) < ext_call.return_data[0]:
      revert with 0, 'SafeMath: addition overflow'
  call _addr with:
     value ext_call.return_data[0] + mem[96 len 4], Mask(224, 0, stor55) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return (ext_call.return_data[0] + mem[96 len 4], Mask(224, 0, stor55))

def _fallback(?) payable: # default function
  if owner != caller:
      if not uint8(stor51.field_0):
          require ext_code.size(uniSwapFactoryAddress)
          static call uniSwapFactoryAddress.getExchange(address _token) with:
                  gas gas_remaining wei
                 args address(COMPOUND_TOKEN_ADDRESS)
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if not call.value:
              mem[96] = 26
              mem[128] = 'SafeMath: division by zero'
              mem[160] = 30
              mem[192] = 'SafeMath: subtraction overflow'
              if 0 > call.value:
                  revert with 0, 'SafeMath: subtraction overflow'
              mem[224] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
              mem[228] = address(ETH_TOKEN_ADDRESS)
              mem[260] = address(DAI_TOKEN_ADDRESS)
              mem[292] = 0
              mem[324] = 1
              mem[356] = 0
              require ext_code.size(oneSplitInterfaceAddress)
              static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
                      gas gas_remaining wei
                     args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 0, 1, 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              mem[224 len return_data.size] = ext_call.return_data[0 len return_data.size]
              mem[64] = ceil32(return_data.size) + 224
              require return_data.size >= 64
              require uint32(stor57), Mask(224, 0, stor56) <= unknown10000000()
              require uint32(stor57), Mask(224, 0, stor56) + 32 <= return_data.size
              require mem[uint32(stor57), Mask(224, 0, stor56) + 224] <= unknown10000000() and uint32(stor57), Mask(224, 0, stor56) + (32 * mem[uint32(stor57), Mask(224, 0, stor56) + 224]) + 32 <= return_data.size
              require ext_code.size(oneSplitInterfaceAddress)
              call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
                   gas gas_remaining wei
                  args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 0, mem[224 len 4], Mask(224, 0, stor57), 1, 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] <= 0:
                  revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
              if not ext_call.return_data[0]:
                  require ext_code.size(NEWDAI_TOKEN_ADDRESS)
                  call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                       gas gas_remaining wei
                      args address(COMPOUND_TOKEN_ADDRESS), 0
              else:
                  require ext_call.return_data[0]
                  if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                      revert with 0, 
                                  32,
                                  33,
                                  0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                                  Mask(248, 0, mem[224 len 4], Mask(224, 0, stor57))
                  require ext_code.size(NEWDAI_TOKEN_ADDRESS)
                  call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                       gas gas_remaining wei
                      args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0]
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
                   gas gas_remaining wei
                  args ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] <= 0:
                  revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
              log ERC20TokenHoldingsOnConversionDaiChai(uint256 =ext_call.return_data[0])
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(ext_call.return_data[0]), ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if call.value > eth.balance(ext_call.return_data[0]):
                  revert with 0, 'SafeMath: subtraction overflow'
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                      gas gas_remaining wei
                     args address(ext_call.return_data[0])
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if not call.value:
                  if eth.balance(ext_call.return_data[0]) - call.value <= 0:
                      revert with 0, 'SafeMath: division by zero'
                  require eth.balance(ext_call.return_data[0]) - call.value
                  if block.timestamp + 1800 < block.timestamp:
                      revert with 0, 'SafeMath: addition overflow'
                  require ext_code.size(address(ext_call.return_data[0]))
                  call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
                     value call.value wei
                       gas gas_remaining wei
                      args 1, (0 / eth.balance(ext_call.return_data[0]) - call.value) + 1, block.timestamp + 1800
              else:
                  require call.value
                  if call.value * ext_call.return_data[0] / call.value != ext_call.return_data[0]:
                      revert with 0, 'nSafeMath: multiplication overflo'
                  if eth.balance(ext_call.return_data[0]) - call.value <= 0:
                      revert with 0, 'SafeMath: division by zero'
                  require eth.balance(ext_call.return_data[0]) - call.value
                  if block.timestamp + 1800 < block.timestamp:
                      revert with 0, 'SafeMath: addition overflow'
                  require ext_code.size(address(ext_call.return_data[0]))
                  call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
                     value call.value wei
                       gas gas_remaining wei
                      args 1, (call.value * ext_call.return_data[0] / eth.balance(ext_call.return_data[0]) - call.value) + 1, block.timestamp + 1800
          else:
              require call.value
              if 505 * call.value / call.value != 505:
                  revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                              32,
                              33,
                              0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                              mem[197 len 31]
              mem[96] = 26
              mem[128] = 'SafeMath: division by zero'
              mem[160] = 30
              mem[192] = 'SafeMath: subtraction overflow'
              if 505 * call.value / 1000 > call.value:
                  revert with 0, 'SafeMath: subtraction overflow'
              mem[224] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
              mem[228] = address(ETH_TOKEN_ADDRESS)
              mem[260] = address(DAI_TOKEN_ADDRESS)
              mem[292] = 505 * call.value / 1000
              mem[324] = 1
              mem[356] = 0
              require ext_code.size(oneSplitInterfaceAddress)
              static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
                      gas gas_remaining wei
                     args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 505 * call.value / 1000, 1, 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              mem[224 len return_data.size] = ext_call.return_data[0 len return_data.size]
              mem[64] = ceil32(return_data.size) + 224
              require return_data.size >= 64
              require uint32(stor57), Mask(224, 0, stor56) <= unknown10000000()
              require uint32(stor57), Mask(224, 0, stor56) + 32 <= return_data.size
              require mem[uint32(stor57), Mask(224, 0, stor56) + 224] <= unknown10000000() and uint32(stor57), Mask(224, 0, stor56) + (32 * mem[uint32(stor57), Mask(224, 0, stor56) + 224]) + 32 <= return_data.size
              require ext_code.size(oneSplitInterfaceAddress)
              call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
                 value 505 * call.value / 1000 wei
                   gas gas_remaining wei
                  args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 505 * call.value / 1000, mem[224 len 4], Mask(224, 0, stor57), 1, 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] <= 0:
                  revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
              if not ext_call.return_data[0]:
                  require ext_code.size(NEWDAI_TOKEN_ADDRESS)
                  call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                       gas gas_remaining wei
                      args address(COMPOUND_TOKEN_ADDRESS), 0
              else:
                  require ext_call.return_data[0]
                  if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                      revert with 0, 
                                  32,
                                  33,
                                  0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                                  Mask(248, 0, mem[224 len 4], Mask(224, 0, stor57))
                  require ext_code.size(NEWDAI_TOKEN_ADDRESS)
                  call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                       gas gas_remaining wei
                      args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0]
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
                   gas gas_remaining wei
                  args ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] <= 0:
                  revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
              log ERC20TokenHoldingsOnConversionDaiChai(uint256 =ext_call.return_data[0])
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(ext_call.return_data[0]), ext_call.return_data[0]
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if call.value - (505 * call.value / 1000) > eth.balance(ext_call.return_data[0]):
                  revert with 0, 'SafeMath: subtraction overflow'
              require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
              static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                      gas gas_remaining wei
                     args address(ext_call.return_data[0])
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if not call.value - (505 * call.value / 1000):
                  if eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000) <= 0:
                      revert with 0, 'SafeMath: division by zero'
                  require eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)
                  if block.timestamp + 1800 < block.timestamp:
                      revert with 0, 'SafeMath: addition overflow'
                  require ext_code.size(address(ext_call.return_data[0]))
                  call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
                     value call.value - (505 * call.value / 1000) wei
                       gas gas_remaining wei
                      args 1, (0 / eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)) + 1, block.timestamp + 1800
              else:
                  require call.value - (505 * call.value / 1000)
                  if (call.value * ext_call.return_data[0]) - (505 * call.value / 1000 * ext_call.return_data[0]) / call.value - (505 * call.value / 1000) != ext_call.return_data[0]:
                      revert with 0, 'nSafeMath: multiplication overflo'
                  if eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000) <= 0:
                      revert with 0, 'SafeMath: division by zero'
                  require eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)
                  if block.timestamp + 1800 < block.timestamp:
                      revert with 0, 'SafeMath: addition overflow'
                  require ext_code.size(address(ext_call.return_data[0]))
                  call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
                     value call.value - (505 * call.value / 1000) wei
                       gas gas_remaining wei
                      args 1, ((call.value * ext_call.return_data[0]) - (505 * call.value / 1000 * ext_call.return_data[0]) / eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)) + 1, block.timestamp + 1800
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
               gas gas_remaining wei
              args address(ext_call.return_data[0]), 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(ext_call.return_data[0]))
          static call address(ext_call.return_data[0]).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log LiquidityTokens(uint256 =ext_call.return_data[0])
          require ext_code.size(address(ext_call.return_data[0]))
          call address(ext_call.return_data[0]).transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32

def LetsInvest(address _towhomtoissue, uint256 _minReturn) payable: 
  require calldata.size - 4 >= 64
  if uint8(stor51.field_0):
      return 0
  require ext_code.size(uniSwapFactoryAddress)
  static call uniSwapFactoryAddress.getExchange(address _token) with:
          gas gas_remaining wei
         args address(COMPOUND_TOKEN_ADDRESS)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not call.value:
      mem[96] = 26
      mem[128] = 'SafeMath: division by zero'
      mem[160] = 30
      mem[192] = 'SafeMath: subtraction overflow'
      if 0 > call.value:
          revert with 0, 'SafeMath: subtraction overflow'
      if _minReturn:
          require ext_code.size(oneSplitInterfaceAddress)
          call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
               gas gas_remaining wei
              args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 0, _minReturn, 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(NEWDAI_TOKEN_ADDRESS)
          static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, _minReturn)
          if not ext_call.return_data[0]:
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
          else:
              require ext_call.return_data[0]
              if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                  revert with 0, 32, 33, 0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, Mask(248, 0, _minReturn)
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, _minReturn)
      else:
          mem[224] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
          mem[228] = address(ETH_TOKEN_ADDRESS)
          mem[260] = address(DAI_TOKEN_ADDRESS)
          mem[292] = 0
          mem[324] = 1
          mem[356] = 0
          require ext_code.size(oneSplitInterfaceAddress)
          static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
                  gas gas_remaining wei
                 args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 0, 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[224 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = ceil32(return_data.size) + 224
          require return_data.size >= 64
          require uint32(stor57), Mask(224, 0, stor56) <= unknown10000000()
          require uint32(stor57), Mask(224, 0, stor56) + 32 <= return_data.size
          require mem[uint32(stor57), Mask(224, 0, stor56) + 224] <= unknown10000000() and uint32(stor57), Mask(224, 0, stor56) + (32 * mem[uint32(stor57), Mask(224, 0, stor56) + 224]) + 32 <= return_data.size
          require ext_code.size(oneSplitInterfaceAddress)
          call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
               gas gas_remaining wei
              args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 0, mem[224 len 4], Mask(224, 0, stor57), 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(NEWDAI_TOKEN_ADDRESS)
          static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
          if not ext_call.return_data[0]:
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
          else:
              require ext_call.return_data[0]
              if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                  revert with 0, 
                              32,
                              33,
                              0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                              Mask(248, 0, mem[224 len 4], Mask(224, 0, stor57))
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
      ('gt', ('ext_call.return_data', 0, 32), 0)
      log ERC20TokenHoldingsOnConversionDaiChai(uint256 =ext_call.return_data[0])
      require ext_code.size(NEWDAI_TOKEN_ADDRESS)
      call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args address(COMPOUND_TOKEN_ADDRESS), 0
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
      call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0]), ext_call.return_data[0]
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if call.value > eth.balance(ext_call.return_data[0]):
          revert with 0, 'SafeMath: subtraction overflow'
      require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
      static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
              gas gas_remaining wei
             args address(ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if not call.value:
          if eth.balance(ext_call.return_data[0]) - call.value <= 0:
              revert with 0, 'SafeMath: division by zero'
          require eth.balance(ext_call.return_data[0]) - call.value
          if block.timestamp + 1800 < block.timestamp:
              revert with 0, 'SafeMath: addition overflow'
          require ext_code.size(address(ext_call.return_data[0]))
          call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
             value call.value wei
               gas gas_remaining wei
              args 1, (0 / eth.balance(ext_call.return_data[0]) - call.value) + 1, block.timestamp + 1800
      else:
          require call.value
          if call.value * ext_call.return_data[0] / call.value != ext_call.return_data[0]:
              revert with 0, 'nSafeMath: multiplication overflo'
          if eth.balance(ext_call.return_data[0]) - call.value <= 0:
              revert with 0, 'SafeMath: division by zero'
          require eth.balance(ext_call.return_data[0]) - call.value
          if block.timestamp + 1800 < block.timestamp:
              revert with 0, 'SafeMath: addition overflow'
          require ext_code.size(address(ext_call.return_data[0]))
          call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
             value call.value wei
               gas gas_remaining wei
              args 1, (call.value * ext_call.return_data[0] / eth.balance(ext_call.return_data[0]) - call.value) + 1, block.timestamp + 1800
  else:
      require call.value
      if 505 * call.value / call.value != 505:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                      32,
                      33,
                      0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                      mem[197 len 31]
      mem[96] = 26
      mem[128] = 'SafeMath: division by zero'
      mem[160] = 30
      mem[192] = 'SafeMath: subtraction overflow'
      if 505 * call.value / 1000 > call.value:
          revert with 0, 'SafeMath: subtraction overflow'
      if _minReturn:
          require ext_code.size(oneSplitInterfaceAddress)
          call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
             value 505 * call.value / 1000 wei
               gas gas_remaining wei
              args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 505 * call.value / 1000, _minReturn, 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(NEWDAI_TOKEN_ADDRESS)
          static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, _minReturn)
          if not ext_call.return_data[0]:
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
          else:
              require ext_call.return_data[0]
              if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                  revert with 0, 32, 33, 0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f, Mask(248, 0, _minReturn)
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, _minReturn)
      else:
          mem[224] = 0x85e2c5b00000000000000000000000000000000000000000000000000000000
          mem[228] = address(ETH_TOKEN_ADDRESS)
          mem[260] = address(DAI_TOKEN_ADDRESS)
          mem[292] = 505 * call.value / 1000
          mem[324] = 1
          mem[356] = 0
          require ext_code.size(oneSplitInterfaceAddress)
          static call oneSplitInterfaceAddress.getExpectedReturn(address fromToken, address destToken, uint256 amount, uint256 parts, uint256 flags) with:
                  gas gas_remaining wei
                 args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 505 * call.value / 1000, 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[224 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = ceil32(return_data.size) + 224
          require return_data.size >= 64
          require uint32(stor57), Mask(224, 0, stor56) <= unknown10000000()
          require uint32(stor57), Mask(224, 0, stor56) + 32 <= return_data.size
          require mem[uint32(stor57), Mask(224, 0, stor56) + 224] <= unknown10000000() and uint32(stor57), Mask(224, 0, stor56) + (32 * mem[uint32(stor57), Mask(224, 0, stor56) + 224]) + 32 <= return_data.size
          require ext_code.size(oneSplitInterfaceAddress)
          call oneSplitInterfaceAddress.goodSwap(address fromToken, address toToken, uint256 amount, uint256 minReturn, uint256 parts, uint256 disableFlags) with:
             value 505 * call.value / 1000 wei
               gas gas_remaining wei
              args address(ETH_TOKEN_ADDRESS), address(DAI_TOKEN_ADDRESS), 505 * call.value / 1000, mem[224 len 4], Mask(224, 0, stor57), 1, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require ext_code.size(NEWDAI_TOKEN_ADDRESS)
          static call NEWDAI_TOKEN_ADDRESS.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
          if not ext_call.return_data[0]:
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 0
          else:
              require ext_call.return_data[0]
              if 3 * ext_call.return_data[0] / ext_call.return_data[0] != 3:
                  revert with 0, 
                              32,
                              33,
                              0x6e536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f,
                              Mask(248, 0, mem[224 len 4], Mask(224, 0, stor57))
              require ext_code.size(NEWDAI_TOKEN_ADDRESS)
              call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
                   gas gas_remaining wei
                  args address(COMPOUND_TOKEN_ADDRESS), 3 * ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          call address(COMPOUND_TOKEN_ADDRESS).mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
          static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0] <= 0:
              revert with 0, 32, 40, 0x7774686520636f6e76657273696f6e20646964206e6f742068617070656e20617320706c616e6e65, Mask(192, 0, stor57)
      ('gt', ('ext_call.return_data', 0, 32), 0)
      log ERC20TokenHoldingsOnConversionDaiChai(uint256 =ext_call.return_data[0])
      require ext_code.size(NEWDAI_TOKEN_ADDRESS)
      call NEWDAI_TOKEN_ADDRESS.approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args address(COMPOUND_TOKEN_ADDRESS), 0
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
      call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args address(ext_call.return_data[0]), ext_call.return_data[0]
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if call.value - (505 * call.value / 1000) > eth.balance(ext_call.return_data[0]):
          revert with 0, 'SafeMath: subtraction overflow'
      require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
      static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
              gas gas_remaining wei
             args address(ext_call.return_data[0])
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if not call.value - (505 * call.value / 1000):
          if eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000) <= 0:
              revert with 0, 'SafeMath: division by zero'
          require eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)
          if block.timestamp + 1800 < block.timestamp:
              revert with 0, 'SafeMath: addition overflow'
          require ext_code.size(address(ext_call.return_data[0]))
          call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
             value call.value - (505 * call.value / 1000) wei
               gas gas_remaining wei
              args 1, (0 / eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)) + 1, block.timestamp + 1800
      else:
          require call.value - (505 * call.value / 1000)
          if (call.value * ext_call.return_data[0]) - (505 * call.value / 1000 * ext_call.return_data[0]) / call.value - (505 * call.value / 1000) != ext_call.return_data[0]:
              revert with 0, 'nSafeMath: multiplication overflo'
          if eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000) <= 0:
              revert with 0, 'SafeMath: division by zero'
          require eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)
          if block.timestamp + 1800 < block.timestamp:
              revert with 0, 'SafeMath: addition overflow'
          require ext_code.size(address(ext_call.return_data[0]))
          call address(ext_call.return_data[0]).addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) with:
             value call.value - (505 * call.value / 1000) wei
               gas gas_remaining wei
              args 1, ((call.value * ext_call.return_data[0]) - (505 * call.value / 1000 * ext_call.return_data[0]) / eth.balance(ext_call.return_data[0]) - call.value + (505 * call.value / 1000)) + 1, block.timestamp + 1800
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
  call address(COMPOUND_TOKEN_ADDRESS).approve(address spender, uint256 amount) with:
       gas gas_remaining wei
      args address(ext_call.return_data[0]), 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  log LiquidityTokens(uint256 =ext_call.return_data[0])
  require ext_code.size(address(ext_call.return_data[0]))
  call address(ext_call.return_data[0]).transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_towhomtoissue), ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
  static call address(COMPOUND_TOKEN_ADDRESS).balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(COMPOUND_TOKEN_ADDRESS))
  call address(COMPOUND_TOKEN_ADDRESS).transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_towhomtoissue), ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]


