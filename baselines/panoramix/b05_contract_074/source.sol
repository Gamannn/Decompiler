# Palkeoramix decompiler. 

const BANCOR_ETHER_ADDRESS = 0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315
const KYBER_ETHER_ADDRESS = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee

def storage:
  kyberNetworkProxyAddress is address at storage 0
  bancorConverterAddress is address at storage 1
  daiTokenAddress is address at storage 2
  daiBntTokenAddress is address at storage 3
  bntTokenAddress is address at storage 4

def daiBntTokenAddress(): # not payable
  return daiBntTokenAddress

def daiTokenAddress(): # not payable
  return daiTokenAddress

def bancorConverter(): # not payable
  return bancorConverterAddress

def bntTokenAddress(): # not payable
  return bntTokenAddress

def kyberNetworkProxy(): # not payable
  return kyberNetworkProxyAddress

#
#  Regular functions
#

def getRateFromBancor(address from, address to, uint256 amount): # not payable
  require ext_code.size(bancorConverterAddress)
  call bancorConverterAddress.getReturn(address src, address dst, uint256 amount) with:
       gas gas_remaining wei
      args address(from), address(to), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  return ext_call.return_data[0], ext_call.return_data[32]

def getRateFromKyber(address from, address to, uint256 amount): # not payable
  require ext_code.size(kyberNetworkProxyAddress)
  call kyberNetworkProxyAddress.getExpectedRate(address src, address dest, uint256 srcQty) with:
       gas gas_remaining wei
      args address(from), address(to), amount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  return ext_call.return_data[0], ext_call.return_data[32]

def _fallback(?) payable: # default function
  if call.value < 10^14:
      revert with 0, 'Min trading amount not reached.'
  require ext_code.size(kyberNetworkProxyAddress)
  call kyberNetworkProxyAddress.getExpectedRate(address src, address dest, uint256 srcQty) with:
       gas gas_remaining wei
      args 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee, bntTokenAddress, call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  require ext_code.size(bancorConverterAddress)
  call bancorConverterAddress.getReturn(address src, address dst, uint256 amount) with:
       gas gas_remaining wei
      args 0xc0829421c1d260bd3cb3e0f06cfe2d52db2ce315, bntTokenAddress, call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  if ext_call.return_data[0] * call.value <= ext_call.return_data[32] + ext_call.return_data[0]:
      log Trade(
            string _type=sha3('buy'),
            uint256 _amount=ext_call.return_data[0] * call.value,
            string _network=sha3('kyber'))
      log Trade(
            string _type=sha3('sell'),
            uint256 _amount=ext_call.return_data[32] + ext_call.return_data[0],
            string _network=sha3('bancor'))
  else:
      log Trade(
            string _type=sha3('buy'),
            uint256 _amount=ext_call.return_data[32] + ext_call.return_data[0],
            string _network=sha3('bancor'))
      log Trade(
            string _type=sha3('sell'),
            uint256 _amount=ext_call.return_data[0] * call.value,
            string _network=sha3('kyber'))


