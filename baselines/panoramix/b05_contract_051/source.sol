# Palkeoramix decompiler. 

def storage:
  ethAddr is address at storage 0
  daiAddr is address at storage 1
  usdcAddr is address at storage 2
  registryAddress is address at storage 3
  comptrollerAddr is address at storage 4
  stor5 is mapping of uint8 at storage 5
  adminOneAddress is address at storage 6
  adminTwoAddress is address at storage 7
  cEthAddress is address at storage 8
  cDaiAddress is address at storage 9
  cUsdcAddress is address at storage 10
  deposits is mapping of uint256 at storage 11
  totalDeposits is mapping of uint256 at storage 12

def adminTwo(): # not payable
  return adminTwoAddress

def comptrollerAddr(): # not payable
  return comptrollerAddr

def daiAddr(): # not payable
  return daiAddr

def registry(): # not payable
  return registryAddress

def deposits(address _param1, address _param2): # not payable
  require calldata.size - 4 >= 64
  return deposits[_param1][_param2]

def usdcAddr(): # not payable
  return usdcAddr

def cDai(): # not payable
  return cDaiAddress

def cEth(): # not payable
  return cEthAddress

def ethAddr(): # not payable
  return ethAddr

def cUsdc(): # not payable
  return cUsdcAddress

def adminOne(): # not payable
  return adminOneAddress

def totalDeposits(address _param1): # not payable
  require calldata.size - 4 >= 32
  return totalDeposits[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def exitMarket(address cTokenAddress): # not payable
  require calldata.size - 4 >= 32
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  require ext_code.size(comptrollerAddr)
  call comptrollerAddr.exitMarket(address cTokenAddress) with:
       gas gas_remaining wei
      args cTokenAddress
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def depositCTkn(address ctknAddr, uint256 amt): # not payable
  require calldata.size - 4 >= 64
  require ext_code.size(ctknAddr)
  call ctknAddr.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), amt
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 'Nothing to deposit'
  deposits[caller][address(ctknAddr)] += amt
  totalDeposits[address(ctknAddr)] += amt
  log LogDepositCToken(
        address ctknAddr=address(ctknAddr),
        uint256 amt=amt)

def setApproval(address erc20, uint256 srcAmt, address to): # not payable
  require calldata.size - 4 >= 96
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  require ext_code.size(erc20)
  static call erc20.allowance(address owner, address spender) with:
          gas gas_remaining wei
         args address(this.address), to
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if srcAmt > ext_call.return_data[0]:
      require ext_code.size(erc20)
      call erc20.approve(address spender, uint256 amount) with:
           gas gas_remaining wei
          args address(to), -1
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]

def collectCTokens(address ctkn): # not payable
  require calldata.size - 4 >= 32
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  require ext_code.size(ctkn)
  static call ctkn.balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if totalDeposits[address(ctkn)] > ext_call.return_data[0]:
      revert with 0, 'SafeMath: subtraction overflow'
  require ext_code.size(ctkn)
  call ctkn.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, ext_call.return_data[0] - totalDeposits[address(ctkn)]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      revert with 0, 'CToken Transfer failed'

def collectTokens(address token): # not payable
  require calldata.size - 4 >= 32
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  require not stor5[address(token)]
  if token == ethAddr:
      call caller with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      require ext_code.size(token)
      static call token.balanceOf(address account) with:
              gas gas_remaining wei
             args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(token)
      call token.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, ext_call.return_data[0]
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if not ext_call.return_data[0]:
          revert with 0, 'Transfer failed'

def withdrawCTkn(address ctknAddr, uint256 amt): # not payable
  require calldata.size - 4 >= 64
  if not deposits[caller][address(ctknAddr)]:
      revert with 0, 'Nothing to Withdraw'
  require ext_code.size(ctknAddr)
  if amt < deposits[caller][address(ctknAddr)]:
      call ctknAddr.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, amt
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
      deposits[caller][address(ctknAddr)] -= amt
      totalDeposits[address(ctknAddr)] -= amt
      log LogWithdrawCToken(
            address ctknAddr=address(ctknAddr),
            uint256 amt=amt)
  else:
      call ctknAddr.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, deposits[caller][address(ctknAddr)]
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
      deposits[caller][address(ctknAddr)] = 0
      totalDeposits[address(ctknAddr)] -= deposits[caller][address(ctknAddr)]
      log LogWithdrawCToken(
            address ctknAddr=address(ctknAddr),
            uint256 amt=deposits[caller][address(ctknAddr)])

def mintCollectedTkns(address tknAddr, address ctknAddr, uint256 tknAmt) payable: 
  require calldata.size - 4 >= 96
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  if tknAmt > 0:
      if tknAddr == ethAddr:
          require eth.balance(this.address) >= tknAmt
          require ext_code.size(ctknAddr)
          call ctknAddr.mint() with:
             value eth.balance(this.address) wei
               gas gas_remaining wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require eth.balance(this.address) != eth.balance(this.address)
          log LogMintTknBack(
                address tknAddr=address(tknAddr),
                address ctknAddr=address(ctknAddr),
                uint256 amt=eth.balance(this.address))
      else:
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] >= tknAmt
          require ext_code.size(ctknAddr)
          call ctknAddr.mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
          log LogMintTknBack(
                address tknAddr=address(tknAddr),
                address ctknAddr=address(ctknAddr),
                uint256 amt=ext_call.return_data[0])

def enterMarket(address[] cTknAddrArr): # not payable
  require calldata.size - 4 >= 32
  require cTknAddrArr <= unknown10000000()
  require cTknAddrArr + 36 <= calldata.size
  require cTknAddrArr.length <= unknown10000000() and cTknAddrArr + (32 * cTknAddrArr.length) + 36 <= calldata.size
  mem[128 len 32 * cTknAddrArr.length] = call.data[cTknAddrArr + 36 len 32 * cTknAddrArr.length]
  if adminOneAddress != caller:
      if adminTwoAddress != caller:
          revert with 0, 'Not admin address'
  mem[(32 * cTknAddrArr.length) + 128] = 0xc299823800000000000000000000000000000000000000000000000000000000
  mem[(32 * cTknAddrArr.length) + 132] = 32
  mem[(32 * cTknAddrArr.length) + 164] = cTknAddrArr.length
  mem[(32 * cTknAddrArr.length) + 196 len floor32(cTknAddrArr.length)] = call.data[cTknAddrArr + 36 len floor32(cTknAddrArr.length)]
  require ext_code.size(comptrollerAddr)
  call comptrollerAddr.enterMarkets(address[] cTokens) with:
       gas gas_remaining wei
      args mem[(32 * cTknAddrArr.length) + 132 len (96 * cTknAddrArr.length) + 64]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[(32 * cTknAddrArr.length) + 128 len return_data.size] = ext_call.return_data[0 len return_data.size]
  mem[64] = (32 * cTknAddrArr.length) + ceil32(return_data.size) + 128
  require return_data.size >= 32
  require mem[(32 * cTknAddrArr.length) + 128 len 4], 0 <= unknown10000000()
  require mem[(32 * cTknAddrArr.length) + 128 len 4], 0 + 32 <= return_data.size
  require mem[mem[(32 * cTknAddrArr.length) + 128 len 4], 0 + (32 * cTknAddrArr.length) + 128] <= unknown10000000() and mem[(32 * cTknAddrArr.length) + 128 len 4], 0 + (32 * mem[mem[(32 * cTknAddrArr.length) + 128 len 4], 0 + (32 * cTknAddrArr.length) + 128]) + 32 <= return_data.size

def payBorrowBack(address tknAddr, address ctknAddr, uint256 tknAmt) payable: 
  require calldata.size - 4 >= 96
  require ext_code.size(caller)
  static call caller.owner() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(registryAddress)
  static call registryAddress.proxies(address ) with:
          gas gas_remaining wei
         args address(ext_call.return_data[0])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      revert with 0, 'not-user-wallet'
  if ext_call.return_data[12 len 20] != caller:
      revert with 0, 'not-wallet-owner'
  if tknAmt > 0:
      require ext_code.size(ctknAddr)
      call ctknAddr.borrowBalanceCurrent(address account) with:
           gas gas_remaining wei
          args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if tknAddr == ethAddr:
          require eth.balance(this.address) != eth.balance(this.address)
      else:
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(ctknAddr)
          call ctknAddr.repayBorrow(uint256 repayAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
      log LogPayBorrowBack(
            address tknAddr=address(tknAddr),
            address ctknAddr=address(ctknAddr),
            uint256 amt=ext_call.return_data[0])

def mintTknBack(address tknAddr, address ctknAddr, uint256 tknAmt) payable: 
  require calldata.size - 4 >= 96
  require ext_code.size(caller)
  static call caller.owner() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(registryAddress)
  static call registryAddress.proxies(address ) with:
          gas gas_remaining wei
         args address(ext_call.return_data[0])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      revert with 0, 'not-user-wallet'
  if ext_call.return_data[12 len 20] != caller:
      revert with 0, 'not-wallet-owner'
  if tknAmt > 0:
      if tknAddr == ethAddr:
          require eth.balance(this.address) >= tknAmt
          require ext_code.size(ctknAddr)
          call ctknAddr.mint() with:
             value eth.balance(this.address) wei
               gas gas_remaining wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require eth.balance(this.address) != eth.balance(this.address)
          log LogMintTknBack(
                address tknAddr=address(tknAddr),
                address ctknAddr=address(ctknAddr),
                uint256 amt=eth.balance(this.address))
      else:
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] >= tknAmt
          require ext_code.size(ctknAddr)
          call ctknAddr.mint(uint256 _mintAmount) with:
               gas gas_remaining wei
              args ext_call.return_data[0]
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
          log LogMintTknBack(
                address tknAddr=address(tknAddr),
                address ctknAddr=address(ctknAddr),
                uint256 amt=ext_call.return_data[0])

def borrowTknAndTransfer(address tknAddr, address ctknAddr, uint256 tknAmt): # not payable
  require calldata.size - 4 >= 96
  require ext_code.size(caller)
  static call caller.owner() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(registryAddress)
  static call registryAddress.proxies(address ) with:
          gas gas_remaining wei
         args address(ext_call.return_data[0])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      revert with 0, 'not-user-wallet'
  if ext_call.return_data[12 len 20] != caller:
      revert with 0, 'not-wallet-owner'
  if tknAmt > 0:
      if tknAddr == ethAddr:
          require ext_code.size(ctknAddr)
          call ctknAddr.borrow(uint256 borrowAmount) with:
               gas gas_remaining wei
              args tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require eth.balance(this.address) != eth.balance(this.address)
          call caller with:
             value tknAmt wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      else:
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(ctknAddr)
          call ctknAddr.borrow(uint256 borrowAmount) with:
               gas gas_remaining wei
              args tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
          require ext_code.size(tknAddr)
          call tknAddr.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
      log LogBorrowTknAndTransfer(
            address tknAddr=address(tknAddr),
            address ctknAddr=address(ctknAddr),
            uint256 amt=tknAmt)

def redeemTknAndTransfer(address tknAddr, address ctknAddr, uint256 tknAmt): # not payable
  require calldata.size - 4 >= 96
  require ext_code.size(caller)
  static call caller.owner() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(registryAddress)
  static call registryAddress.proxies(address ) with:
          gas gas_remaining wei
         args address(ext_call.return_data[0])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      revert with 0, 'not-user-wallet'
  if ext_call.return_data[12 len 20] != caller:
      revert with 0, 'not-wallet-owner'
  if tknAmt > 0:
      if tknAddr == ethAddr:
          require ext_code.size(ctknAddr)
          call ctknAddr.redeemUnderlying(uint256 redeemAmount) with:
               gas gas_remaining wei
              args tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require eth.balance(this.address) != eth.balance(this.address)
          call caller with:
             value tknAmt wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      else:
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(ctknAddr)
          call ctknAddr.redeemUnderlying(uint256 redeemAmount) with:
               gas gas_remaining wei
              args tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require not ext_call.return_data[0]
          require ext_code.size(tknAddr)
          static call tknAddr.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
          require ext_code.size(tknAddr)
          call tknAddr.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, tknAmt
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0]
      log LogRedeemTknAndTransfer(
            address tknAddr=address(tknAddr),
            address ctknAddr=address(ctknAddr),
            uint256 amt=tknAmt)

def depositToken(address tknAddr, address ctknAddr, uint256 amt) payable: 
  require calldata.size - 4 >= 96
  if tknAddr == ethAddr:
      require ext_code.size(ctknAddr)
      call ctknAddr.mint() with:
         value call.value wei
           gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require eth.balance(this.address) != eth.balance(this.address)
      require ext_code.size(ctknAddr)
      call ctknAddr.exchangeRateCurrent() with:
           gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if 10^18 * call.value / 10^18 != call.value:
          revert with 0, 'math-not-safe'
      if (10^18 * call.value) + (ext_call.return_data[0] / 2) < 10^18 * call.value:
          revert with 0, 'math-not-safe'
      require ext_call.return_data[0]
      if not ext_call.return_data[0]:
          if 0 <= call.value:
              deposits[caller][address(ctknAddr)] += (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
              totalDeposits[address(ctknAddr)] += (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
          else:
              deposits[caller][address(ctknAddr)] = deposits[caller][address(ctknAddr)] + ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
              totalDeposits[address(ctknAddr)] = totalDeposits[address(ctknAddr)] + ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
      else:
          require ext_call.return_data[0]
          if (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] != (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]:
              revert with 0, 'math-not-safe'
          if ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]) + 5 * 10^17 < (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]:
              revert with 0, 'math-not-safe'
          if ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]) + 5 * 10^17 / 10^18 <= call.value:
              deposits[caller][address(ctknAddr)] += (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
              totalDeposits[address(ctknAddr)] += (10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
          else:
              deposits[caller][address(ctknAddr)] = deposits[caller][address(ctknAddr)] + ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
              totalDeposits[address(ctknAddr)] = totalDeposits[address(ctknAddr)] + ((10^18 * call.value) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
      log LogDepositToken(
            address tknAddr=address(tknAddr),
            address ctknAddr=address(ctknAddr),
            uint256 amt=call.value)
  else:
      require ext_code.size(tknAddr)
      call tknAddr.transferFrom(address sender, address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, address(this.address), amt
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if not ext_call.return_data[0]:
          revert with 0, 'Not enough tkn to deposit'
      require ext_code.size(tknAddr)
      static call tknAddr.balanceOf(address account) with:
              gas gas_remaining wei
             args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(ctknAddr)
      call ctknAddr.mint(uint256 _mintAmount) with:
           gas gas_remaining wei
          args amt
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require not ext_call.return_data[0]
      require ext_code.size(tknAddr)
      static call tknAddr.balanceOf(address account) with:
              gas gas_remaining wei
             args this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] != ext_call.return_data[0]
      require ext_code.size(ctknAddr)
      call ctknAddr.exchangeRateCurrent() with:
           gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if 10^18 * amt / 10^18 != amt:
          revert with 0, 'math-not-safe'
      if (10^18 * amt) + (ext_call.return_data[0] / 2) < 10^18 * amt:
          revert with 0, 'math-not-safe'
      require ext_call.return_data[0]
      if not ext_call.return_data[0]:
          if 0 <= amt:
              deposits[caller][address(ctknAddr)] += (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
              totalDeposits[address(ctknAddr)] += (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
          else:
              deposits[caller][address(ctknAddr)] = deposits[caller][address(ctknAddr)] + ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
              totalDeposits[address(ctknAddr)] = totalDeposits[address(ctknAddr)] + ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
      else:
          require ext_call.return_data[0]
          if (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] != (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]:
              revert with 0, 'math-not-safe'
          if ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]) + 5 * 10^17 < (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]:
              revert with 0, 'math-not-safe'
          if ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] * ext_call.return_data[0]) + 5 * 10^17 / 10^18 <= amt:
              deposits[caller][address(ctknAddr)] += (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
              totalDeposits[address(ctknAddr)] += (10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
          else:
              deposits[caller][address(ctknAddr)] = deposits[caller][address(ctknAddr)] + ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
              totalDeposits[address(ctknAddr)] = totalDeposits[address(ctknAddr)] + ((10^18 * amt) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]) - 1
      log LogDepositToken(
            address tknAddr=address(tknAddr),
            address ctknAddr=address(ctknAddr),
            uint256 amt=amt)

def withdrawToken(address _tokenAddress, address _addr, uint256 _tokenAmount): # not payable
  require calldata.size - 4 >= 96
  if not deposits[caller][address(_addr)]:
      revert with 0, 'Nothing to Withdraw'
  require ext_code.size(_addr)
  call _addr.exchangeRateCurrent() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if 10^18 * _tokenAmount / 10^18 != _tokenAmount:
      revert with 0, 'math-not-safe'
  if (10^18 * _tokenAmount) + (ext_call.return_data[0] / 2) < 10^18 * _tokenAmount:
      revert with 0, 'math-not-safe'
  require ext_call.return_data[0]
  if (10^18 * _tokenAmount) + (ext_call.return_data[0] / 2) / ext_call.return_data[0] <= deposits[caller][address(_addr)]:
      if _tokenAddress == ethAddr:
          require ext_code.size(_addr)
          call _addr.redeemUnderlying(uint256 redeemAmount) with:
               gas gas_remaining wei
              args _tokenAmount
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0]:
              revert with 0, 'something went wrong'
          require eth.balance(this.address) != eth.balance(this.address)
          call caller with:
             value _tokenAmount wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      else:
          require ext_code.size(_tokenAddress)
          static call _tokenAddress.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(_addr)
          call _addr.redeemUnderlying(uint256 redeemAmount) with:
               gas gas_remaining wei
              args _tokenAmount
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if ext_call.return_data[0]:
              revert with 0, 'something went wrong'
          require ext_code.size(_tokenAddress)
          static call _tokenAddress.balanceOf(address account) with:
                  gas gas_remaining wei
                 args this.address
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] != ext_call.return_data[0]
          require ext_code.size(_tokenAddress)
          call _tokenAddress.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, _tokenAmount
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if not ext_call.return_data[0]:
              revert with 0, 'not enough tkn to Transfer'
      deposits[caller][address(_addr)] -= (10^18 * _tokenAmount) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
      totalDeposits[address(_addr)] -= (10^18 * _tokenAmount) + (ext_call.return_data[0] / 2) / ext_call.return_data[0]
      log LogWithdrawToken(
            address _from=address(_tokenAddress),
            address _token=address(_addr),
            uint256 amount=_tokenAmount)
  else:
      if not ext_call.return_data[0]:
          if _tokenAddress == ethAddr:
              require ext_code.size(_addr)
              call _addr.redeemUnderlying(uint256 redeemAmount) with:
                   gas gas_remaining wei
                  args 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0]:
                  revert with 0, 'something went wrong'
              require eth.balance(this.address) != eth.balance(this.address)
              call caller with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require ext_code.size(_tokenAddress)
              static call _tokenAddress.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(_addr)
              call _addr.redeemUnderlying(uint256 redeemAmount) with:
                   gas gas_remaining wei
                  args 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0]:
                  revert with 0, 'something went wrong'
              require ext_code.size(_tokenAddress)
              static call _tokenAddress.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] != ext_call.return_data[0]
              require ext_code.size(_tokenAddress)
              call _tokenAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, 0
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if not ext_call.return_data[0]:
                  revert with 0, 'not enough tkn to Transfer'
          deposits[caller][address(_addr)] = 1
          totalDeposits[address(_addr)] = totalDeposits[address(_addr)] + -deposits[caller][address(_addr)] + 1
          log LogWithdrawToken(
                address _from=address(_tokenAddress),
                address _token=address(_addr),
                uint256 amount=0)
      else:
          require ext_call.return_data[0]
          if -ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) / ext_call.return_data[0] != deposits[caller][address(_addr)] - 1:
              revert with 0, 'math-not-safe'
          if _tokenAddress == ethAddr:
              require ext_code.size(_addr)
              call _addr.redeemUnderlying(uint256 redeemAmount) with:
                   gas gas_remaining wei
                  args (-ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) + 5 * 10^17 / 10^18)
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0]:
                  revert with 0, 'something went wrong'
              require eth.balance(this.address) != eth.balance(this.address)
              call caller with:
                 value -ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) + 5 * 10^17 / 10^18 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require ext_code.size(_tokenAddress)
              static call _tokenAddress.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(_addr)
              call _addr.redeemUnderlying(uint256 redeemAmount) with:
                   gas gas_remaining wei
                  args (-ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) + 5 * 10^17 / 10^18)
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0]:
                  revert with 0, 'something went wrong'
              require ext_code.size(_tokenAddress)
              static call _tokenAddress.balanceOf(address account) with:
                      gas gas_remaining wei
                     args this.address
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] != ext_call.return_data[0]
              require ext_code.size(_tokenAddress)
              call _tokenAddress.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, -ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) + 5 * 10^17 / 10^18
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if not ext_call.return_data[0]:
                  revert with 0, 'not enough tkn to Transfer'
          deposits[caller][address(_addr)] = 1
          totalDeposits[address(_addr)] = totalDeposits[address(_addr)] + -deposits[caller][address(_addr)] + 1
          log LogWithdrawToken(
                address _from=address(_tokenAddress),
                address _token=address(_addr),
                uint256 amount=-ext_call.return_data[0] + (deposits[caller][address(_addr)] * ext_call.return_data[0]) + 5 * 10^17 / 10^18)


