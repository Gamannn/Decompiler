# Palkeoramix decompiler. 

def storage:
  showDeposit is mapping of uint256 at storage 0
  showLastChange is mapping of uint256 at storage 1
  stor2 is uint256 at storage 2
  stor3 is address at storage 3
  stor4 is address at storage 4
  stor5 is address at storage 5

def showLastChange(address _deposit): # not payable
  return showLastChange[address(_deposit)]

def showDeposit(address _deposit): # not payable
  return showDeposit[address(_deposit)]

#
#  Regular functions
#

def showUnpayedPercent(address _deposit): # not payable
  if 10^18 > showDeposit[address(_deposit)]:
      if 10 * 10^18 > showDeposit[address(_deposit)]:
          if 20 * 10^18 > showDeposit[address(_deposit)]:
              if 40 * 10^18 > showDeposit[address(_deposit)]:
                  return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
          else:
              if 40 * 10^18 <= showDeposit[address(_deposit)]:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
      else:
          if 20 * 10^18 <= showDeposit[address(_deposit)]:
              if 20 * 10^18 > showDeposit[address(_deposit)]:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 40 * 10^18 <= showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
          else:
              if 20 * 10^18 > showDeposit[address(_deposit)]:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 40 * 10^18 <= showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
  else:
      if 10 * 10^18 <= showDeposit[address(_deposit)]:
          if 10 * 10^18 > showDeposit[address(_deposit)]:
              if 20 * 10^18 > showDeposit[address(_deposit)]:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 40 * 10^18 <= showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
          else:
              if 20 * 10^18 <= showDeposit[address(_deposit)]:
                  if 20 * 10^18 > showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 <= showDeposit[address(_deposit)]:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 400 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 400 * showDeposit[address(_deposit)] / 10000) / 5900)
                      else:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 20 * 10^18 > showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 <= showDeposit[address(_deposit)]:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
                      else:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
      else:
          if 10 * 10^18 > showDeposit[address(_deposit)]:
              if 20 * 10^18 > showDeposit[address(_deposit)]:
                  if 40 * 10^18 > showDeposit[address(_deposit)]:
                      return ((block.number * 425 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 425 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 40 * 10^18 <= showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 425 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 425 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
          else:
              if 20 * 10^18 <= showDeposit[address(_deposit)]:
                  if 20 * 10^18 > showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 425 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 425 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 <= showDeposit[address(_deposit)]:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 425 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 425 * showDeposit[address(_deposit)] / 10000) / 5900)
                      else:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
              else:
                  if 20 * 10^18 > showDeposit[address(_deposit)]:
                      if 40 * 10^18 > showDeposit[address(_deposit)]:
                          return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
                  else:
                      if 40 * 10^18 <= showDeposit[address(_deposit)]:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 450 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 450 * showDeposit[address(_deposit)] / 10000) / 5900)
                      else:
                          if 40 * 10^18 > showDeposit[address(_deposit)]:
                              return ((block.number * 475 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 475 * showDeposit[address(_deposit)] / 10000) / 5900)
  ('le', 40000000000000000000, ('stor', ('map', ('mask_shl', 160, 0, 0, ('param', '_deposit')), ('name', 'showDeposit', 0))))
  return ((block.number * 500 * showDeposit[address(_deposit)] / 10000) - (showLastChange[address(_deposit)] * 500 * showDeposit[address(_deposit)] / 10000) / 5900)

def _fallback(?) payable: # default function
  if call.value:
      if call.value < stor2:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'Min Amount for investing is 0.01 Ether.'
  call stor3 with:
     value call.value / 10 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  call stor4 with:
     value call.value / 100 wei
       gas 2300 * is_zero(value) wei
  call stor5 with:
     value call.value / 100 wei
       gas 2300 * is_zero(value) wei
  if showDeposit[caller]:
      if 10^18 > showDeposit[caller]:
          if 10 * 10^18 > showDeposit[caller]:
              if 20 * 10^18 > showDeposit[caller]:
                  if 40 * 10^18 > showDeposit[caller]:
                      call caller with:
                         value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                            uint256 amount=caller)
                  else:
                      call caller with:
                         value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log Withdraw(
                            address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                            uint256 amount=caller)
              else:
                  if 40 * 10^18 <= showDeposit[caller]:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                  else:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
          else:
              if 20 * 10^18 <= showDeposit[caller]:
                  if 20 * 10^18 > showDeposit[caller]:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                  else:
                      if 40 * 10^18 <= showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
              else:
                  if 20 * 10^18 > showDeposit[caller]:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                  else:
                      if 40 * 10^18 <= showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
      else:
          if 10 * 10^18 <= showDeposit[caller]:
              if 10 * 10^18 > showDeposit[caller]:
                  if 20 * 10^18 > showDeposit[caller]:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                  else:
                      if 40 * 10^18 <= showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
              else:
                  if 20 * 10^18 <= showDeposit[caller]:
                      if 20 * 10^18 > showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 <= showDeposit[caller]:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 400 * showDeposit[caller] / 10000) - (showLastChange[caller] * 400 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                          else:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                  else:
                      if 20 * 10^18 > showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 <= showDeposit[caller]:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                          else:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
          else:
              if 10 * 10^18 > showDeposit[caller]:
                  if 20 * 10^18 > showDeposit[caller]:
                      if 40 * 10^18 > showDeposit[caller]:
                          call caller with:
                             value (block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log Withdraw(
                                address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                uint256 amount=caller)
                  else:
                      if 40 * 10^18 <= showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
              else:
                  if 20 * 10^18 <= showDeposit[caller]:
                      if 20 * 10^18 > showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 <= showDeposit[caller]:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 425 * showDeposit[caller] / 10000) - (showLastChange[caller] * 425 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                          else:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                  else:
                      if 20 * 10^18 > showDeposit[caller]:
                          if 40 * 10^18 > showDeposit[caller]:
                              call caller with:
                                 value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log Withdraw(
                                    address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                    uint256 amount=caller)
                      else:
                          if 40 * 10^18 <= showDeposit[caller]:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 450 * showDeposit[caller] / 10000) - (showLastChange[caller] * 450 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                          else:
                              if 40 * 10^18 > showDeposit[caller]:
                                  call caller with:
                                     value (block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 475 * showDeposit[caller] / 10000) - (showLastChange[caller] * 475 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value (block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log Withdraw(
                                        address user=((block.number * 500 * showDeposit[caller] / 10000) - (showLastChange[caller] * 500 * showDeposit[caller] / 10000) / 5900),
                                        uint256 amount=caller)
  showLastChange[caller] = block.number
  showDeposit[caller] += call.value
  if call.value > 0:
      log Invested(
            address investor=call.value,
            uint256 value=caller)


