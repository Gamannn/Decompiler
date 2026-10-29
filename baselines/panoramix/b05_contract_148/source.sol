# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  feeAccount is address at storage 1
  inactivityReleasePeriod is uint256 at storage 2
  tokens is mapping of uint256 at storage 3
  lastActiveTransaction is mapping of uint256 at storage 4
  stor5 is mapping of uint8 at storage 5
  stor6 is mapping of uint8 at storage 6
  stor7 is mapping of uint8 at storage 7
  orderFills is mapping of uint256 at storage 8

def hardWithdrawRequested(address _param1): # not payable
  return bool(stor5[_param1])

def lastActiveTransaction(address _param1): # not payable
  return lastActiveTransaction[_param1]

def withdrawn(bytes32 _param1): # not payable
  return bool(stor7[_param1])

def admins(address _param1): # not payable
  return bool(stor6[_param1])

def tokens(address _param1, address _param2): # not payable
  return tokens[_param1][_param2]

def feeAccount(): # not payable
  return feeAccount

def owner(): # not payable
  return owner

def inactivityReleasePeriod(): # not payable
  return inactivityReleasePeriod

def orderFills(bytes32 _param1): # not payable
  return orderFills[_param1]

def balanceOf(address token, address user): # not payable
  return tokens[address(token)][address(user)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setFeeAccount(address _feeAccount): # not payable
  require caller == owner
  feeAccount = _feeAccount

def setAdmin(address admin, bool isAdmin): # not payable
  require caller == owner
  stor6[address(admin)] = uint8(isAdmin)

def setInactivityReleasePeriod(uint256 expiry): # not payable
  if owner != caller:
      require stor6[caller]
  require expiry <= 100000
  require expiry >= 6000
  inactivityReleasePeriod = expiry
  return 1

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def deposit() payable: 
  require tokens[0][caller] + call.value >= tokens[0][caller]
  tokens[0][caller] += call.value
  lastActiveTransaction[caller] = block.number
  log Deposit(
        address token=0,
        address user=caller,
        uint256 amount=call.value,
        uint256 balance=tokens[0][caller])

def requestHardWithdraw(bool request): # not payable
  require lastActiveTransaction[caller] <= block.number
  require block.number - lastActiveTransaction[caller] >= inactivityReleasePeriod
  stor5[caller] = uint8(request)
  lastActiveTransaction[caller] = block.number
  log RequestHardWithdraw(
        address user=caller,
        bool request=request)

def depositToken(address token, uint256 amount): # not payable
  require tokens[address(token)][caller] + amount >= tokens[address(token)][caller]
  tokens[address(token)][caller] += amount
  lastActiveTransaction[caller] = block.number
  require ext_code.size(token)
  call token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, address(this.address), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  log Deposit(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][caller])

def receiveTokenDeposit(address token, address from, uint256 amount): # not payable
  require tokens[address(token)][address(from)] + amount >= tokens[address(token)][address(from)]
  tokens[address(token)][address(from)] += amount
  lastActiveTransaction[address(from)] = block.number
  require ext_code.size(token)
  call token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(from), address(this.address), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  log Deposit(
        address token=address(token),
        address user=address(from),
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][address(from)])

def withdraw(address _token, uint256 _amount): # not payable
  require lastActiveTransaction[caller] <= block.number
  require block.number - lastActiveTransaction[caller] >= inactivityReleasePeriod
  require tokens[address(_token)][caller] >= _amount
  require bool(stor5[caller]) == 1
  require _amount <= tokens[address(_token)][caller]
  tokens[address(_token)][caller] -= _amount
  if not _token:
      call caller with:
         value _amount wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      require ext_code.size(_token)
      call _token.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, _amount
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
  log Withdraw(
        address token=address(_token),
        address user=caller,
        uint256 amount=_amount,
        uint256 balance=tokens[address(_token)][caller])
  return 1

def adminWithdraw(address token, uint256 amount, address user, uint256 nonce, uint8 v, bytes32 r, bytes32 s, uint256 feeWithdrawal): # not payable
  if owner != caller:
      require stor6[caller]
  require feeWithdrawal <= amount
  require feeWithdrawal + amount >= feeWithdrawal
  if token:
      require tokens[address(token)][address(user)] >= feeWithdrawal + amount
  else:
      require tokens[0][address(user)] >= feeWithdrawal + amount
  require not stor7[address(this.address)][uint64(token)][amount][user][nonce][feeWithdrawal]
  stor7[address(this.address)][uint64(token)][amount][user][nonce][feeWithdrawal] = 1
  signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(address(this.address), uint64(token), amount, user, nonce, feeWithdrawal)), v << 248, r, s) # precompiled
  if not erecover.result:
      revert with ext_call.return_data[0 len return_data.size]
  require address(signer) == user
  require feeWithdrawal + amount >= feeWithdrawal
  if not token:
      require feeWithdrawal + amount <= tokens[0][address(user)]
      tokens[0][address(user)] = tokens[0][address(user)] - feeWithdrawal - amount
      require tokens[0][stor1] + feeWithdrawal >= tokens[0][stor1]
      tokens[0][stor1] += feeWithdrawal
      call user with:
         value amount wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  else:
      require feeWithdrawal + amount <= tokens[address(token)][address(user)]
      tokens[address(token)][address(user)] = tokens[address(token)][address(user)] - feeWithdrawal - amount
      require tokens[address(token)][stor1] + feeWithdrawal >= tokens[address(token)][stor1]
      tokens[address(token)][stor1] += feeWithdrawal
      require ext_code.size(token)
      call token.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args address(user), amount
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
  lastActiveTransaction[address(user)] = block.number
  log Withdraw(
        address token=address(token),
        address user=address(user),
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][address(user)])
  return 1

def sendPayment(uint256[4] paymentValues, address[3] paymentAddresses, uint8 v, bytes32[2] rs): # not payable
  if owner != caller:
      require stor6[caller]
  require block.number < call.data[68]
  signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, call.data[4], call.data[36], call.data[68], call.data[100], address(call.data[132]), address(call.data[164]))), cd[228] << 248, call.data[260], call.data[292]) # precompiled
  if not erecover.result:
      revert with ext_call.return_data[0 len return_data.size]
  require address(signer) == address(call.data[196])
  require tokens[address(call.data[132])][address(call.data[196])] >= call.data[4]
  require call.data[100] <= call.data[4]
  require orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])] + call.data[4] >= orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])]
  require orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])] + call.data[4] <= call.data[4]
  require call.data[4] <= tokens[address(call.data[132])][address(call.data[196])]
  tokens[address(call.data[132])][address(call.data[196])] -= call.data[4]
  require tokens[address(call.data[132])][address(call.data[164])] + call.data[4] >= tokens[address(call.data[132])][address(call.data[164])]
  tokens[address(call.data[132])][address(call.data[164])] += call.data[4]
  require call.data[100] <= tokens[address(call.data[132])][address(call.data[164])]
  tokens[address(call.data[132])][address(call.data[164])] -= call.data[100]
  require tokens[address(call.data[132])][stor1] + call.data[100] >= tokens[address(call.data[132])][stor1]
  tokens[address(call.data[132])][stor1] += call.data[100]
  require orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])] + call.data[4] >= orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])]
  orderFills[this.address][call.data[4]][call.data[36]][call.data[68]][call.data[100]][address(call.data[132])][address(call.data[164])] += call.data[4]
  log Payment(
        uint256 amountToPay=call.data[4],
        uint256 paymentNonce=call.data[36],
        uint256 orderExpires=call.data[68],
        address paymentToken=address(call.data[132]),
        address merchant=address(call.data[164]),
        address customer=address(call.data[196]))
  lastActiveTransaction[address(call.data[164])] = block.number
  lastActiveTransaction[address(call.data[196])] = block.number
  return 1


