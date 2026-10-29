# Palkeoramix decompiler. 

def storage:
  adminAddress is address at storage 0
  feeAccount is address at storage 1
  accountLevelsAddr is address at storage 2
  feeMake is uint256 at storage 3
  feeTake is uint256 at storage 4
  feeRebate is uint256 at storage 5
  tokens is mapping of uint256 at storage 6
  stor7 is mapping of uint8 at storage 7
  orderFills is mapping of uint256 at storage 8

def orderFills(address _param1, bytes32 _param2): # not payable
  return orderFills[_param1][_param2]

def amountFilled(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s): # not payable
  hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
  if not sha256hash.result:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return orderFills[address(user)][hash]

def tokens(address _param1, address _param2): # not payable
  return tokens[_param1][_param2]

def feeMake(): # not payable
  return feeMake

def feeAccount(): # not payable
  return feeAccount

def feeRebate(): # not payable
  return feeRebate

def orders(address _param1, bytes32 _param2): # not payable
  return bool(stor7[_param1][_param2])

def feeTake(): # not payable
  return feeTake

def accountLevelsAddr(): # not payable
  return accountLevelsAddr

def balanceOf(address token, address user): # not payable
  return tokens[address(token)][address(user)]

def admin(): # not payable
  return adminAddress

#
#  Regular functions
#

def _fallback(?): # not payable, default function
  revert

def changeAdmin(address newAdmin): # not payable
  require caller == adminAddress
  adminAddress = newAdmin

def changeFeeAccount(address feeAccount_): # not payable
  require caller == adminAddress
  feeAccount = feeAccount_

def changeAccountLevelsAddr(address accountLevelsAddr_): # not payable
  require caller == adminAddress
  accountLevelsAddr = accountLevelsAddr_

def changeFeeMake(uint256 feeMake_): # not payable
  require caller == adminAddress
  require feeMake_ <= feeMake
  feeMake = feeMake_

def changeFeeTake(uint256 feeTake_): # not payable
  require caller == adminAddress
  require feeTake_ <= feeTake
  require feeTake_ >= feeRebate
  feeTake = feeTake_

def changeFeeRebate(uint256 feeRebate_): # not payable
  require caller == adminAddress
  require feeRebate_ >= feeRebate
  require feeRebate_ <= feeTake
  feeRebate = feeRebate_

def deposit() payable: 
  require tokens[0][caller] + call.value >= tokens[0][caller]
  require tokens[0][caller] + call.value >= call.value
  tokens[0][caller] += call.value
  log Deposit(
        address token=0,
        address user=caller,
        uint256 amount=call.value,
        uint256 balance=tokens[0][caller])

def withdraw(uint256 amount): # not payable
  require tokens[0][caller] >= amount
  require amount <= tokens[0][caller]
  tokens[0][caller] -= amount
  call caller with:
     value amount wei
       gas gas_remaining wei
  require ext_call.success
  log Withdraw(
        address token=0,
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[0][caller])

def order(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce): # not payable
  hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
  if not sha256hash.result:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  stor7[caller][hash] = 1
  log Order(
        address tokenGet=address(tokenGet),
        uint256 amountGet=amountGet,
        address tokenGive=address(tokenGive),
        uint256 amountGive=amountGive,
        uint256 expires=expires,
        uint256 nonce=nonce,
        address user=caller)

def withdrawToken(address token, uint256 amount): # not payable
  require token
  require tokens[address(token)][caller] >= amount
  require amount <= tokens[address(token)][caller]
  tokens[address(token)][caller] -= amount
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  log Withdraw(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][caller])

def depositToken(address token, uint256 amount): # not payable
  require token
  require ext_code.size(token)
  call token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  require tokens[address(token)][caller] + amount >= tokens[address(token)][caller]
  require tokens[address(token)][caller] + amount >= amount
  tokens[address(token)][caller] += amount
  log Deposit(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][caller])

def cancelOrder(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, uint8 v, bytes32 r, bytes32 s): # not payable
  hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
  if not sha256hash.result:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if stor7[caller][hash]:
      orderFills[caller][hash] = amountGet
      log Cancel(
            address tokenGet=address(tokenGet),
            uint256 amountGet=amountGet,
            address tokenGive=address(tokenGive),
            uint256 amountGive=amountGive,
            uint256 expires=expires,
            uint256 nonce=nonce,
            address user=caller,
            uint8 v=v << 248,
            bytes32 r=r,
            bytes32 s=s)
  else:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, hash), v << 248, r, s) # precompiled
      if not erecover.result:
          revert with ext_call.return_data[0 len return_data.size]
      require address(signer) == caller
      orderFills[caller][hash] = amountGet
      log Cancel(
            address tokenGet=address(tokenGet),
            uint256 amountGet=amountGet,
            address tokenGive=address(tokenGive),
            uint256 amountGive=amountGive,
            uint256 expires=expires,
            uint256 nonce=nonce,
            address user=caller,
            uint8 v=v << 248,
            bytes32 r=r,
            bytes32 s=s)

def availableVolume(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s): # not payable
  hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
  if not sha256hash.result:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor7[address(user)][hash]:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, hash), v << 248, r, s) # precompiled
      if not erecover.result:
          revert with ext_call.return_data[0 len return_data.size]
      if address(signer) != user:
          return 0
  if block.number > expires:
      return 0
  require orderFills[address(user)][hash] <= amountGet
  if tokens[address(tokenGive)][address(user)]:
      require tokens[address(tokenGive)][address(user)]
      require tokens[address(tokenGive)][address(user)] * amountGet / tokens[address(tokenGive)][address(user)] == amountGet
  require amountGive
  if amountGet - orderFills[address(user)][hash] >= tokens[address(tokenGive)][address(user)] * amountGet / amountGive:
      return (tokens[address(tokenGive)][address(user)] * amountGet / amountGive)
  return (amountGet - orderFills[address(user)][hash])

def testTrade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s, uint256 amount, address sender): # not payable
  if tokens[address(tokenGet)][address(sender)] >= amount:
      hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
      if not sha256hash.result:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if stor7[address(user)][hash]:
          if block.number > expires:
              if 0 >= amount:
                  return 1
          else:
              require orderFills[address(user)][hash] <= amountGet
              if tokens[address(tokenGive)][address(user)]:
                  require tokens[address(tokenGive)][address(user)]
                  require tokens[address(tokenGive)][address(user)] * amountGet / tokens[address(tokenGive)][address(user)] == amountGet
              require amountGive
              if amountGet - orderFills[address(user)][hash] >= tokens[address(tokenGive)][address(user)] * amountGet / amountGive:
                  if tokens[address(tokenGive)][address(user)] * amountGet / amountGive >= amount:
                      return 1
              else:
                  if amountGet - orderFills[address(user)][hash] >= amount:
                      return 1
      else:
          signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, hash), v << 248, r, s) # precompiled
          if not erecover.result:
              revert with ext_call.return_data[0 len return_data.size]
          if address(signer) != user:
              if 0 >= amount:
                  return 1
          else:
              if block.number > expires:
                  if 0 >= amount:
                      return 1
              else:
                  require orderFills[address(user)][hash] <= amountGet
                  if tokens[address(tokenGive)][address(user)]:
                      require tokens[address(tokenGive)][address(user)]
                      require tokens[address(tokenGive)][address(user)] * amountGet / tokens[address(tokenGive)][address(user)] == amountGet
                  require amountGive
                  if amountGet - orderFills[address(user)][hash] >= tokens[address(tokenGive)][address(user)] * amountGet / amountGive:
                      if tokens[address(tokenGive)][address(user)] * amountGet / amountGive >= amount:
                          return 1
                  else:
                      if amountGet - orderFills[address(user)][hash] >= amount:
                          return 1
      return 0
  else:
      return 0

def trade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s, uint256 amount): # not payable
  hash = sha256hash(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce) # precompiled
  if not sha256hash.result:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if stor7[address(user)][hash]:
      require block.number <= expires
      require orderFills[address(user)][hash] + amount >= orderFills[address(user)][hash]
      require orderFills[address(user)][hash] + amount >= amount
      require orderFills[address(user)][hash] + amount <= amountGet
      if not amount:
          if not amount:
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      require amountGive * amount / amountGet <= tokens[address(tokenGive)][address(user)]
                      tokens[address(tokenGive)][address(user)] -= amountGive * amount / amountGet
                  else:
                      require amountGive
                      require amountGive * amount / amountGive == amount
                      require amountGet
                      require amountGive * amount / amountGet <= tokens[address(tokenGive)][address(user)]
              else:
                  require ext_code.size(accountLevelsAddr)
                  call accountLevelsAddr.accountLevel(address user) with:
                       gas gas_remaining wei
                      args user
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  if ext_call.return_data[0] == 1:
                      if not amount:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) - (amount * feeRebate / 10^18) >= tokens[address(tokenGet)][stor1]
                              require tokens[address(tokenGet)][stor1] >= 0
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                      else:
                          require amount
                          require amount * feeRebate / amount == feeRebate
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] == 2:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) - (amount * feeRebate / 10^18) >= tokens[address(tokenGet)][stor1]
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                      tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                      if ext_call.return_data[0] != 2:
                          require amount >= amount
                          require amount >= 0
                          require amount * feeMake / 10^18 <= amount
                          require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] >= 0
                          tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          if not amountGive:
                              require amountGet
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require amountGive
                          require amountGive * amount / amountGive == amount
                      else:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                          tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                          if amountGive:
                              require amountGive
                              require amountGive * amount / amountGive == amount
          else:
              require amount
              require amount * feeTake / amount == feeTake
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      require amountGive * amount / amountGet <= tokens[address(tokenGive)][address(user)]
                  else:
                      require amountGive
                      require amountGive * amount / amountGive == amount
                      require amountGet
              else:
                  require ext_code.size(accountLevelsAddr)
                  call accountLevelsAddr.accountLevel(address user) with:
                       gas gas_remaining wei
                      args user
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  if ext_call.return_data[0] == 1:
                      if not amount:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] == 2:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) - (amount * feeRebate / 10^18) >= tokens[address(tokenGet)][stor1]
                      else:
                          require amount
                          require amount * feeRebate / amount == feeRebate
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                      tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                      if ext_call.return_data[0] == 2:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                          tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                          if not amountGive:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require amountGive
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if amountGive:
                          require amountGive
      else:
          require amount
          require amount * feeMake / amount == feeMake
          if not amount:
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      require amountGive * amount / amountGet <= tokens[address(tokenGive)][address(user)]
                  else:
                      require amountGive
                      require amountGive * amount / amountGive == amount
                      require amountGet
              else:
                  require ext_code.size(accountLevelsAddr)
                  call accountLevelsAddr.accountLevel(address user) with:
                       gas gas_remaining wei
                      args user
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  if ext_call.return_data[0] == 1:
                      if not amount:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] == 2:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) - (amount * feeRebate / 10^18) >= tokens[address(tokenGet)][stor1]
                      else:
                          require amount
                          require amount * feeRebate / amount == feeRebate
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                      tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                      if ext_call.return_data[0] == 2:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                          tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                          if not amountGive:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require amountGive
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if amountGive:
                          require amountGive
          else:
              require amount
              require amount * feeTake / amount == feeTake
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amountGive
                  require amountGive * amount / amountGive == amount
                  require amountGet
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require ext_code.size(accountLevelsAddr)
              call accountLevelsAddr.accountLevel(address user) with:
                   gas gas_remaining wei
                  args user
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] == 1:
                  if amount:
                      require amount
                      require amount * feeRebate / amount == feeRebate
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount + (amount * feeRebate / 10^18) >= amount
                      require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
              else:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if not amountGive:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amountGive
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                  tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                  if amountGive:
  else:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, hash), v << 248, r, s) # precompiled
      if not erecover.result:
          revert with ext_call.return_data[0 len return_data.size]
      require address(signer) == user
      require block.number <= expires
      require orderFills[address(user)][hash] + amount >= orderFills[address(user)][hash]
      require orderFills[address(user)][hash] + amount >= amount
      require orderFills[address(user)][hash] + amount <= amountGet
      if not amount:
          if not amount:
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      require amountGive * amount / amountGet <= tokens[address(tokenGive)][address(user)]
                  else:
                      require amountGive
                      require amountGive * amount / amountGive == amount
                      require amountGet
              else:
                  require ext_code.size(accountLevelsAddr)
                  call accountLevelsAddr.accountLevel(address user) with:
                       gas gas_remaining wei
                      args user
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  if ext_call.return_data[0] == 1:
                      if not amount:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] == 2:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) - (amount * feeRebate / 10^18) >= tokens[address(tokenGet)][stor1]
                      else:
                          require amount
                          require amount * feeRebate / amount == feeRebate
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                      tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                      if ext_call.return_data[0] == 2:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                          tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                          if not amountGive:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require amountGive
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if amountGive:
                          require amountGive
          else:
              require amount
              require amount * feeTake / amount == feeTake
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amountGive
                  require amountGive * amount / amountGive == amount
                  require amountGet
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require ext_code.size(accountLevelsAddr)
              call accountLevelsAddr.accountLevel(address user) with:
                   gas gas_remaining wei
                  args user
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] == 1:
                  if amount:
                      require amount
                      require amount * feeRebate / amount == feeRebate
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount + (amount * feeRebate / 10^18) >= amount
                      require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
              else:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if not amountGive:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amountGive
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                  tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                  if amountGive:
      else:
          require amount
          require amount * feeMake / amount == feeMake
          if not amount:
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amountGive
                  require amountGive * amount / amountGive == amount
                  require amountGet
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require ext_code.size(accountLevelsAddr)
              call accountLevelsAddr.accountLevel(address user) with:
                   gas gas_remaining wei
                  args user
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if ext_call.return_data[0] == 1:
                  if amount:
                      require amount
                      require amount * feeRebate / amount == feeRebate
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount + (amount * feeRebate / 10^18) >= amount
                      require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
              else:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  if ext_call.return_data[0] != 2:
                      require amount >= amount
                      require amount >= 0
                      require amount * feeMake / 10^18 <= amount
                      require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                      require tokens[address(tokenGet)][address(user)] >= 0
                      tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                      require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                      require tokens[address(tokenGet)][stor1] >= 0
                      tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      if not amountGive:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require amountGive
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                  tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                  if amountGive:
          else:
              require amount
              require amount * feeTake / amount == feeTake
              if not accountLevelsAddr:
                  require amount + (amount * feeTake / 10^18) >= amount
                  require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                  tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                  require amount >= amount
                  require amount >= 0
                  require amount * feeMake / 10^18 <= amount
                  require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                  require tokens[address(tokenGet)][address(user)] >= 0
                  tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                  require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                  require tokens[address(tokenGet)][stor1] >= 0
                  tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                  if not amountGive:
                      require amountGet
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require amountGive
                  require amountGive * amount / amountGive == amount
              else:
                  require ext_code.size(accountLevelsAddr)
                  call accountLevelsAddr.accountLevel(address user) with:
                       gas gas_remaining wei
                      args user
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  if ext_call.return_data[0] == 1:
                      if not amount:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                      else:
                          require amount
                          require amount * feeRebate / amount == feeRebate
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                          tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                          if ext_call.return_data[0] != 2:
                              require amount + (amount * feeRebate / 10^18) >= amount
                              require amount + (amount * feeRebate / 10^18) >= amount * feeRebate / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeRebate / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeRebate / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeRebate / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          else:
                              require amount + (amount * feeTake / 10^18) >= amount
                              require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                              require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                              require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                              require tokens[address(tokenGet)][address(user)] >= 0
                              tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                              require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                  else:
                      require amount + (amount * feeTake / 10^18) >= amount
                      require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                      require amount + (amount * feeTake / 10^18) <= tokens[address(tokenGet)][caller]
                      tokens[address(tokenGet)][caller] = tokens[address(tokenGet)][caller] - amount - (amount * feeTake / 10^18)
                      if ext_call.return_data[0] == 2:
                          require amount + (amount * feeTake / 10^18) >= amount
                          require amount + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeMake / 10^18 <= amount + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount + (amount * feeTake / 10^18) - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require amount * feeTake / 10^18 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) >= amount * feeMake / 10^18
                          tokens[address(tokenGet)][stor1] += amount * feeMake / 10^18
                      else:
                          require amount >= amount
                          require amount >= 0
                          require amount * feeMake / 10^18 <= amount
                          require tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18) >= tokens[address(tokenGet)][address(user)]
                          require tokens[address(tokenGet)][address(user)] >= 0
                          tokens[address(tokenGet)][address(user)] = tokens[address(tokenGet)][address(user)] + amount - (amount * feeMake / 10^18)
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeMake / 10^18
                          require (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= amount * feeTake / 10^18
                          require 0 <= (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
                          require tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18) >= tokens[address(tokenGet)][stor1]
                          require tokens[address(tokenGet)][stor1] >= 0
                          tokens[address(tokenGet)][stor1] = tokens[address(tokenGet)][stor1] + (amount * feeMake / 10^18) + (amount * feeTake / 10^18)
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


