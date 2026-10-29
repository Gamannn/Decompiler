# Palkeoramix decompiler. 

def storage:
  tradeState is uint8 at storage 0 offset 160
  stor0 is uint128 at storage 0 offset 160
  adminAddress is address at storage 0
  message is array of uint256 at storage 1
  tokens is mapping of uint256 at storage 2
  stor3 is mapping of uint8 at storage 3
  orderFills is mapping of uint256 at storage 4

def orderFills(address _param1, bytes32 _param2): # not payable
  return orderFills[_param1][_param2]

def tokens(address _param1, address _param2): # not payable
  return tokens[_param1][_param2]

def tradeState(): # not payable
  return bool(tradeState)

def orders(address _param1, bytes32 _param2): # not payable
  return bool(stor3[_param1][_param2])

def message(): # not payable
  return message[0 len message.length]

def balanceOf(address token, address user): # not payable
  return tokens[address(token)][address(user)]

def admin(): # not payable
  return adminAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def checkAdmin(): # not payable
  require adminAddress == caller
  return 1

def changeTradeState(bool state_): # not payable
  require adminAddress == caller
  stor0 = Mask(96, 0, state_)

def transferOwnership(address newOwner): # not payable
  require adminAddress == caller
  adminAddress = newOwner

def systemMessage(string msg): # not payable
  require adminAddress == caller
  message[] = Array(len=msg.length, data=msg[all])

def deposit() payable: 
  require tradeState
  require call.value + tokens[0][caller] >= tokens[0][caller]
  require call.value + tokens[0][caller] >= call.value
  tokens[0][caller] += call.value
  log Deposit(
        address token=0,
        address user=caller,
        uint256 amount=call.value,
        uint256 balance=call.value + tokens[0][caller])

def withdraw(uint256 amount): # not payable
  require tokens[0][caller] >= amount
  require amount <= tokens[0][caller]
  tokens[0][caller] -= amount
  call caller with:
     value amount wei
       gas gas_remaining - 34710 wei
  require ext_call.success
  log Withdraw(
        address token=0,
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[0][caller])

def order(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce): # not payable
  stor3[caller][sha3(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce)] = 1
  log Order(
        address tokenGet=address(tokenGet),
        uint256 amountGet=amountGet,
        address tokenGive=address(tokenGive),
        uint256 amountGive=amountGive,
        uint256 expires=expires,
        uint256 nonce=nonce,
        address user=caller,
        bytes32 hash=sha3(address(this.address), uint64(tokenGet), amountGet, tokenGive, amountGive, expires, nonce))

def withdrawToken(address token, uint256 amount): # not payable
  require token
  require tokens[address(token)][caller] >= amount
  require amount <= tokens[address(token)][caller]
  tokens[address(token)][caller] -= amount
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, amount
  require ext_call.success
  require ext_call.return_data[0]
  log Withdraw(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][caller])

def depositToken(address token, uint256 amount): # not payable
  require tradeState
  require token
  require ext_code.size(token)
  call token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, address(this.address), amount
  require ext_call.success
  require ext_call.return_data[0]
  require amount + tokens[address(token)][caller] >= tokens[address(token)][caller]
  require amount + tokens[address(token)][caller] >= amount
  tokens[address(token)][caller] += amount
  log Deposit(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=amount + tokens[address(token)][caller])

def cancelOrder(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, uint8 v, bytes32 r, bytes32 s, string pair): # not payable
  mem[128 len pair.length] = pair[all]
  if stor3[caller][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]:
      orderFills[caller][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] = amountGet
      mem[ceil32(pair.length) + 128] = tokenGet
      mem[ceil32(pair.length) + 160] = amountGet
      mem[ceil32(pair.length) + 192] = tokenGive
      mem[ceil32(pair.length) + 224] = amountGive
      mem[ceil32(pair.length) + 256] = expires
      mem[ceil32(pair.length) + 288] = nonce
      mem[ceil32(pair.length) + 320] = caller
      mem[ceil32(pair.length) + 352] = v
      mem[ceil32(pair.length) + 384] = r
      mem[ceil32(pair.length) + 416] = s
      mem[ceil32(pair.length) + 448] = sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)
      mem[ceil32(pair.length) + 480] = 384
      mem[ceil32(pair.length) + 512] = pair.length
      if pair.length:
          mem[ceil32(pair.length) + 544] = mem[128]
          mem[ceil32(pair.length) + 576 len floor32(pair.length - 1)] = mem[160 len floor32(pair.length - 1)]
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
            bytes32 s=s,
            bytes32 hash=sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce),
            string pair=Array(len=pair.length, data=mem[ceil32(pair.length) + 544 len pair.length]))
  else:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)), v << 248, r, s) # precompiled
      mem[ceil32(pair.length) + 128] = signer
      require erecover.result
      require address(signer) == caller
      orderFills[caller][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] = amountGet
      mem[ceil32(pair.length) + 160] = tokenGet
      mem[ceil32(pair.length) + 192] = amountGet
      mem[ceil32(pair.length) + 224] = tokenGive
      mem[ceil32(pair.length) + 256] = amountGive
      mem[ceil32(pair.length) + 288] = expires
      mem[ceil32(pair.length) + 320] = nonce
      mem[ceil32(pair.length) + 352] = caller
      mem[ceil32(pair.length) + 384] = v
      mem[ceil32(pair.length) + 416] = r
      mem[ceil32(pair.length) + 448] = s
      mem[ceil32(pair.length) + 480] = sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)
      mem[ceil32(pair.length) + 512] = 384
      mem[ceil32(pair.length) + 544] = pair.length
      if pair.length:
          mem[ceil32(pair.length) + 576] = mem[128]
          mem[ceil32(pair.length) + 608 len floor32(pair.length - 1)] = mem[160 len floor32(pair.length - 1)]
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
            bytes32 s=s,
            bytes32 hash=sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce),
            string pair=Array(len=pair.length, data=mem[ceil32(pair.length) + 576 len pair.length]))

def trade(address tokenGet, uint256 amountGet, address tokenGive, uint256 amountGive, uint256 expires, uint256 nonce, address user, uint8 v, bytes32 r, bytes32 s, uint256 amount, string pair): # not payable
  mem[128 len pair.length] = pair[all]
  if stor3[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]:
      require block.number <= expires
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= amount
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] <= amountGet
      require amount <= tokens[address(tokenGet)][caller]
      tokens[address(tokenGet)][caller] -= amount
      require amount + tokens[address(tokenGet)][user] >= tokens[address(tokenGet)][user]
      require amount + tokens[address(tokenGet)][user] >= amount
      tokens[address(tokenGet)][address(user)] = amount + tokens[address(tokenGet)][user]
      if amountGive:
          require amountGive
          require amount * amountGive / amountGive == amount
      require amountGet
      require amount * amountGive / amountGet <= tokens[address(tokenGive)][address(user)]
      tokens[address(tokenGive)][address(user)] -= amount * amountGive / amountGet
      if amountGive:
          require amountGive
          require amount * amountGive / amountGive == amount
      require amountGet
      require (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller] >= tokens[address(tokenGive)][caller]
      require (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller] >= amount * amountGive / amountGet
      tokens[address(tokenGive)][caller] = (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= amount
      orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] += amount
      require amountGet
      mem[ceil32(pair.length) + 128] = tokenGet
      mem[ceil32(pair.length) + 160] = amount
      mem[ceil32(pair.length) + 192] = tokenGive
      mem[ceil32(pair.length) + 224] = amount * amountGive / amountGet
      mem[ceil32(pair.length) + 256] = user
      mem[ceil32(pair.length) + 288] = caller
      mem[ceil32(pair.length) + 320] = sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)
      mem[ceil32(pair.length) + 352] = 256
      mem[ceil32(pair.length) + 384] = pair.length
      if pair.length:
          mem[ceil32(pair.length) + 416] = mem[128]
          mem[ceil32(pair.length) + 448 len floor32(pair.length - 1)] = mem[160 len floor32(pair.length - 1)]
      log Trade(
            address tokenGet=address(tokenGet),
            uint256 amountGet=amount,
            address tokenGive=address(tokenGive),
            uint256 amountGive=amount * amountGive / amountGet,
            address get=address(user),
            address give=caller,
            bytes32 hash=sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce),
            string pair=Array(len=pair.length, data=mem[ceil32(pair.length) + 416 len pair.length]))
  else:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)), v << 248, r, s) # precompiled
      mem[ceil32(pair.length) + 128] = signer
      require erecover.result
      require address(signer) == user
      require block.number <= expires
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= amount
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] <= amountGet
      require amount <= tokens[address(tokenGet)][caller]
      tokens[address(tokenGet)][caller] -= amount
      require amount + tokens[address(tokenGet)][user] >= tokens[address(tokenGet)][user]
      require amount + tokens[address(tokenGet)][user] >= amount
      tokens[address(tokenGet)][address(user)] = amount + tokens[address(tokenGet)][user]
      if amountGive:
          require amountGive
          require amount * amountGive / amountGive == amount
      require amountGet
      require amount * amountGive / amountGet <= tokens[address(tokenGive)][address(user)]
      tokens[address(tokenGive)][address(user)] -= amount * amountGive / amountGet
      if amountGive:
          require amountGive
          require amount * amountGive / amountGive == amount
      require amountGet
      require (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller] >= tokens[address(tokenGive)][caller]
      require (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller] >= amount * amountGive / amountGet
      tokens[address(tokenGive)][caller] = (amount * amountGive / amountGet) + tokens[address(tokenGive)][caller]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)]
      require amount + orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] >= amount
      orderFills[address(user)][sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)] += amount
      require amountGet
      mem[ceil32(pair.length) + 160] = tokenGet
      mem[ceil32(pair.length) + 192] = amount
      mem[ceil32(pair.length) + 224] = tokenGive
      mem[ceil32(pair.length) + 256] = amount * amountGive / amountGet
      mem[ceil32(pair.length) + 288] = user
      mem[ceil32(pair.length) + 320] = caller
      mem[ceil32(pair.length) + 352] = sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce)
      mem[ceil32(pair.length) + 384] = 256
      mem[ceil32(pair.length) + 416] = pair.length
      if pair.length:
          mem[ceil32(pair.length) + 448] = mem[128]
          mem[ceil32(pair.length) + 480 len floor32(pair.length - 1)] = mem[160 len floor32(pair.length - 1)]
      log Trade(
            address tokenGet=address(tokenGet),
            uint256 amountGet=amount,
            address tokenGive=address(tokenGive),
            uint256 amountGive=amount * amountGive / amountGet,
            address get=address(user),
            address give=caller,
            bytes32 hash=sha3(this.address, tokenGet, amountGet, tokenGive, amountGive, expires, nonce),
            string pair=Array(len=pair.length, data=mem[ceil32(pair.length) + 448 len pair.length]))


