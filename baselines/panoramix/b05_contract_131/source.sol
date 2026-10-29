# Palkeoramix decompiler. 

def storage:
  used is mapping of uint256 at storage 0
  users is mapping of address at storage 1
  validatorAddress is address at storage 2
  tipToEther is uint256 at storage 3

def used(uint256 _param1): # not payable
  return used[_param1]

def tipToEther(): # not payable
  return tipToEther

def users(uint256 _param1): # not payable
  return users[_param1]

def validator(): # not payable
  return validatorAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  log Deposit(
        address sender=call.value,
        uint256 value=caller)

def register(uint256 _token, address _user): # not payable
  require caller == validatorAddress
  users[_token] = _user

def withdraw(uint256 _id, uint256 _amount, bytes _data): # not payable
  mem[128 len _data.length] = _data[all]
  mem[ceil32(_data.length) + 180] = _amount
  mem[ceil32(_data.length) + 128] = '\x19Ethereum Signed Message:\n32'
  mem[ceil32(_data.length) + 156] = sha3(validatorAddress, _id, _amount)
  if _data.length != 65:
      require not validatorAddress
  else:
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(validatorAddress, _id, _amount)), (Mask(8, -(('mask_shl', 256, 0, -3, ('mem', ('range', 192, 32))), 0) + 256, 0) << (('mask_shl', 256, 0, -3, ('mem', ('range', 192, 32))), 0) - 256) + 27 << 248, mem[128], mem[160]) # precompiled
      if not erecover.result:
          revert with ext_call.return_data[0 len return_data.size]
      require validatorAddress == address(signer)
  require users[_id] == caller
  require used[_id] < _amount
  used[_id] = _amount
  call caller with:
     value (_amount * tipToEther) - (used[_id] * tipToEther) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Withdraw(
        address user=((_amount * tipToEther) - (used[_id] * tipToEther)),
        uint256 amount=caller)


