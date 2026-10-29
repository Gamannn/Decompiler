# Palkeoramix decompiler. 

def storage:
  mneAddress is address at storage 0
  rngAddress is address at storage 1
  stakeHoldersfee is uint256 at storage 2
  percentWin is uint256 at storage 3
  mnefee is uint256 at storage 4
  ethfee is uint256 at storage 5
  totalSentToStakeHolders is uint256 at storage 6
  totalPaidOut is uint256 at storage 7
  ticketsSold is uint256 at storage 8
  owner is address at storage 9
  maxNumber is uint256 at storage 10
  stor11 is uint256 at storage 11 offset 32
  systemNumber is uint256 at storage 11
  previousEndPeriod is uint256 at storage 12
  winner is array of address at storage 13
  winnerTickets is array of uint256 at storage 14
  winnerETHAmount is array of uint256 at storage 15
  winnerTimestamp is array of uint256 at storage 16
  lost is array of address at storage 17
  lostTickets is array of uint256 at storage 18
  lostTimestamp is array of uint256 at storage 19

def totalPaidOut(): # not payable
  return totalPaidOut

def winner(uint256 entropy): # not payable
  require calldata.size - 4 >= 32
  require entropy < winner.length
  return winner[entropy]

def percentWin(): # not payable
  return percentWin

def maxNumber(): # not payable
  return maxNumber

def lostTickets(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < lostTickets.length
  return lostTickets[_param1]

def mnefee(): # not payable
  return mnefee

def lost(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < lost.length
  return lost[_param1]

def owner(): # not payable
  return owner

def ticketsSold(): # not payable
  return ticketsSold

def winnerETHAmount(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < winnerETHAmount.length
  return winnerETHAmount[_param1]

def systemNumber(): # not payable
  return systemNumber

def lostTimestamp(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < lostTimestamp.length
  return lostTimestamp[_param1]

def winnerTimestamp(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < winnerTimestamp.length
  return winnerTimestamp[_param1]

def mne(): # not payable
  return mneAddress

def totalSentToStakeHolders(): # not payable
  return totalSentToStakeHolders

def ethfee(): # not payable
  return ethfee

def rng(): # not payable
  return rngAddress

def winnerTickets(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  require _param1 < winnerTickets.length
  return winnerTickets[_param1]

def stakeHoldersfee(): # not payable
  return stakeHoldersfee

def previousEndPeriod(): # not payable
  return previousEndPeriod

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def updateMaxNumber(uint256 _maxNumber): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  maxNumber = _maxNumber

def updateMNEContract(address _mneAddress): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  mneAddress = _mneAddress

def updateSystemNumber(uint256 _systemNumber): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  systemNumber = _systemNumber

def transferFundsOut(): # not payable
  require caller == owner
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with 0, 'Error While Executing Payment.'

def updateFees(uint256 _swapFee, uint256 _tradeFee, uint256 _rewardFee): # not payable
  require calldata.size - 4 >= 96
  require caller == owner
  stakeHoldersfee = _swapFee
  mnefee = _tradeFee
  ethfee = _rewardFee

def BuyTickets(address _sender, uint256[] _max) payable: 
  require calldata.size - 4 >= 64
  require _max <= unknown10000000()
  require _max + 36 <= calldata.size
  require _max.length <= unknown10000000() and _max + (32 * _max.length) + 36 <= calldata.size
  mem[96] = _max.length
  mem[128 len 32 * _max.length] = call.data[_max + 36 len 32 * _max.length]
  mem[(32 * _max.length) + 128] = 0
  require caller == mneAddress
  if block.timestamp <= previousEndPeriod:
      require 0 < _max.length
      _4 = mem[128]
      mem[(32 * _max.length) + 128] = mem[128]
      if not _4:
          require _max.length
          mem[(32 * _max.length) + (32 * _4) + 160] = 0xe7026b2300000000000000000000000000000000000000000000000000000000
          mem[(32 * _max.length) + (32 * _4) + 164] = mem[128]
          mem[(32 * _max.length) + (32 * _4) + 196] = systemNumber
          mem[(32 * _max.length) + (32 * _4) + 228] = maxNumber
          mem[(32 * _max.length) + (32 * _4) + 260] = _sender
          require ext_code.size(rngAddress)
          static call rngAddress.unknowne7026b23(uint256 _param1, uint256 _param2, uint256 _param3, address _param4) with:
                  gas gas_remaining wei
                 args mem[128], systemNumber, maxNumber, _sender
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[(32 * _max.length) + (32 * _4) + 160 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160
          require return_data.size >= 64
          _19 = mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28]
          require mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] <= unknown10000000()
          require mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 32 <= return_data.size
          require mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160] <= unknown10000000() and mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + (32 * mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160]) + 32 <= return_data.size
          mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160] = mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160]
          _33 = mem[(32 * _max.length) + (32 * _4) + _19 + 160]
          mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + _19 + 160])] = mem[(32 * _max.length) + (32 * _4) + _19 + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + _19 + 160])]
          if not mem[156 len 4], stor11:
              lost.length++
              lost[lost.length] = _sender
              require _max.length
              lostTickets.length++
              lostTickets[lostTickets.length] = mem[128]
              lostTimestamp.length++
              lostTimestamp[lostTimestamp.length] = block.timestamp
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288] = 54
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 320 len 54] = 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160], data=mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 32], 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e, mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 374 len 10]),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
          else:
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]
              mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288] = 8
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 320] = 'You WON!' << 192
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160], data=mem[(32 * _33) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 32], 'You WON!'),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
              call _sender with:
                 value (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with 0, 'Error While Executing Payment.'
              totalPaidOut = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee + totalPaidOut
              winner.length++
              winner[winner.length] = _sender
              require _max.length
              winnerTickets.length++
              winnerTickets[winnerTickets.length] = mem[128]
              winnerETHAmount.length++
              winnerETHAmount[winnerETHAmount.length] = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee
              winnerTimestamp.length++
              winnerTimestamp[winnerTimestamp.length] = block.timestamp
      else:
          mem[(32 * _max.length) + 160 len 32 * _4] = code.data[4612 len 32 * _4]
          require _max.length
          mem[(32 * _max.length) + (32 * _4) + 160] = 0xe7026b2300000000000000000000000000000000000000000000000000000000
          mem[(32 * _max.length) + (32 * _4) + 164] = mem[128]
          mem[(32 * _max.length) + (32 * _4) + 196] = systemNumber
          mem[(32 * _max.length) + (32 * _4) + 228] = maxNumber
          mem[(32 * _max.length) + (32 * _4) + 260] = _sender
          require ext_code.size(rngAddress)
          static call rngAddress.unknowne7026b23(uint256 _param1, uint256 _param2, uint256 _param3, address _param4) with:
                  gas gas_remaining wei
                 args mem[128], systemNumber, maxNumber, _sender
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[(32 * _max.length) + (32 * _4) + 160 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160
          require return_data.size >= 64
          _23 = mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28]
          require mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] <= unknown10000000()
          require mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 32 <= return_data.size
          require mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160] <= unknown10000000() and mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + (32 * mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160]) + 32 <= return_data.size
          mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160] = mem[(32 * _max.length) + (32 * _4) + mem[(32 * _max.length) + (32 * _4) + 160 len 4], mem[128 len 28] + 160]
          _36 = mem[(32 * _max.length) + (32 * _4) + _23 + 160]
          mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + _23 + 160])] = mem[(32 * _max.length) + (32 * _4) + _23 + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + _23 + 160])]
          if not mem[156 len 4], stor11:
              lost.length++
              lost[lost.length] = _sender
              require _max.length
              lostTickets.length++
              lostTickets[lostTickets.length] = mem[128]
              lostTimestamp.length++
              lostTimestamp[lostTimestamp.length] = block.timestamp
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288] = 54
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 320 len 54] = 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160], data=mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 32], 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e, mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 374 len 10]),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
          else:
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]
              mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288] = 8
              mem[(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + (32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 320] = 'You WON!' << 192
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160], data=mem[(32 * _36) + (32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 32], 'You WON!'),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _4) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
              call _sender with:
                 value (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with 0, 'Error While Executing Payment.'
              totalPaidOut = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee + totalPaidOut
              winner.length++
              winner[winner.length] = _sender
              require _max.length
              winnerTickets.length++
              winnerTickets[winnerTickets.length] = mem[128]
              winnerETHAmount.length++
              winnerETHAmount[winnerETHAmount.length] = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee
              winnerTimestamp.length++
              winnerTimestamp[winnerTimestamp.length] = block.timestamp
  else:
      mem[(32 * _max.length) + 128 len 836] = 0xfe608060405234801561001057600080fd5b506040516103443803806103448339818101604052606081101561003357600080fd5b5080516020820151604090920151600080546001600160a01b039092166001600160a01b03199092169190911790556001556002556102cd806100776000396000f3fe608060405234801561001057600080fd5b506004361061004c5760003560e01c8063506ec095146100515780638da5cb5b1461006b578063e7026b231461008f578063eda4e6d614610126575b600080fd5b61005961012e565b60408051918252519081900360200190f35b610073610134565b604080516001600160a01b039092168252519081900360200190f35b6100c7600480360360808110156100a557600080fd5b50803590602081013590604081013590606001356001600160a01b0316610143565b604051808060200183151515158152602001828103825284818151815260200191508051906020019060200280838360005b838110156101115781810151838201526020016100f9565b50505050905001935050505060405180910390f35b610059610291565b60025481565b6000546001600160a01b031681565b60008054606091906001600160a01b0316331461015f57600080fd5b600154421015801561017357506002544211155b6101b6576040805162461bcd60e51b815260206004820152600f60248201526e077726f6e672074696d657374616d7608c1b604482015290519081900360640190fd5b6060866040519080825280602002602001820160405280156101e2578160200160208202803883390190505b5090506000805b888210156102825760408051426020808301919091526bffffffffffffffffffffffff1960608a901b16828401526054808301869052835180840390910181526074909201909252805191012087908161023f57fe5b0683838151811061024c57fe5b6020026020010181815250508783838151811061026557fe5b60200260200101511415610277575060015b6001909101906101e9565b91989197509095505050505050565b6001548156fea2646970667358221220d24599a7969754d741c38afd3e7d217906cd78e3acb316916ce7d81aa469e75e64736f6c634300060100
      mem[(32 * _max.length) + 964] = previousEndPeriod
      mem[(32 * _max.length) + 996] = previousEndPeriod + 2629743
      mem[(32 * _max.length) + 1028] = this.address
      create contract with 0 wei
                      code: 0xfe608060405234801561001057600080fd5b506040516103443803806103448339818101604052606081101561003357600080fd5b5080516020820151604090920151600080546001600160a01b039092166001600160a01b03199092169190911790556001556002556102cd806100776000396000f3fe608060405234801561001057600080fd5b506004361061004c5760003560e01c8063506ec095146100515780638da5cb5b1461006b578063e7026b231461008f578063eda4e6d614610126575b600080fd5b61005961012e565b60408051918252519081900360200190f35b610073610134565b604080516001600160a01b039092168252519081900360200190f35b6100c7600480360360808110156100a557600080fd5b50803590602081013590604081013590606001356001600160a01b0316610143565b604051808060200183151515158152602001828103825284818151815260200191508051906020019060200280838360005b838110156101115781810151838201526020016100f9565b50505050905001935050505060405180910390f35b610059610291565b60025481565b6000546001600160a01b031681565b60008054606091906001600160a01b0316331461015f57600080fd5b600154421015801561017357506002544211155b6101b6576040805162461bcd60e51b815260206004820152600f60248201526e077726f6e672074696d657374616d7608c1b604482015290519081900360640190fd5b6060866040519080825280602002602001820160405280156101e2578160200160208202803883390190505b5090506000805b888210156102825760408051426020808301919091526bffffffffffffffffffffffff1960608a901b16828401526054808301869052835180840390910181526074909201909252805191012087908161023f57fe5b0683838151811061024c57fe5b6020026020010181815250508783838151811061026557fe5b60200260200101511415610277575060015b6001909101906101e9565b91989197509095505050505050565b6001548156fea2646970667358221220d24599a7969754d741c38afd3e7d217906cd78e3acb316916ce7d81aa469e75e64736f6c634300060100, previousEndPeriod, previousEndPeriod + 2629743, this.address
      if not create.new_address:
          revert with ext_call.return_data[0 len return_data.size]
      rngAddress = address(create.new_address)
      require 0 < _max.length
      _17 = mem[128]
      mem[(32 * _max.length) + 128] = mem[128]
      if not _17:
          require _max.length
          mem[(32 * _max.length) + (32 * _17) + 160] = 0xe7026b2300000000000000000000000000000000000000000000000000000000
          mem[(32 * _max.length) + (32 * _17) + 164] = mem[128]
          mem[(32 * _max.length) + (32 * _17) + 196] = systemNumber
          mem[(32 * _max.length) + (32 * _17) + 228] = maxNumber
          mem[(32 * _max.length) + (32 * _17) + 260] = _sender
          require ext_code.size(rngAddress)
          static call rngAddress.unknowne7026b23(uint256 _param1, uint256 _param2, uint256 _param3, address _param4) with:
                  gas gas_remaining wei
                 args mem[128], systemNumber, maxNumber, _sender
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[(32 * _max.length) + (32 * _17) + 160 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160
          require return_data.size >= 64
          _37 = mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28]
          require mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] <= unknown10000000()
          require mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 32 <= return_data.size
          require mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160] <= unknown10000000() and mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + (32 * mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160]) + 32 <= return_data.size
          mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160] = mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160]
          _60 = mem[(32 * _max.length) + (32 * _17) + _37 + 160]
          mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + _37 + 160])] = mem[(32 * _max.length) + (32 * _17) + _37 + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + _37 + 160])]
          if not mem[156 len 4], stor11:
              lost.length++
              lost[lost.length] = _sender
              require _max.length
              lostTickets.length++
              lostTickets[lostTickets.length] = mem[128]
              lostTimestamp.length++
              lostTimestamp[lostTimestamp.length] = block.timestamp
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288] = 54
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 320 len 54] = 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160], data=mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 32], 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e, mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 374 len 10]),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
          else:
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]
              mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288] = 8
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 320] = 'You WON!' << 192
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160], data=mem[(32 * _60) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 32], 'You WON!'),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
              call _sender with:
                 value (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with 0, 'Error While Executing Payment.'
              totalPaidOut = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee + totalPaidOut
              winner.length++
              winner[winner.length] = _sender
              require _max.length
              winnerTickets.length++
              winnerTickets[winnerTickets.length] = mem[128]
              winnerETHAmount.length++
              winnerETHAmount[winnerETHAmount.length] = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee
              winnerTimestamp.length++
              winnerTimestamp[winnerTimestamp.length] = block.timestamp
      else:
          mem[(32 * _max.length) + 160 len 32 * _17] = code.data[4612 len 32 * _17]
          require _max.length
          mem[(32 * _max.length) + (32 * _17) + 160] = 0xe7026b2300000000000000000000000000000000000000000000000000000000
          mem[(32 * _max.length) + (32 * _17) + 164] = mem[128]
          mem[(32 * _max.length) + (32 * _17) + 196] = systemNumber
          mem[(32 * _max.length) + (32 * _17) + 228] = maxNumber
          mem[(32 * _max.length) + (32 * _17) + 260] = _sender
          require ext_code.size(rngAddress)
          static call rngAddress.unknowne7026b23(uint256 _param1, uint256 _param2, uint256 _param3, address _param4) with:
                  gas gas_remaining wei
                 args mem[128], systemNumber, maxNumber, _sender
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          mem[(32 * _max.length) + (32 * _17) + 160 len return_data.size] = ext_call.return_data[0 len return_data.size]
          mem[64] = (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160
          require return_data.size >= 64
          _42 = mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28]
          require mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] <= unknown10000000()
          require mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 32 <= return_data.size
          require mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160] <= unknown10000000() and mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + (32 * mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160]) + 32 <= return_data.size
          mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160] = mem[(32 * _max.length) + (32 * _17) + mem[(32 * _max.length) + (32 * _17) + 160 len 4], mem[128 len 28] + 160]
          _69 = mem[(32 * _max.length) + (32 * _17) + _42 + 160]
          mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + _42 + 160])] = mem[(32 * _max.length) + (32 * _17) + _42 + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + _42 + 160])]
          if not mem[156 len 4], stor11:
              lost.length++
              lost[lost.length] = _sender
              require _max.length
              lostTickets.length++
              lostTickets[lostTickets.length] = mem[128]
              lostTimestamp.length++
              lostTimestamp[lostTimestamp.length] = block.timestamp
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288] = 54
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 320 len 54] = 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160], data=mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 32], 0x33596f7572206e756d6265727320646f6e2774206d61746368207468652053797374656d204e756d626572212054727920416761696e, mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 374 len 10]),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
          else:
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192] = 64
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 256] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]
              mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])] = mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 192 len floor32(mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160])]
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288] = 8
              mem[(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + (32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 320] = 'You WON!' << 192
              log Numbers(
                    address from=Array(len=mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160], data=mem[(32 * _69) + (32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 288 len (32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 32], 'You WON!'),
                    uint256[] n=(32 * mem[(32 * _max.length) + (32 * _17) + ceil32(return_data.size) + 160]) + 96,
                    string m=caller)
              call _sender with:
                 value (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with 0, 'Error While Executing Payment.'
              totalPaidOut = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee + totalPaidOut
              winner.length++
              winner[winner.length] = _sender
              require _max.length
              winnerTickets.length++
              winnerTickets[winnerTickets.length] = mem[128]
              winnerETHAmount.length++
              winnerETHAmount[winnerETHAmount.length] = (eth.balance(this.address) * percentWin / 100) - stakeHoldersfee
              winnerTimestamp.length++
              winnerTimestamp[winnerTimestamp.length] = block.timestamp
  require 0 < _max.length
  ticketsSold += mem[128]
  require 0 < _max.length
  require 0 < _max.length
  if call.value < ethfee * mem[128]:
      revert with 0, 'Not enough ETH.'
  require ext_code.size(mneAddress)
  call mneAddress.Payment() with:
     value call.value * stakeHoldersfee / 100 wei
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  totalSentToStakeHolders += call.value * stakeHoldersfee / 100
  return (mnefee * mem[128])


