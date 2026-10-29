# Palkeoramix decompiler. 

const MIN_AMOUNT_SCALE = 1
const MAX_AMOUNT_SCALE = 1000

def storage:
  stor0 is address at storage 0
  ensRegistryAddress is address at storage 1
  controllerNode is uint256 at storage 2
  tknContractAddress is address at storage 3
  stor4 is uint32 at storage 4
  cryptoFloatAddress is address at storage 4
  stor5 is uint32 at storage 5
  tokenHolderAddress is address at storage 5
  floatLocked is uint8 at storage 6 offset 160
  holderLocked is uint8 at storage 6 offset 168
  licenceDAOLocked is uint8 at storage 6 offset 176
  tknContractAddressLocked is uint8 at storage 6 offset 184
  licenceDAOAddress is address at storage 6
  licenceAmountScaled is uint256 at storage 7

def licenceDAO(): # not payable
  return licenceDAOAddress

def tokenHolder(): # not payable
  return address(tokenHolderAddress)

def ensRegistry(): # not payable
  return ensRegistryAddress

def tknContractAddressLocked(): # not payable
  return bool(tknContractAddressLocked)

def floatLocked(): # not payable
  return bool(floatLocked)

def tknContractAddress(): # not payable
  return tknContractAddress

def cryptoFloat(): # not payable
  return address(cryptoFloatAddress)

def licenceAmountScaled(): # not payable
  return licenceAmountScaled

def controllerNode(): # not payable
  return controllerNode

def licenceDAOLocked(): # not payable
  return bool(licenceDAOLocked)

def holderLocked(): # not payable
  return bool(holderLocked)

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def updateLicenceAmount(uint256 _newAmount): # not payable
  require calldata.size - 4 >= 32
  if licenceDAOAddress != caller:
      revert with 0, 'the sender isn't the DAO'
  if 1 > _newAmount:
      revert with 0, 'licence amount out of range'
  if _newAmount > 1000:
      revert with 0, 'licence amount out of range'
  licenceAmountScaled = _newAmount
  log UpdatedLicenceAmount(uint256 _newAmount=_newAmount)

def lockFloat(): # not payable
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  floatLocked = 1

def lockHolder(): # not payable
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  holderLocked = 1

def lockLicenceDAO(): # not payable
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  licenceDAOLocked = 1

def lockTKNContractAddress(): # not payable
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  tknContractAddressLocked = 1

def updateLicenceDAO(address _newDAO): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  if licenceDAOLocked:
      revert with 0, 'DAO is locked'
  licenceDAOAddress = _newDAO
  log UpdatedLicenceDAO(address _newDAO=_newDAO)

def updateTKNContractAddress(address _newTKN): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  if tknContractAddressLocked:
      revert with 0, 'TKN is locked'
  tknContractAddress = _newTKN
  log UpdatedTKNContractAddress(address _newTKN=_newTKN)

def updateFloat(address _newFloat): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  if floatLocked:
      revert with 0, 'float is locked'
  address(cryptoFloatAddress) = _newFloat
  log UpdatedCryptoFloat(address _newFloat=_newFloat)

def updateHolder(address _newHolder): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  if holderLocked:
      revert with 0, 'holder contract is locked'
  address(tokenHolderAddress) = _newHolder
  log UpdatedTokenHolder(address _newHolder=_newHolder)

def claim(address tokenAddress, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require ext_code.size(stor0)
  static call stor0.resolver(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).addr(bytes32 node) with:
          gas gas_remaining wei
         args controllerNode
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(address(ext_call.return_data[0]))
  static call address(ext_call.return_data[0]).isAdmin(address admin) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 32, 22, 0xfe73656e646572206973206e6f7420616e2061646d696e000000000000000000
  if not recipient:
      call tokenAddress with:
         value amount wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      if not ext_code.size(recipient):
          revert with 0, 'SafeERC20: call to non-contract'
      mem[196 len 64] = transfer(address recipient, uint256 amount), address(tokenAddress) << 64, 0, Mask(224, 32, amount) >> 32
      call recipient with:
           gas gas_remaining wei
          args Mask(224, 32, amount) << 224, mem[260 len 4]
      if not return_data.size:
          if not ext_call.success:
              revert with 0, 'SafeERC20: low-level call failed'
          if not transfer(address recipient, uint256 amount), address(tokenAddress) << 64:
              revert with 0, 32, 42, 0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565, mem[306 len 22]
      else:
          mem[228 len return_data.size] = ext_call.return_data[0 len return_data.size]
          if not ext_call.success:
              revert with 0, 'SafeERC20: low-level call failed'
          if return_data.size:
              require return_data.size >= 32
              if not mem[228]:
                  revert with 0, 
                              32,
                              42,
                              0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                              mem[ceil32(return_data.size) + 307 len 22]
  log Claimed(
        address _to=address(tokenAddress),
        address _asset=address(recipient),
        uint256 _amount=amount)

def load(address _asset, uint256 _amount) payable: 
  require calldata.size - 4 >= 64
  if tknContractAddress == _asset:
      if not ext_code.size(_asset):
          revert with 0, 'SafeERC20: call to non-contract'
      mem[228 len 96] = transferFrom(address sender, address recipient, uint256 amount), caller, address(cryptoFloatAddress), Mask(224, 32, _amount) >> 32
      mem[352 len 4] = uint32(_amount)
      call _asset with:
         funct uint32(stor4)
           gas gas_remaining wei
          args Mask(224, 32, _amount) << 480, mem[324 len 4]
      if not return_data.size:
          if not ext_call.success:
              revert with 0, 'SafeERC20: low-level call failed'
          if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
              revert with 0, 
                          32,
                          42,
                          0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                          mem[338 len 14],
                          uint32(_amount),
                          mem[356 len 4]
      else:
          mem[260 len return_data.size] = ext_call.return_data[0 len return_data.size]
          if not ext_call.success:
              revert with 0, 'SafeERC20: low-level call failed'
          if return_data.size:
              require return_data.size >= 32
              if not mem[260]:
                  revert with 0, 
                              32,
                              42,
                              0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                              mem[ceil32(return_data.size) + 339 len 22]
      log TransferredToCryptoFloat(
            address _from=caller,
            address _to=address(cryptoFloatAddress),
            address _asset=address(_asset),
            uint256 _amount=_amount)
  else:
      if not _amount:
          if licenceAmountScaled + 1000 <= 0:
              revert with 0, 'SafeMath: division by zero'
          require licenceAmountScaled + 1000
          if 0 / licenceAmountScaled + 1000 > _amount:
              revert with 0, 'SafeMath: subtraction overflow'
          if not _asset:
              if _amount != call.value:
                  revert with 0, 'ETH sent is not equal to amount'
              call address(tokenHolderAddress) with:
                 value _amount - (0 / licenceAmountScaled + 1000) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call address(cryptoFloatAddress) with:
                 value 0 / licenceAmountScaled + 1000 wei
                   gas 2300 * is_zero(value) wei
          else:
              if not ext_code.size(_asset):
                  revert with 0, 'SafeERC20: call to non-contract'
              mem[228 len 96] = transferFrom(address sender, address recipient, uint256 amount), caller, address(tokenHolderAddress), Mask(224, 32, _amount - (0 / licenceAmountScaled + 1000)) >> 32
              mem[352 len 4] = Mask(32, 64, _amount - (0 / licenceAmountScaled + 1000)) >> 64
              call _asset with:
                 funct uint32(stor5)
                   gas gas_remaining wei
                  args Mask(224, 32, _amount - (0 / licenceAmountScaled + 1000)) << 480, mem[324 len 4]
              if not return_data.size:
                  if not ext_call.success:
                      revert with 0, 'SafeERC20: low-level call failed'
                  if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                      revert with 0, 
                                  32,
                                  42,
                                  0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                  mem[338 len 14],
                                  Mask(32, 64, _amount - (0 / licenceAmountScaled + 1000)) >> 64,
                                  mem[356 len 4]
                  if not ext_code.size(_asset):
                      revert with 0, 'SafeERC20: call to non-contract'
                  mem[360 len 96] = 0, caller, address(cryptoFloatAddress), Mask(224, 32, 0 / licenceAmountScaled + 1000) >> 32
                  mem[484 len 4] = Mask(32, 64, 0 / licenceAmountScaled + 1000) >> 64
                  call _asset with:
                     funct uint32(stor4)
                       gas gas_remaining wei
                      args 0 / licenceAmountScaled + 1000, address(cryptoFloatAddress), Mask(224, 32, 0 / licenceAmountScaled + 1000) >> 32 >> 224, mem[456 len 4]
                  if not return_data.size:
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[470 len 14],
                                      Mask(32, 64, 0 / licenceAmountScaled + 1000) >> 64,
                                      mem[488 len 4]
                  else:
                      mem[392 len return_data.size] = ext_call.return_data[0 len return_data.size]
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if return_data.size:
                          require return_data.size >= 32
                          if not mem[392]:
                              revert with 0, 
                                          32,
                                          42,
                                          0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                          mem[ceil32(return_data.size) + 471 len 22]
              else:
                  mem[260 len return_data.size] = ext_call.return_data[0 len return_data.size]
                  if not ext_call.success:
                      revert with 0, 'SafeERC20: low-level call failed'
                  if return_data.size:
                      require return_data.size >= 32
                      if not mem[260]:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[ceil32(return_data.size) + 339 len 22]
                  if not ext_code.size(_asset):
                      revert with 0, 'SafeERC20: call to non-contract'
                  mem[ceil32(return_data.size) + 361 len 96] = 0, caller, address(cryptoFloatAddress), Mask(224, 32, 0 / licenceAmountScaled + 1000) >> 32
                  mem[ceil32(return_data.size) + 485 len 4] = Mask(32, 64, 0 / licenceAmountScaled + 1000) >> 64
                  call _asset with:
                     funct uint32(stor4)
                       gas gas_remaining wei
                      args 0 / licenceAmountScaled + 1000, address(cryptoFloatAddress), Mask(224, 32, 0 / licenceAmountScaled + 1000) >> 32 >> 224, mem[ceil32(return_data.size) + 457 len 4]
                  if not return_data.size:
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[ceil32(return_data.size) + 471 len 14],
                                      Mask(32, 64, 0 / licenceAmountScaled + 1000) >> 64,
                                      mem[ceil32(return_data.size) + 489 len 4]
                  else:
                      mem[ceil32(return_data.size) + 393 len return_data.size] = ext_call.return_data[0 len return_data.size]
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if return_data.size:
                          require return_data.size >= 32
                          if not mem[ceil32(return_data.size) + 393]:
                              revert with 0, 
                                          32,
                                          42,
                                          0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                          mem[(2 * ceil32(return_data.size)) + 472 len 22]
          log TransferredToTokenHolder(
                address _from=caller,
                address _to=address(tokenHolderAddress),
                address _asset=address(_asset),
                uint256 _amount=_amount - (0 / licenceAmountScaled + 1000))
          log TransferredToCryptoFloat(
                address _from=caller,
                address _to=address(cryptoFloatAddress),
                address _asset=address(_asset),
                uint256 _amount=0 / licenceAmountScaled + 1000)
      else:
          if 1000 * _amount / _amount != 1000:
              revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                          32,
                          33,
                          0x536166654d6174683a206d756c7469706c69636174696f6e206f766572666c6f00,
                          mem[197 len 31]
          if licenceAmountScaled + 1000 <= 0:
              revert with 0, 'SafeMath: division by zero'
          require licenceAmountScaled + 1000
          if 1000 * _amount / licenceAmountScaled + 1000 > _amount:
              revert with 0, 'SafeMath: subtraction overflow'
          if not _asset:
              if _amount != call.value:
                  revert with 0, 'ETH sent is not equal to amount'
              call address(tokenHolderAddress) with:
                 value _amount - (1000 * _amount / licenceAmountScaled + 1000) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call address(cryptoFloatAddress) with:
                 value 1000 * _amount / licenceAmountScaled + 1000 wei
                   gas 2300 * is_zero(value) wei
          else:
              if not ext_code.size(_asset):
                  revert with 0, 'SafeERC20: call to non-contract'
              mem[228 len 96] = transferFrom(address sender, address recipient, uint256 amount), caller, address(tokenHolderAddress), Mask(224, 32, _amount - (1000 * _amount / licenceAmountScaled + 1000)) >> 32
              mem[352 len 4] = Mask(32, 64, _amount - (1000 * _amount / licenceAmountScaled + 1000)) >> 64
              call _asset with:
                 funct uint32(stor5)
                   gas gas_remaining wei
                  args Mask(224, 32, _amount - (1000 * _amount / licenceAmountScaled + 1000)) << 480, mem[324 len 4]
              if not return_data.size:
                  if not ext_call.success:
                      revert with 0, 'SafeERC20: low-level call failed'
                  if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                      revert with 0, 
                                  32,
                                  42,
                                  0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                  mem[338 len 14],
                                  Mask(32, 64, _amount - (1000 * _amount / licenceAmountScaled + 1000)) >> 64,
                                  mem[356 len 4]
                  if not ext_code.size(_asset):
                      revert with 0, 'SafeERC20: call to non-contract'
                  mem[360 len 96] = 0, caller, address(cryptoFloatAddress), Mask(224, 32, 1000 * _amount / licenceAmountScaled + 1000) >> 32
                  mem[484 len 4] = Mask(32, 64, 1000 * _amount / licenceAmountScaled + 1000) >> 64
                  call _asset with:
                     funct uint32(stor4)
                       gas gas_remaining wei
                      args 1000 * _amount / licenceAmountScaled + 1000, address(cryptoFloatAddress), Mask(224, 32, 1000 * _amount / licenceAmountScaled + 1000) >> 32 >> 224, mem[456 len 4]
                  if not return_data.size:
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[470 len 14],
                                      Mask(32, 64, 1000 * _amount / licenceAmountScaled + 1000) >> 64,
                                      mem[488 len 4]
                  else:
                      mem[392 len return_data.size] = ext_call.return_data[0 len return_data.size]
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if return_data.size:
                          require return_data.size >= 32
                          if not mem[392]:
                              revert with 0, 
                                          32,
                                          42,
                                          0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                          mem[ceil32(return_data.size) + 471 len 22]
              else:
                  mem[260 len return_data.size] = ext_call.return_data[0 len return_data.size]
                  if not ext_call.success:
                      revert with 0, 'SafeERC20: low-level call failed'
                  if return_data.size:
                      require return_data.size >= 32
                      if not mem[260]:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[ceil32(return_data.size) + 339 len 22]
                  if not ext_code.size(_asset):
                      revert with 0, 'SafeERC20: call to non-contract'
                  mem[ceil32(return_data.size) + 361 len 96] = 0, caller, address(cryptoFloatAddress), Mask(224, 32, 1000 * _amount / licenceAmountScaled + 1000) >> 32
                  mem[ceil32(return_data.size) + 485 len 4] = Mask(32, 64, 1000 * _amount / licenceAmountScaled + 1000) >> 64
                  call _asset with:
                     funct uint32(stor4)
                       gas gas_remaining wei
                      args 1000 * _amount / licenceAmountScaled + 1000, address(cryptoFloatAddress), Mask(224, 32, 1000 * _amount / licenceAmountScaled + 1000) >> 32 >> 224, mem[ceil32(return_data.size) + 457 len 4]
                  if not return_data.size:
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if not transferFrom(address sender, address recipient, uint256 amount), Mask(224, 32, caller) >> 32:
                          revert with 0, 
                                      32,
                                      42,
                                      0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                      mem[ceil32(return_data.size) + 471 len 14],
                                      Mask(32, 64, 1000 * _amount / licenceAmountScaled + 1000) >> 64,
                                      mem[ceil32(return_data.size) + 489 len 4]
                  else:
                      mem[ceil32(return_data.size) + 393 len return_data.size] = ext_call.return_data[0 len return_data.size]
                      if not ext_call.success:
                          revert with 0, 'SafeERC20: low-level call failed'
                      if return_data.size:
                          require return_data.size >= 32
                          if not mem[ceil32(return_data.size) + 393]:
                              revert with 0, 
                                          32,
                                          42,
                                          0x775361666545524332303a204552433230206f7065726174696f6e20646964206e6f7420737563636565,
                                          mem[(2 * ceil32(return_data.size)) + 472 len 22]
          log TransferredToTokenHolder(
                address _from=caller,
                address _to=address(tokenHolderAddress),
                address _asset=address(_asset),
                uint256 _amount=_amount - (1000 * _amount / licenceAmountScaled + 1000))
          log TransferredToCryptoFloat(
                address _from=caller,
                address _to=address(cryptoFloatAddress),
                address _asset=address(_asset),
                uint256 _amount=1000 * _amount / licenceAmountScaled + 1000)


