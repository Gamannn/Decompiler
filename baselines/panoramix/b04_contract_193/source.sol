# Palkeoramix decompiler. 

const transfer(address recipient, uint256 amount) = 0

def storage:
  totalSupply is uint256 at storage 1
  owner is address at storage 2
  TRANSFER_PROXYAddress is address at storage 3
  stor4 is mapping of uint8 at storage 4
  name is array of uint256 at storage 5
  symbol is array of uint256 at storage 6
  decimals is uint256 at storage 7
  originalTokenAddress is address at storage 8
  depositLock is mapping of uint256 at storage 9
  balances is mapping of uint256 at storage 10

def name(): # not payable
  return name[0 len name.length]

def originalToken(): # not payable
  return originalTokenAddress

def totalSupply(): # not payable
  return totalSupply

def balances(address _param1): # not payable
  return balances[_param1]

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  return balances[address(account)]

def isValidSignature(bytes32 hash, uint8 v, bytes32 r, bytes32 s): # not payable
  signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, hash), v << 248, r, s) # precompiled
  if not erecover.result:
      revert with ext_call.return_data[0 len return_data.size]
  return bool(stor4[address(signer)])

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def TRANSFER_PROXY(): # not payable
  return TRANSFER_PROXYAddress

def depositLock(address _param1): # not payable
  return depositLock[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def allowance(address owner, address spender): # not payable
  if TRANSFER_PROXYAddress != spender:
      return 0
  return -1

def keccak(address _sender, address _wrapper, uint256 _validTill): # not payable
  return sha3(_sender, _wrapper, _validTill)

def addSigner(address account): # not payable
  require stor4[caller]
  stor4[address(account)] = 1

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def deposit(uint256 _pid, uint256 _amount) payable: 
  require _amount >= 1
  require (3600 * _amount) + block.timestamp >= depositLock[caller]
  require call.value + balances[caller] >= balances[caller]
  balances[caller] += call.value
  depositLock[caller] = (3600 * _amount) + block.timestamp
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require caller == TRANSFER_PROXYAddress
  require amount + balances[address(recipient)] >= balances[address(recipient)]
  balances[address(recipient)] += amount
  require amount <= balances[sender]
  balances[address(sender)] = balances[sender] - amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)

def withdraw(uint8 v, bytes32 r, bytes32 s, uint256 _value, uint256 signatureValidUntilBlock): # not payable
  require balances[caller] >= _value
  if block.timestamp <= depositLock[caller]:
      require signatureValidUntilBlock > block.number
      signer = erecover(sha3(Mask(224, 32, '\x19Ethereum Signed Message:\n32') >> 32, sha3(caller, this.address, signatureValidUntilBlock)), v << 248, r, s) # precompiled
      if not erecover.result:
          revert with ext_call.return_data[0 len return_data.size]
      require stor4[address(signer)]
  require _value <= balances[caller]
  balances[caller] -= _value
  call caller with:
     value _value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 1

def withdrawDifferentToken(address _differentToken, bool _erc20old): # not payable
  require caller == owner
  require ext_code.size(_differentToken)
  call _differentToken.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0] > 0
  require ext_code.size(_differentToken)
  call _differentToken.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(_differentToken)
  call _differentToken.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if _erc20old:
  else:
      require return_data.size >= 32
  return 1


