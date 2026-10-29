# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  stor1 is uint256 at storage 1
  returnWalletTxCount is uint256 at storage 2

def returnWalletTxCount(): # not payable
  return returnWalletTxCount

#
#  Regular functions
#

def returnUserAccountAddress(): # not payable
  require ext_code.size(stor0)
  static call stor0.returnUserControlAddress(uint256 account_id) with:
          gas gas_remaining wei
         args stor1
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[12 len 20]

def _fallback(?) payable: # default function
  if call.value > 0:
      log Deposit(
            address sender=call.value,
            uint256 value=caller)
      stop
  if calldata.size <= 0:
      stop
  require ext_code.size(stor0)
  static call stor0.returnStaticContractAddress() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  static call ext_call.return_data[0] with:
       funct call.data[0 len 4]
          gas gas_remaining wei
         args call.data[4 len calldata.size - 4]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return ext_call.return_data[0 len return_data.size]

def callTx(bytes _signedData, address destination, uint256 value, bytes data): # not payable
  require calldata.size - 4 >= 128
  require _signedData <= unknown10000000()
  require _signedData + 36 <= calldata.size
  require _signedData.length <= unknown10000000() and _signedData + _signedData.length + 36 <= calldata.size
  mem[128 len _signedData.length] = _signedData[all]
  mem[_signedData.length + 128] = 0
  require data <= unknown10000000()
  require data + 36 <= calldata.size
  require data.length <= unknown10000000() and data + data.length + 36 <= calldata.size
  mem[64] = ceil32(_signedData.length) + ceil32(data.length) + 160
  mem[ceil32(_signedData.length) + 128] = data.length
  mem[ceil32(_signedData.length) + 160 len data.length] = data[all]
  mem[ceil32(_signedData.length) + data.length + 160] = 0
  require ext_code.size(stor0)
  static call stor0.returnIsValidSendingKey(address sending_key) with:
          gas gas_remaining wei
         args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require bool(ext_call.return_data[0]) == 1
  require ext_code.size(stor0)
  static call stor0.returnUserControlAddress(uint256 account_id) with:
          gas gas_remaining wei
         args stor1
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  mem[ceil32(_signedData.length) + ceil32(data.length) + 160] = 0xa334f5c400000000000000000000000000000000000000000000000000000000
  mem[ceil32(_signedData.length) + ceil32(data.length) + 260] = returnWalletTxCount
  mem[ceil32(_signedData.length) + ceil32(data.length) + 292] = data.length
  mem[ceil32(_signedData.length) + ceil32(data.length) + 324 len ceil32(data.length)] = data[all], mem[ceil32(_signedData.length) + data.length + 160 len ceil32(data.length) - data.length]
  require ext_code.size(stor0)
  static call stor0 with:
          gas gas_remaining wei
         args Array(len=data.length, data=data[all]), address(destination), value, returnWalletTxCount
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  mem[ceil32(_signedData.length) + ceil32(data.length) + 164] = ext_call.return_data[0]
  mem[ceil32(_signedData.length) + ceil32(data.length) + 196] = 64
  mem[ceil32(_signedData.length) + ceil32(data.length) + 228] = _signedData.length
  mem[ceil32(_signedData.length) + ceil32(data.length) + 260 len ceil32(_signedData.length)] = _signedData[all], mem[_signedData.length + 128 len ceil32(_signedData.length) - _signedData.length]
  require ext_code.size(stor0)
  static call stor0 with:
          gas gas_remaining wei
         args ext_call.return_data[0], Array(len=_signedData.length, data=_signedData[all])
  mem[ceil32(_signedData.length) + ceil32(data.length) + 160] = ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[12 len 20] == address(ext_call.return_data[0])
  call destination.mem[ceil32(_signedData.length) + 160 len 4] with:
     value value wei
       gas gas_remaining - 34710 wei
      args mem[ceil32(_signedData.length) + 164 len Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] - 4]
  mem[ceil32(_signedData.length) + ceil32(data.length) + 160] = value
  mem[ceil32(_signedData.length) + ceil32(data.length) + 192] = 64
  mem[ceil32(_signedData.length) + ceil32(data.length) + 224] = Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]
  mem[ceil32(_signedData.length) + ceil32(data.length) + 256 len ceil32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)])] = mem[ceil32(_signedData.length) + 160 len ceil32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)])]
  if not ext_call.success:
      if not Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32:
          log ExecutionFailure(address destinationAddress, uint256 value, bytes txData):
                               mem[ceil32(_signedData.length) + ceil32(data.length) + 160 len Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] + 96],
                               destination,
      else:
          mem[floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + ceil32(_signedData.length) + ceil32(data.length) + 256] = mem[floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + ceil32(_signedData.length) + ceil32(data.length) + -(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32) + 288 len Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32]
          log ExecutionFailure(address destinationAddress, uint256 value, bytes txData):
                               mem[ceil32(_signedData.length) + ceil32(data.length) + 160 len floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + 128],
                               destination,
  else:
      if not Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32:
          log Execution(address destination, uint256 value, bytes data):
                        mem[ceil32(_signedData.length) + ceil32(data.length) + 160 len Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] + 96],
                        destination,
      else:
          mem[floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + ceil32(_signedData.length) + ceil32(data.length) + 256] = mem[floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + ceil32(_signedData.length) + ceil32(data.length) + -(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32) + 288 len Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)] % 32]
          log Execution(address destination, uint256 value, bytes data):
                        mem[ceil32(_signedData.length) + ceil32(data.length) + 160 len floor32(Mask(8 * -ceil32(_signedData.length) + _signedData.length + 32, 0, 0), mem[_signedData.length + 160 len -_signedData.length + ceil32(_signedData.length)]) + 128],
                        destination,
  returnWalletTxCount++
  return 0, 1


