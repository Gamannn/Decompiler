# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  paidAmount is mapping of uint256 at storage 1
  balances is mapping of uint256 at storage 2
  feeRate is uint8 at storage 3

def balances(address _param1): # not payable
  return balances[_param1]

def owner(): # not payable
  return owner

def feeRate(): # not payable
  return feeRate

def paidAmount(address _param1, bytes32 _param2): # not payable
  return paidAmount[_param1][_param2]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def isOwner(): # not payable
  return (caller == owner)

def setFeeRate(uint8 newFee): # not payable
  require caller == owner
  if newFee >= feeRate:
      revert with 0, 'Cannot raise fee rate'
  feeRate = newFee

def renounceOwnership(): # not payable
  require caller == owner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=0)
  owner = 0

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def withdraw(): # not payable
  if balances[caller] <= 0:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Balance must be greater than zero'
  balances[caller] = 0
  call caller with:
     value balances[caller] wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Withdraw(
        address user=caller,
        uint256 amount=balances[caller])

def payForUrl(address _creator, string _url) payable: 
  mem[128 len _url.length] = _url[all]
  balances[stor0] += call.value * feeRate / 100
  balances[address(_creator)] = call.value - (call.value * feeRate / 100) + balances[address(_creator)]
  mem[ceil32(_url.length) + 128 len floor32(_url.length)] = call.data[_url + 36 len floor32(_url.length)]
  mem[ceil32(_url.length) + floor32(_url.length) + 128] = 256^(-(_url.length % 32) + 32) - 1 and mem[ceil32(_url.length) + floor32(_url.length) + 128] or call.data[_url + floor32(_url.length) + 36 len _url.length % 32], mem[_url.length + 128 len -(_url.length % 32) + 32] and !(256^(-(_url.length % 32) + 32) - 1)
  paidAmount[caller][('map', ('call.data', ('add', 36, ('param', '_url')), ('mask_shl', 251, 5, 0, ('cd', ('add', 4, ('param', '_url'))))), ('mem', ('range', ('add', 128, ('mask_shl', 251, 5, 0, ('add', 31, ('cd', ('add', 4, ('param', '_url'))))), ('mask_shl', 251, 5, 0, ('cd', ('add', 4, ('param', '_url'))))), ('mask_shl', 5, 0, 0, ('cd', ('add', 4, ('param', '_url')))))))] += call.value
  log PayForUrl(
        address _from=caller,
        address _creator=address(_creator),
        string _url=Array(len=_url.length, data=_url[all]),
        uint256 amount=call.value)


