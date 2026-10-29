# Palkeoramix decompiler. 

const name = 'Lucky ETH'
const symbol = 'L'

def storage:
  owner is address at storage 0
  pIndex is uint256 at storage 1
  genPot_ is uint256 at storage 2
  airDropPot_ is uint256 at storage 3
  airDropTracker_ is uint256 at storage 4
  pIDxAddr_ is mapping of uint256 at storage 5
  pAff_ is mapping of address at storage 6
  teamVAddress is address at storage 7

def pIDxAddr_(address _param1): # not payable
  return pIDxAddr_[_param1]

def airDropTracker_(): # not payable
  return airDropTracker_

def pAff_(address _param1): # not payable
  return pAff_[_param1]

def pIndex(): # not payable
  return pIndex

def owner(): # not payable
  return owner

def genPot_(): # not payable
  return genPot_

def teamV(): # not payable
  return teamVAddress

def airDropPot_(): # not payable
  return airDropPot_

#
#  Regular functions
#

def withdraw(): # not payable
  require caller == tx.origin
  if ext_code.size(caller):
      revert with 0, 'sorry humans only'
  if not pIDxAddr_[caller]:
      revert with 0, 'no, no, no...'
  pIDxAddr_[caller] = 0
  pAff_[caller] = 0
  pIDxAddr_[caller] = 0
  if 1 > pIndex:
      revert with 0, 'SafeMath sub failed'
  if not pIndex:
      if 1 > pIndex:
          revert with 0, 'SafeMath sub failed'
      if pIDxAddr_[caller] > pIndex - 1:
          revert with 0, 'SafeMath sub failed'
      require pIndex + -pIDxAddr_[caller] - 1 < pIndex
      require genPot_
      require genPot_
      require -genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / genPot_ != pIndex + -pIDxAddr_[caller] - 1
      revert with 0, 'SafeMath mul failed'
  require pIndex
  if -pIndex + (pIndex * pIndex) / pIndex != pIndex - 1:
      revert with 0, 'SafeMath mul failed'
  if 1 > pIndex:
      revert with 0, 'SafeMath sub failed'
  if pIDxAddr_[caller] > pIndex - 1:
      revert with 0, 'SafeMath sub failed'
  require pIndex + -pIDxAddr_[caller] - 1 < pIndex
  if not genPot_:
      require -pIndex + (pIndex * pIndex) / 2
      if 0 / -pIndex + (pIndex * pIndex) / 2 > genPot_:
          revert with 0, 'SafeMath sub failed'
      genPot_ -= 0 / -pIndex + (pIndex * pIndex) / 2
      call caller with:
         value 0 / -pIndex + (pIndex * pIndex) / 2 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log onWithdraw(
            uint256 playerID=caller,
            address playerAddress=0 / -pIndex + (pIndex * pIndex) / 2,
            uint256 ethOut=block.timestamp,
            uint256 timeStamp=pIDxAddr_[caller])
  else:
      require genPot_
      if -genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / genPot_ != pIndex + -pIDxAddr_[caller] - 1:
          revert with 0, 'SafeMath mul failed'
      require -pIndex + (pIndex * pIndex) / 2
      if -genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / -pIndex + (pIndex * pIndex) / 2 > genPot_:
          revert with 0, 'SafeMath sub failed'
      genPot_ -= -genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / -pIndex + (pIndex * pIndex) / 2
      call caller with:
         value -genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / -pIndex + (pIndex * pIndex) / 2 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log onWithdraw(
            uint256 playerID=caller,
            address playerAddress=-genPot_ + (pIndex * genPot_) - (pIDxAddr_[caller] * genPot_) / -pIndex + (pIndex * pIndex) / 2,
            uint256 ethOut=block.timestamp,
            uint256 timeStamp=pIDxAddr_[caller])

def updateTeamV(address _team): # not payable
  require caller == owner
  if teamVAddress:
      if not pIDxAddr_[stor7]:
          revert with 0, 'no, no, no...'
      pIDxAddr_[stor7] = 0
      pAff_[stor7] = 0
      pIDxAddr_[stor7] = 0
      if 1 > pIndex:
          revert with 0, 'SafeMath sub failed'
      if not pIndex:
          if 1 > pIndex:
              revert with 0, 'SafeMath sub failed'
          if pIDxAddr_[stor7] > pIndex - 1:
              revert with 0, 'SafeMath sub failed'
          require pIndex + -pIDxAddr_[stor7] - 1 < pIndex
          require genPot_
          require genPot_
          require -genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / genPot_ != pIndex + -pIDxAddr_[stor7] - 1
          revert with 0, 'SafeMath mul failed'
      require pIndex
      if -pIndex + (pIndex * pIndex) / pIndex != pIndex - 1:
          revert with 0, 'SafeMath mul failed'
      if 1 > pIndex:
          revert with 0, 'SafeMath sub failed'
      if pIDxAddr_[stor7] > pIndex - 1:
          revert with 0, 'SafeMath sub failed'
      require pIndex + -pIDxAddr_[stor7] - 1 < pIndex
      if not genPot_:
          require -pIndex + (pIndex * pIndex) / 2
          if 0 / -pIndex + (pIndex * pIndex) / 2 > genPot_:
              revert with 0, 'SafeMath sub failed'
          genPot_ -= 0 / -pIndex + (pIndex * pIndex) / 2
          call teamVAddress with:
             value 0 / -pIndex + (pIndex * pIndex) / 2 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log onWithdraw(
                uint256 playerID=teamVAddress,
                address playerAddress=0 / -pIndex + (pIndex * pIndex) / 2,
                uint256 ethOut=block.timestamp,
                uint256 timeStamp=pIDxAddr_[stor7])
      else:
          require genPot_
          if -genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / genPot_ != pIndex + -pIDxAddr_[stor7] - 1:
              revert with 0, 'SafeMath mul failed'
          require -pIndex + (pIndex * pIndex) / 2
          if -genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / -pIndex + (pIndex * pIndex) / 2 > genPot_:
              revert with 0, 'SafeMath sub failed'
          genPot_ -= -genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / -pIndex + (pIndex * pIndex) / 2
          call teamVAddress with:
             value -genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / -pIndex + (pIndex * pIndex) / 2 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log onWithdraw(
                uint256 playerID=teamVAddress,
                address playerAddress=-genPot_ + (pIndex * genPot_) - (pIDxAddr_[stor7] * genPot_) / -pIndex + (pIndex * pIndex) / 2,
                uint256 ethOut=block.timestamp,
                uint256 timeStamp=pIDxAddr_[stor7])
  if pIDxAddr_[address(_team)]:
      if pIDxAddr_[0]:
          if pIDxAddr_[0] != pIDxAddr_[address(_team)]:
              call 0x0 with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
      if airDropPot_ < airDropPot_:
          revert with 0, 'SafeMath add failed'
      if genPot_ < genPot_:
          revert with 0, 'SafeMath add failed'
      log onEndTx(
            address player=_team << 192,
            uint256 playerID=pIDxAddr_[address(_team)],
            uint256 ethIn=0,
            address wonAddress=0,
            uint256 wonAmount=0,
            uint256 genAmount=0,
            uint256 airAmount=0)
  else:
      if pIndex + 1 < pIndex:
          revert with 0, 'SafeMath add failed'
      pIndex++
      pIDxAddr_[address(_team)] = pIndex
      if pIDxAddr_[0]:
          if pIDxAddr_[0] != pIndex:
              call 0x0 with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
      if airDropPot_ < airDropPot_:
          revert with 0, 'SafeMath add failed'
      if genPot_ < genPot_:
          revert with 0, 'SafeMath add failed'
      log onEndTx(
            address player=_team << 192,
            uint256 playerID=pIndex,
            uint256 ethIn=0,
            address wonAddress=0,
            uint256 wonAmount=0,
            uint256 genAmount=0,
            uint256 airAmount=0)
  teamVAddress = _team

def _fallback(?) payable: # default function
  require caller == tx.origin
  if ext_code.size(caller):
      revert with 0, 'sorry humans only'
  if call.value < 10^9:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'pocket lint: not a valid currency'
  if call.value > 100000 * 10^18:
      revert with 0, 'no vitalik, no'
  if not pAff_[caller]:
      if pIDxAddr_[caller]:
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[0]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[0] == pIDxAddr_[caller]:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call 0x0 with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[0]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[0] == pIDxAddr_[caller]:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call 0x0 with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
      else:
          if pIndex + 1 < pIndex:
              revert with 0, 'SafeMath add failed'
          pIndex++
          pIDxAddr_[caller] = pIndex
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[0]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[0] == pIndex:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call 0x0 with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[0]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[0] == pIndex:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call 0x0 with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
  else:
      if pIDxAddr_[caller]:
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[stor6[caller]] == pIDxAddr_[caller]:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[stor6[caller]] == pIDxAddr_[caller]:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
      else:
          if pIndex + 1 < pIndex:
              revert with 0, 'SafeMath add failed'
          pIndex++
          pIDxAddr_[caller] = pIndex
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[stor6[caller]] == pIndex:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[stor6[caller]] == pIndex:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))

def buy(address _referredBy) payable: 
  require caller == tx.origin
  if ext_code.size(caller):
      revert with 0, 'sorry humans only'
  if call.value < 10^9:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'pocket lint: not a valid currency'
  if call.value > 100000 * 10^18:
      revert with 0, 'no vitalik, no'
  if not _referredBy:
      if pIDxAddr_[caller]:
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[stor6[caller]] == pIDxAddr_[caller]:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[stor6[caller]] == pIDxAddr_[caller]:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
      else:
          if pIndex + 1 < pIndex:
              revert with 0, 'SafeMath add failed'
          pIndex++
          pIDxAddr_[caller] = pIndex
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[stor6[caller]] == pIndex:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[stor6[caller]]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[stor6[caller]] == pIndex:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call pAff_[caller] with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
  else:
      pAff_[caller] = _referredBy
      if pIDxAddr_[caller]:
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[address(_referredBy)]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[address(_referredBy)] == pIDxAddr_[caller]:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call _referredBy with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[address(_referredBy)]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIDxAddr_[caller],
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[address(_referredBy)] == pIDxAddr_[caller]:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call _referredBy with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIDxAddr_[caller],
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))
      else:
          if pIndex + 1 < pIndex:
              revert with 0, 'SafeMath add failed'
          pIndex++
          pIDxAddr_[caller] = pIndex
          if call.value >= 10^17:
              airDropTracker_++
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if not call.value:
              if call.value / 5 < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if call.value / 5 > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[address(_referredBy)]:
                  if call.value < call.value - (call.value / 5):
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ += call.value
                  if genPot_ < genPot_:
                      revert with 0, 'SafeMath add failed'
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=0,
                        uint256 airAmount=call.value)
              else:
                  if pIDxAddr_[address(_referredBy)] == pIndex:
                      if call.value < call.value - (call.value / 5):
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ += call.value
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value)
                  else:
                      call _referredBy with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5)
                      if genPot_ < genPot_:
                          revert with 0, 'SafeMath add failed'
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=0,
                            uint256 airAmount=call.value - (call.value / 5))
          else:
              require call.value
              if 30 * call.value / call.value != 30:
                  revert with 0, 'SafeMath mul failed'
              if (call.value / 5) + (30 * call.value / 100) < call.value / 5:
                  revert with 0, 'SafeMath add failed'
              if (call.value / 5) + (30 * call.value / 100) > call.value:
                  revert with 0, 'SafeMath sub failed'
              if not pIDxAddr_[address(_referredBy)]:
                  if 0 < -call.value / 5:
                      revert with 0, 'SafeMath add failed'
                  if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                      revert with 0, 'SafeMath add failed'
                  airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                  if genPot_ + (30 * call.value / 100) < genPot_:
                      revert with 0, 'SafeMath add failed'
                  genPot_ += 30 * call.value / 100
                  log onEndTx(
                        address player=caller << 192,
                        uint256 playerID=pIndex,
                        uint256 ethIn=call.value,
                        address wonAddress=0,
                        uint256 wonAmount=0,
                        uint256 genAmount=30 * call.value / 100,
                        uint256 airAmount=call.value - (30 * call.value / 100))
              else:
                  if pIDxAddr_[address(_referredBy)] == pIndex:
                      if 0 < -call.value / 5:
                          revert with 0, 'SafeMath add failed'
                      if airDropPot_ + call.value - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (30 * call.value / 100))
                  else:
                      call _referredBy with:
                         value call.value / 5 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100) < airDropPot_:
                          revert with 0, 'SafeMath add failed'
                      airDropPot_ = airDropPot_ + call.value - (call.value / 5) - (30 * call.value / 100)
                      if genPot_ + (30 * call.value / 100) < genPot_:
                          revert with 0, 'SafeMath add failed'
                      genPot_ += 30 * call.value / 100
                      log onEndTx(
                            address player=caller << 192,
                            uint256 playerID=pIndex,
                            uint256 ethIn=call.value,
                            address wonAddress=0,
                            uint256 wonAmount=0,
                            uint256 genAmount=30 * call.value / 100,
                            uint256 airAmount=call.value - (call.value / 5) - (30 * call.value / 100))


