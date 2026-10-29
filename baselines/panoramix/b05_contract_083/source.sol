# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  invalidOrder is mapping of uint256 at storage 1
  tokens is mapping of uint256 at storage 2
  stor3 is mapping of uint8 at storage 3
  lastActiveTransaction is mapping of uint256 at storage 4
  orderFills is mapping of uint256 at storage 5
  feeAccount is address at storage 6
  inactivityReleasePeriod is uint256 at storage 7
  stor8 is mapping of uint8 at storage 8
  stor9 is mapping of uint8 at storage 9

def lastActiveTransaction(address _param1): # not payable
  return lastActiveTransaction[_param1]

def withdrawn(bytes32 _param1): # not payable
  return bool(stor9[_param1])

def admins(address _param1): # not payable
  return bool(stor3[_param1])

def tokens(address _param1, address _param2): # not payable
  return tokens[_param1][_param2]

def feeAccount(): # not payable
  return feeAccount

def invalidOrder(address _param1): # not payable
  return invalidOrder[_param1]

def getOwner(): # not payable
  return owner

def owner(): # not payable
  return owner

def traded(bytes32 _param1): # not payable
  return bool(stor8[_param1])

def inactivityReleasePeriod(): # not payable
  return inactivityReleasePeriod

def orderFills(bytes32 _param1): # not payable
  return orderFills[_param1]

def balanceOf(address token, address user): # not payable
  return tokens[address(token)][address(user)]

#
#  Regular functions
#

def _fallback(?): # not payable, default function
  revert

def assert(bool assertion): # not payable
  require assertion

def safeSub(uint256 a, uint256 b): # not payable
  require b <= a
  return (a - b)

def safeAdd(uint256 a, uint256 b): # not payable
  require b + a >= a
  require b + a >= b
  return (b + a)

def safeMul(uint256 a, uint256 b): # not payable
  if a:
      require a
      require b * a / a == b
  return (b * a)

def setAdmin(address admin, bool isAdmin): # not payable
  require owner == caller
  stor3[address(admin)] = uint8(isAdmin)

def setInactivityReleasePeriod(uint256 expiry): # not payable
  if owner != caller:
      require stor3[caller]
  require expiry <= 10^6
  inactivityReleasePeriod = expiry
  return 1

def setOwner(address _newOwner): # not payable
  require owner == caller
  log SetOwner(
        address previousOwner=owner,
        address newOwner=_newOwner)
  owner = _newOwner

def invalidateOrdersBefore(address user, uint256 nonce): # not payable
  if owner != caller:
      require stor3[caller]
  require nonce >= invalidOrder[address(user)]
  invalidOrder[address(user)] = nonce

def deposit() payable: 
  require call.value + tokens[0][caller] >= tokens[0][caller]
  require call.value + tokens[0][caller] >= call.value
  tokens[0][caller] += call.value
  lastActiveTransaction[caller] = block.number
  log Deposit(
        address token=0,
        address user=caller,
        uint256 amount=call.value,
        uint256 balance=tokens[0][caller])

def depositToken(address token, uint256 amount): # not payable
  require amount + tokens[address(token)][caller] >= tokens[address(token)][caller]
  require amount + tokens[address(token)][caller] >= amount
  tokens[address(token)][caller] += amount
  lastActiveTransaction[caller] = block.number
  require ext_code.size(token)
  call token.transferFrom(address sender, address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, address(this.address), amount
  require ext_call.success
  require ext_call.return_data[0]
  log Deposit(
        address token=address(token),
        address user=caller,
        uint256 amount=amount,
        uint256 balance=tokens[address(token)][caller])

def withdraw(address _token, uint256 _amount): # not payable
  require lastActiveTransaction[caller] <= block.number
  require block.number - lastActiveTransaction[caller] >= inactivityReleasePeriod
  require tokens[address(_token)][caller] >= _amount
  require _amount <= tokens[address(_token)][caller]
  tokens[address(_token)][caller] -= _amount
  if not _token:
      call caller with:
         value _amount wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
  else:
      require ext_code.size(_token)
      call _token.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, _amount
      require ext_call.success
      require ext_call.return_data[0]
  log Withdraw(
        address token=address(_token),
        address user=caller,
        uint256 amount=_amount,
        uint256 balance=tokens[address(_token)][caller])
  return 0

def adminWithdraw(address token, uint256 amount, address user, uint256 nonce, uint8 v, bytes32 r, bytes32 s, uint256 feeWithdrawal): # not payable
  if owner != caller:
      require stor3[caller]
  require not stor9[this.address][token][amount][user][nonce]
  stor9[this.address][token][amount][user][nonce] = 1
  signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, token, amount, user, nonce)), v << 248, r, s) # precompiled
  require erecover.result
  require address(signer) == user
  require tokens[address(token)][address(user)] >= amount
  require amount <= tokens[address(token)][address(user)]
  tokens[address(token)][address(user)] -= amount
  if feeWithdrawal > 5 * 10^16:
      require 5 * 10^16 * amount / 5 * 10^16 == amount
      require (5 * 10^16 * amount / 10^18) + tokens[address(token)][stor6] >= tokens[address(token)][stor6]
      require (5 * 10^16 * amount / 10^18) + tokens[address(token)][stor6] >= 5 * 10^16 * amount / 10^18
      tokens[address(token)][stor6] += 5 * 10^16 * amount / 10^18
      require 95 * 10^16 * amount / 95 * 10^16 == amount
      if not token:
          call user with:
             value 95 * 10^16 * amount / 10^18 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
      else:
          require ext_code.size(token)
          call token.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args address(user), 95 * 10^16 * amount / 10^18
          require ext_call.success
          require ext_call.return_data[0]
      lastActiveTransaction[address(user)] = block.number
      log Withdraw(
            address token=address(token),
            address user=address(user),
            uint256 amount=95 * 10^16 * amount / 10^18,
            uint256 balance=tokens[address(token)][address(user)])
  else:
      if feeWithdrawal:
          require feeWithdrawal
          require amount * feeWithdrawal / feeWithdrawal == amount
      require (amount * feeWithdrawal / 10^18) + tokens[address(token)][stor6] >= tokens[address(token)][stor6]
      require (amount * feeWithdrawal / 10^18) + tokens[address(token)][stor6] >= amount * feeWithdrawal / 10^18
      tokens[address(token)][stor6] += amount * feeWithdrawal / 10^18
      if -feeWithdrawal + 10^18:
          require -feeWithdrawal + 10^18
          require (10^18 * amount) - (feeWithdrawal * amount) / -feeWithdrawal + 10^18 == amount
      if not token:
          call user with:
             value (10^18 * amount) - (feeWithdrawal * amount) / 10^18 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
      else:
          require ext_code.size(token)
          call token.transfer(address recipient, uint256 amount) with:
               gas gas_remaining - 710 wei
              args address(user), (10^18 * amount) - (feeWithdrawal * amount) / 10^18
          require ext_call.success
          require ext_call.return_data[0]
      lastActiveTransaction[address(user)] = block.number
      log Withdraw(
            address token=address(token),
            address user=address(user),
            uint256 amount=(10^18 * amount) - (feeWithdrawal * amount) / 10^18,
            uint256 balance=tokens[address(token)][address(user)])
  return 0

def trade(uint256[8] tradeValues, address[4] tradeAddresses, uint8[2] v, bytes32[4] rs): # not payable
  if owner == caller:
      require invalidOrder[address(call.data[324])] <= call.data[100]
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))), call.data[388] << 248, call.data[452], call.data[484]) # precompiled
      require erecover.result
      require address(signer) == address(call.data[324])
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324])), call.data[132], address(call.data[356]), call.data[164])), call.data[420] << 248, call.data[516], call.data[548]) # precompiled
      require erecover.result
      require address(signer) == address(call.data[356])
      require not stor8[sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))][call.data[132]][address(call.data[356])][call.data[164]]
      stor8[sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))][call.data[132]][address(call.data[356])][call.data[164]] = 1
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] >= orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])]
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] >= call.data[132]
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] <= call.data[4]
      require tokens[address(call.data[260])][address(call.data[356])] >= call.data[132]
      if call.data[196] <= 10^17:
          if call.data[228] <= 10^17:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                                  require -call.data[228] + 10^18
                                  require (10^18 * call.data[36]) - (call.data[228] * call.data[36]) / -call.data[228] + 10^18 == call.data[36]
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[132]
                      require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      if -call.data[228] + 10^18:
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if -call.data[228] + 10^18:
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if -call.data[228] + 10^18:
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
          else:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if call.data[132]:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                  require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                  if call.data[132]:
                      require call.data[132]
                      require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                  require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                  require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                  tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                  if call.data[36]:
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if call.data[132]:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                      if call.data[36]:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
      else:
          if call.data[228] <= 10^17:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                                  require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  else:
                      require call.data[132]
                      require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
          else:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if call.data[132]:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if call.data[36]:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  else:
                      require call.data[132]
                      require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
  else:
      require stor3[caller]
      require invalidOrder[address(call.data[324])] <= call.data[100]
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))), call.data[388] << 248, call.data[452], call.data[484]) # precompiled
      require erecover.result
      require address(signer) == address(call.data[324])
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324])), call.data[132], address(call.data[356]), call.data[164])), call.data[420] << 248, call.data[516], call.data[548]) # precompiled
      require erecover.result
      require address(signer) == address(call.data[356])
      require not stor8[sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))][call.data[132]][address(call.data[356])][call.data[164]]
      stor8[sha3(this.address, address(call.data[260]), call.data[4], address(call.data[292]), call.data[36], call.data[68], call.data[100], address(call.data[324]))][call.data[132]][address(call.data[356])][call.data[164]] = 1
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] >= orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])]
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] >= call.data[132]
      require call.data[132] + orderFills[this.address][address(call.data[260])][call.data[4]][address(call.data[292])][call.data[36]][call.data[68]][call.data[100]][address(call.data[324])] <= call.data[4]
      require tokens[address(call.data[260])][address(call.data[356])] >= call.data[132]
      if call.data[196] <= 10^17:
          if call.data[228] <= 10^17:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if -call.data[228] + 10^18:
                                  require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[132]
                      require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                              if not -call.data[228] + 10^18:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require -call.data[228] + 10^18
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
          else:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if call.data[132]:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                      if call.data[36]:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
              else:
                  require call.data[36]
                  require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  else:
                      require call.data[132]
                      require (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / call.data[132] == -call.data[196] + 10^18
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require ((10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += (10^18 * call.data[132]) - (call.data[196] * call.data[132]) / 10^18
                      if not call.data[132]:
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      else:
                          require call.data[132]
                          require call.data[196] * call.data[132] / call.data[132] == call.data[196]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (call.data[196] * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= call.data[196] * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += call.data[196] * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
      else:
          if call.data[228] > 10^17:
              if not call.data[36]:
                  require call.data[4]
                  require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
                  require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
                  tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
                  if not call.data[132]:
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if call.data[132]:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if call.data[36]:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                      require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                      tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                      if not call.data[132]:
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if call.data[36]:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[132]
                          require 10^17 * call.data[132] / call.data[132] == 10^17
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                          require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                          tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                          if not call.data[36]:
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                              tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          else:
                              require call.data[36]
                              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                              require call.data[4]
                              require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require call.data[36]
              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
              require call.data[4]
              require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
              require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
              tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
              if not call.data[132]:
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                  if not call.data[132]:
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if call.data[36]:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require call.data[132]
              require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
              require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
              require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
              tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
              if not call.data[132]:
                  require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                  require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                  tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                  if not call.data[36]:
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require call.data[132]
              require 10^17 * call.data[132] / call.data[132] == 10^17
              require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
              require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
              tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
              if not call.data[36]:
                  require call.data[4]
                  require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require call.data[36]
              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
              require call.data[4]
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.data[36]:
              require call.data[4]
              require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
              require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
              tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
              if not call.data[132]:
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                  if not call.data[132]:
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if not -call.data[228] + 10^18:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require -call.data[228] + 10^18
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require call.data[36]
                      require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                      require call.data[4]
                      require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      if -call.data[228] + 10^18:
                  else:
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if -call.data[228] + 10^18:
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
              else:
                  require call.data[132]
                  require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                  if not call.data[132]:
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if -call.data[228] + 10^18:
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
          else:
              require call.data[36]
              require call.data[132] * call.data[36] / call.data[36] == call.data[132]
              require call.data[4]
              require tokens[address(call.data[292])][address(call.data[324])] >= call.data[132] * call.data[36] / call.data[4]
              require call.data[132] <= tokens[address(call.data[260])][address(call.data[356])]
              tokens[address(call.data[260])][address(call.data[356])] -= call.data[132]
              if not call.data[132]:
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                  if not call.data[132]:
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                          if -call.data[228] + 10^18:
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                  else:
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
              else:
                  require call.data[132]
                  require 25 * 10^13 * 3600 * call.data[132] / call.data[132] == 25 * 10^13 * 3600
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= tokens[address(call.data[260])][address(call.data[324])]
                  require (25 * 10^13 * 3600 * call.data[132] / 10^18) + tokens[address(call.data[260])][address(call.data[324])] >= 25 * 10^13 * 3600 * call.data[132] / 10^18
                  tokens[address(call.data[260])][address(call.data[324])] += 25 * 10^13 * 3600 * call.data[132] / 10^18
                  if not call.data[132]:
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                          tokens[address(call.data[292])][address(call.data[324])] -= call.data[132] * call.data[36] / call.data[4]
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                  else:
                      require call.data[132]
                      require 10^17 * call.data[132] / call.data[132] == 10^17
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= tokens[address(call.data[260])][stor6]
                      require (10^17 * call.data[132] / 10^18) + tokens[address(call.data[260])][stor6] >= 10^17 * call.data[132] / 10^18
                      tokens[address(call.data[260])][stor6] += 10^17 * call.data[132] / 10^18
                      if not call.data[36]:
                          require call.data[4]
                          require call.data[132] * call.data[36] / call.data[4] <= tokens[address(call.data[292])][address(call.data[324])]
                      else:
                          require call.data[36]
                          require call.data[132] * call.data[36] / call.data[36] == call.data[132]
                          require call.data[4]
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


